# Agent-file audit — keep context lean, current, and earned

Agent context files (`CLAUDE.md` / `AGENTS.md`, skills, hooks, rules,
memory, MCP/plugin config) only ever grow. Every incident adds a line,
every preference adds a rule, every tool adds a skill — and almost nothing
ever gets removed. Meanwhile the models and harnesses underneath keep
improving, so instructions written to compensate for last year's model
quietly become dead weight: paid for in tokens on every session, competing
for attention with the lines that still matter, and sometimes actively
wrong. Treat these files like a doctor treats a chart: review them on a
schedule, measure what each one costs, and cut what no longer earns its
place.

## Cadence

- **Quarterly**, or whenever the team switches model/harness versions —
  that is when the most instructions silently expire.
- **Before a major release** (see the release checklist).
- **Whenever a context file crosses ~200 lines** — don't wait for the
  calendar.
- One owner, one sitting, archive-first (below). An audit that only adds
  lines has failed.

## Measure first

```bash
python3 scripts/audit-agent-files.py /path/to/your/repo
```

Dependency-free (Python 3 stdlib). It reports line counts and a rough
token estimate (~4 chars/token) for always-loaded files (`CLAUDE.md`,
`AGENTS.md`, `.claude/rules/`, `MEMORY.md`), on-demand files (skills,
subagents), hooks, and MCP server counts — and flags always-loaded files
over 200 lines (`--max-lines N` to change), skills with a missing, vague,
or bloated description, and duplicate skill names. Exit 1 on flags, so it
can gate CI; `--warn-only` reports without failing. Files under
`archive/` are skipped: archived context costs nothing.

The script measures **size, not truth**. The rest of the audit is reading.

## The budget: what always-loaded files are for

Keep `CLAUDE.md` / `AGENTS.md` **under ~200 lines**. Every line is paid on
every session and dilutes every other line. A line earns its place only if
it tells the agent something it **cannot infer** from the code, the repo,
or general competence:

- expensive or dangerous commands, and the cheap/safe alternative
  ("full suite takes 40 min; run `make test-fast` while iterating")
