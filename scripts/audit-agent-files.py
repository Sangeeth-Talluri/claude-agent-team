#!/usr/bin/env python3
# audit-agent-files.py — measure the agent context files in a repo.
#
# Usage:
#   python3 scripts/audit-agent-files.py [TARGET_DIR] [--max-lines N] [--warn-only]
#
# Reports line counts and a rough token estimate (~4 chars/token) for the
# files an agent loads: CLAUDE.md / AGENTS.md, .claude/rules, MEMORY.md
# (always loaded), SKILL.md files and .claude/agents (loaded on demand),
# plus hook files and MCP server counts. Flags always-loaded files over
# --max-lines (default 200), skills with a missing/short/long description
# (the description is the trigger — it is loaded even when the skill is
# not), and duplicate skill names.
#
# Exit code: 0 = clean, 1 = flags raised, 2 = bad usage/target.
# --warn-only prints the same report but always exits 0.
# Dependency-free: Python 3 standard library only.
# See docs/AGENT-FILE-AUDIT.md for what to do with the results.

import json
import os
import sys
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "vendor", "dist",
             "build", "__pycache__", "archive", "archives", "_archive"}
DESC_MIN, DESC_MAX = 40, 500


def tokens(text):
    return round(len(text) / 4)


def classify(path, root):
    """Return (category, kind) or None if not an agent context file."""
    name = path.name
    parts = path.relative_to(root).parts
    if name in ("CLAUDE.md", "AGENTS.md"):
        return ("always", name)
    if name == "MEMORY.md":
        return ("always", "memory")
    if ".claude" in parts and "rules" in parts and name.endswith(".md"):
        return ("always", "rule")
    if name == "SKILL.md":
        return ("on-demand", "skill")
    if ".claude" in parts and "agents" in parts and name.endswith(".md"):
        return ("on-demand", "agent")
    if ".claude" in parts and "hooks" in parts and path.is_file():
        return ("hooks", "hook")
    if name in (".mcp.json", "mcp.json"):
        return ("mcp", "mcp-config")
    return None


def frontmatter(text):
    """Parse simple `key: value` frontmatter between leading --- fences."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    out = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line and not line.startswith((" ", "\t")):
            key, _, value = line.partition(":")
            out[key.strip()] = value.strip().strip("\"'")
    return out


def mcp_server_count(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8", errors="replace"))
    except (ValueError, OSError):
        return None
    servers = data.get("mcpServers") or data.get("servers") or {}
    return len(servers) if isinstance(servers, dict) else None


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    max_lines = 200
    warn_only = "--warn-only" in argv
    for i, a in enumerate(argv):
        if a == "--max-lines" and i + 1 < len(argv):
            try:
                max_lines = int(argv[i + 1])
            except ValueError:
                print("--max-lines needs a number", file=sys.stderr)
                return 2
    root = Path(args[0] if args else ".").resolve()
    if not root.is_dir():
        print(f"target not found: {root}", file=sys.stderr)
        return 2

    rows, flags, skill_names = [], [], {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for filename in sorted(filenames):
            path = Path(dirpath) / filename
            found = classify(path, root)
            if not found:
                continue
            category, kind = found
            rel = str(path.relative_to(root))
            try:
                text = path.read_text(encoding="utf-8", errors="replace")
            except OSError as exc:
                flags.append(f"{rel}: unreadable ({exc})")
                continue
            lines = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
            rows.append((category, kind, rel, lines, tokens(text)))

            if category == "always" and lines > max_lines:
                flags.append(f"{rel}: {lines} lines > {max_lines} — trim, "
                             "move procedures to a skill, or archive stale parts")
            if kind == "skill":
                fm = frontmatter(text)
                desc = fm.get("description", "")
                # Duplicates only clash inside one skills root; separate
                # kits/repos in one tree may reuse names legitimately.
                parts = path.relative_to(root).parts
                scope = "/".join(parts[:parts.index("skills")]) \
                    if "skills" in parts else str(path.parent)
                key = (scope, fm.get("name", ""))
                if not fm.get("name"):
                    flags.append(f"{rel}: skill has no name in frontmatter")
                elif key in skill_names:
                    flags.append(f"{rel}: duplicate skill name '{fm['name']}' "
                                 f"(also {skill_names[key]})")
                else:
                    skill_names[key] = rel
                if not desc:
                    flags.append(f"{rel}: skill has no description — it will "
                                 "never trigger reliably")
                elif len(desc) < DESC_MIN:
                    flags.append(f"{rel}: description is {len(desc)} chars — "
                                 "too vague to trigger on the right tasks")
                elif len(desc) > DESC_MAX:
                    flags.append(f"{rel}: description is {len(desc)} chars — "
                                 "it is loaded every session; shorten it")
            if kind == "mcp-config":
                count = mcp_server_count(path)
                if count is not None:
                    rows[-1] = (category, kind, f"{rel} ({count} servers)",
                                lines, tokens(text))

    if not rows:
        print(f"no agent context files found under {root}")
        return 0

    print(f"Agent-file audit: {root}  (always-loaded limit: {max_lines} lines)")
    for category, title in (("always", "Always loaded (paid every session)"),
                            ("on-demand", "On demand (paid when triggered)"),
                            ("hooks", "Hooks (paid in wall-clock time)"),
                            ("mcp", "MCP configs (tool schemas paid every session)")):
        group = [r for r in rows if r[0] == category]
        if not group:
            continue
        print(f"\n{title}:")
        for _, kind, rel, lines, tok in sorted(group, key=lambda r: -r[3]):
            mark = "  <-- OVER" if category == "always" and lines > max_lines else ""
            print(f"  {lines:>5} lines  ~{tok:>6} tokens  [{kind}] {rel}{mark}")
        print(f"  total: {sum(r[3] for r in group)} lines, "
              f"~{sum(r[4] for r in group)} tokens across {len(group)} file(s)")

    always = [r for r in rows if r[0] == "always"]
    if always:
        print(f"\nAlways-loaded context: ~{sum(r[4] for r in always)} tokens "
              "before the first user message.")
    if flags:
        print(f"\nFlags ({len(flags)}):")
        for flag in flags:
            print(f"  - {flag}")
        print("\nSee docs/AGENT-FILE-AUDIT.md for keep / move / delete / archive.")
        return 0 if warn_only else 1
    print("\nNo flags. Files are within budget — still re-read them for "
          "staleness (the script measures size, not truth).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
