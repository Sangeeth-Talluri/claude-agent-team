# Quickstart — your first team-built change in <15 minutes

## 1. Install (2 min)

```bash
git clone https://github.com/Sangeeth-Talluri/claude-agent-team.git
cd claude-agent-team
./install.sh /path/to/your/repo
```

The installer copies the general control-plane kit (subagents, skills, guard
hooks, verification CLI, spec templates) plus the `team/` playbooks into your
repo. It **never overwrites** existing files — conflicts are listed for you to
merge by hand. For a backend/SRE/database repo, pass `--sre` to install the
SRE kit instead.

## 2. Fill the TODOs (5 min)

Search your repo for `TODO(owner)`. The ones that matter:

- `CLAUDE.md` — project name, stack, your **real** build/test/lint commands.
- `.claude/skills/verify/verify.config.yaml` — copy the example, put your real
  commands in (test, lint, typecheck, build, smoke).
  `general-agent-control-plane/STACK_EXAMPLES.md` has ready sets per stack.
- `.claude/skills/repo-map/REPO_MAP.md` — your top modules, one line each.

## 3. First task (5 min)

Open your agent in the repo and ask for one small, safe change:

> "Use the team workflow: PM spec first, then plan, then build.
> Task: add a `--version` flag / fix this typo / add one test."

Watch for the gates: a spec with acceptance checks, a plan with a risk call,
implementation in isolation, and an **evidence bundle** (test/lint/type/build/
smoke output) before any PR. If a gate is skipped, that's a bug — file it.

## 4. Grow into it

1. Enable roles one at a time: planner + verifier first, builder last.
2. Draft PRs only until the evidence bundles bore you (that's trust forming).
3. Add the persistent bots (`bot-company/`) when you want work triaged
   between sessions.
4. Read Plan 3 (`plans/claude-agent-team-from-zero-plan.md`) before granting
   any auto-merge. The trust ladder is earned with metrics.

## Troubleshooting

- **Hooks not firing:** `chmod +x .claude/hooks/*.sh`
- **Verify skill can't find commands:** your `verify.config.yaml` still has
  example values — put real ones in.
- **Agent ignores the workflow:** point it at `team/WORKFLOW.md` explicitly
  for the first few tasks; habits form fast.