- generated files and where their sources live ("never edit
  `src/api/client.ts`; regenerate from `openapi.yaml`")
- boundaries: what must never be touched, deployed, or sent without a
  human (see [GUARDRAILS.md](GUARDRAILS.md))
- safety rules specific to this repo (data handling, prod access, PII)
- unusual conventions a competent newcomer would get wrong (the one
  blessed pattern, the odd naming rule, the legacy module that looks
  dead but isn't)

What does **not** belong:

- **Generic advice** — "write clean code", "handle errors properly",
  "prefer small functions". The model already knows; the line only costs.
- **Lint/format rules (lint leakage)** — indentation, import order, quote
  style. If a linter or formatter can check it, it lives in the linter
  config and CI, not in prose the agent must re-read forever.
- **Skill content duplicated inline (skill leakage)** — a 60-line deploy
  procedure pasted into `CLAUDE.md` is paid on every session, including
  the 95% that never deploy. It belongs in a skill, loaded on trigger;
  the context file keeps at most a one-line pointer.
- **Prose summaries of the code** — architecture essays go stale the week
  they're written. Point at the real code instead: "auth lives in
  `src/auth/`; copy `src/auth/session.ts` as the pattern." A pointer
  can't drift; a summary can.

## Keep / move / delete / archive

For every section, skill, hook, MCP server, plugin, and memory entry,
pick exactly one:

| Decision | When |
|---|---|
| **Keep** | Still true, still non-inferable, still used. Re-verify against the repo — don't trust the file's own claim. |
| **Move** | True but in the wrong layer: procedure → skill; checkable rule → linter/test/hook; must-always-hold rule → permission/hook/test, not prose; detail → linked doc with a one-line pointer. |
| **Delete** | Generic advice, lint leakage, duplicated skill content, instructions for a model/harness limitation that no longer exists, tools nobody uses. |
| **Archive** | Was true, might be needed again, or you're not sure. Move it to `archive/` (dated, with a one-line reason) instead of deleting. **Archive before deleting** — an audit people fear is an audit that never happens. Anything archived and unmissed for two cycles can go for good. |

Rules that **must always hold** never belong in prose alone. Prose is a
request; a test, hook, or permission is a mechanism. If a line says
"never commit secrets" and nothing mechanically blocks it, the audit's
job is to move that rule into a hook — then the prose line can shrink to
a pointer or disappear.

## Worked examples: keep vs cut

| Line | Verdict | Why |
|---|---|---|
| "`npm run test:all` takes ~40 min and hits the staging DB. Iterate with `npm run test:unit`." | **Keep** | Expensive command; not inferable; saves real time/money. |
| "Never edit `src/generated/` — run `make codegen` after changing `schema/`." | **Keep** | Generated-file boundary; a newcomer would get it wrong. |
| "Payments code is in `src/payments/`; new providers copy `src/payments/stripe.ts`." | **Keep** | Pointer to real code, one line, can't go stale silently. |
| "Write clean, well-structured code with meaningful names." | **Cut** | Generic advice; the model knows. |
| "Use 2-space indent, single quotes, sorted imports." | **Move** | Lint leakage → formatter/linter config + CI. |
| 80 lines of release procedure in `CLAUDE.md` | **Move** | Skill leakage → release skill; keep a one-line pointer. |
| "The API layer uses a repository pattern with…" (40-line essay) | **Cut / pointer** | Prose summary; will drift. Link the gold-standard file. |
| "Always explain your plan before editing" (added for an older, jumpier model) | **Test, then cut** | Compensation for a limitation that may be gone. Remove, run real tasks, keep it out if nothing regresses. |
| "Never force-push to `main`." (prose only) | **Move** | Must-always-hold → branch protection / hook; prose becomes a pointer. |
| Skill installed 6 months ago, never triggered | **Archive** | Installing a skill is not keeping it forever. Its description costs tokens every session. |

## Skills, MCP servers, plugins: usage vs context cost

Every installed skill's description, and every MCP server's tool schemas,
are loaded whether or not they're used. For each one ask:

- **Used?** Check transcripts/logs for actual triggers in the last
  quarter. Unused → archive it. You can reinstall in a minute; you pay
  for it every session until you do.
- **Worth it?** A server with 40 tools used for one call a month is
  renting context by the month. Prefer the CLI, a script, or a narrower
  server.
- **Well-formed?** Skill quality is: a description that says *what* it
  does and *when* to trigger (specific enough to fire on the right tasks
  and stay quiet on the rest), clear numbered steps, and concrete
  examples — not adjectives. Vague description = never triggers, or
  triggers everywhere; both are audit findings.
- **Safe?** Re-read third-party skills/hooks/servers before keeping them:
  what commands they run, what network they touch, what they write.
  Installing was a decision made once; keeping is a decision made every
  quarter. Audit it like a dependency.

## Hooks: paid in wall-clock

Hooks don't cost tokens; they cost time on every matching action. For
each hook: time it, confirm it still fires on what it claims to guard,
and check it fails loudly rather than silently passing. A hook that adds
seconds to every edit, or guards a path that no longer exists, is a
finding. Slow checks belong in CI or a pre-push gate, not in the edit
loop.

## Memory and preferences: recurrence first

Memory goes stale like everything else. For each entry:

- **Still true?** Preferences, people, project facts, and constraints
  expire. Date-check them; archive what's superseded (see
  [MEMORY-AND-HANDOFFS.md](MEMORY-AND-HANDOFFS.md) for typed memory and
  the correction log).
- **Earned?** Don't promote a one-off preference ("use tabs in this
  file") to permanent memory. Recurrence first: it becomes a standing
  rule only after it has actually recurred — otherwise memory fills with
  single-incident scar tissue that fights the next task.
- **In the right layer?** A "preference" that must always hold is a rule,
  and rules belong in tests/hooks/permissions (above), not memory.

## Audit checklist

- [ ] Ran `scripts/audit-agent-files.py`; no always-loaded file over
      budget (or the overage is named and owned)
- [ ] Every `CLAUDE.md` / `AGENTS.md` line is non-inferable: expensive
      commands, generated files, boundaries, safety, odd conventions
- [ ] No generic advice, no lint leakage, no skill content inline
- [ ] Prose summaries replaced with pointers to real code
- [ ] Must-always-hold rules enforced by test/hook/permission, not prose
- [ ] Each skill/MCP server/plugin: used last quarter, cost justified,
      description triggers correctly, contents re-audited for safety
- [ ] Hooks timed; slow or dead hooks moved to CI or removed
- [ ] Memory entries still true; one-offs not promoted; stale archived
- [ ] Everything cut was archived first (dated, with reason), not deleted
      in anger
- [ ] Net effect reported: lines/tokens before → after. Smaller is the
      deliverable.

## This repo, audited

Run against this repo, the audit passes with no flags: the two kit
`CLAUDE.md` files are 51 and 49 lines (budget: 200), the largest skill is
58 lines, and every skill carries a trigger description. (Totals in the
script output count both kits; you install one, so your always-loaded
cost is roughly half.) If a future change pushes a kit file over budget,
that's a finding to fix in the same PR — the kits should model the
discipline they teach.
