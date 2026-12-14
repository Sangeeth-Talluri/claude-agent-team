# Claude Agent Team

### A team of AI agents that builds software end-to-end — with proof, not promises.

![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Works with](https://img.shields.io/badge/works%20with-Claude%20Code%20%2B%20any%20model-blue)
![Setup](https://img.shields.io/badge/setup-15%20minutes-orange)

One agent writing code is a demo. **A team** — PM, architect, builder,
reviewer, tester, security, docs, release — with specs, quality gates, and an
independent verifier is how software actually ships. This repo is that team:
role cards, playbooks, templates, guardrails, and installable kits you copy
into your own repo. Clone it, run the installer, and your next feature goes
idea → spec → plan → build → test → review → ship, with evidence at every step.

![Team diagram](docs/assets/team-diagram.svg)

## See it work (60 seconds)

```text
You:    "Add password reset by email."
PM:     Spec written: flow, expiry 30 min, rate limit, acceptance checks. 3 open questions flagged.
Architect: Plan: 4 atomic steps, touches auth/ + mail/, risk = token storage. Human approval requested.
You:    Approved.
Builder: Step 1-4 implemented in a worktree. Reused existing mailer; no new dependency.
Tester:  14 new tests. Verify bundle: tests ✓ lint ✓ typecheck ✓ build ✓ smoke ✓
Reviewer: 2 findings (token logged at debug; missing expiry test). Builder fixes both.
Security: No secrets in diff, tokens hashed at rest, rate limit proven by test.
Docs:    README + changelog updated in the same PR.
Release: Draft PR opened with evidence bundle attached. You merge — until the trust ladder says otherwise.
```

Full walkthrough: [`examples/todo-api-walkthrough.md`](examples/todo-api-walkthrough.md)

## Quickstart (<15 minutes)

```bash
git clone https://github.com/Sangeeth-Talluri/claude-agent-team.git
cd claude-agent-team
./install.sh /path/to/your/repo        # copies the team kit in; never overwrites
cd /path/to/your/repo
# fill the TODO(owner) items: your real test/lint/build commands
claude                                  # or your agent of choice — see docs/MODEL-AGNOSTIC.md
```

Then give it one small, safe task and watch the gates work. Details:
[`docs/QUICKSTART.md`](docs/QUICKSTART.md).

## The team

| Role | Owns | Never does |
|---|---|---|
| **PM** | Spec, scope, acceptance checks, open questions | Write code |
| **Architect** | Plan, module boundaries, risk call | Skip the risk call |
| **Builder** | Implementation in an isolated worktree | Verify its own work |
| **Reviewer** | Independent diff review, restraint check | Rubber-stamp |
| **Tester / Verifier** | Tests + evidence bundle (tests/lint/types/build/smoke) | Trust claims without runs |
| **Security** | Secrets, auth, input, dependency review | Approve its own exceptions |
| **Docs** | README/changelog/API docs in the same PR | "Docs later" |
| **Release** | PR, changelog, version, rollback note | Merge without the gate |

Role cards with prompts, inputs, outputs, and escalation rules:
[`team/ROLES.md`](team/ROLES.md). How work flows:
[`team/WORKFLOW.md`](team/WORKFLOW.md).

## Playbooks

- [Feature](team/playbooks/feature.md) — idea to shipped PR
- [Bugfix](team/playbooks/bugfix.md) — reproduce first, fix second, regression test always
- [Refactor](team/playbooks/refactor.md) — behaviour frozen, proof by test suite
- [Launch](team/playbooks/launch.md) — release checklist, rollback, announcement drafts
- [Incident](team/playbooks/incident.md) — stop the bleeding, then the postmortem

Templates: [spec](team/templates/spec.md) · [plan](team/templates/plan.md) ·
[handoff](team/templates/handoff.md) · [PR description](team/templates/pr-description.md) ·
[decision record](team/templates/decision-record.md)
Checklists: [quality gates](team/checklists/quality-gates.md) ·
[security review](team/checklists/security-review.md) ·
[release](team/checklists/release.md)

## Installable kits

| Kit | For |
|---|---|
| [`general-agent-control-plane/`](general-agent-control-plane/) | ANY repo — web, mobile, backend, data. Subagents, skills, guard hooks, verification CLI with evidence bundles, spec templates, stack examples (Node/Python/Go/Java/Rust). |
| [`sre-agent-control-plane/`](sre-agent-control-plane/) | Backend / SRE / database repos — service map, incident + production-issue skills. |
| [`bot-company/`](bot-company/) | Persistent bots between sessions — Chief of Staff + project bots, per-bot memory, routines, approvals, review queue. |
| [`plans/`](plans/) | The three build plans behind the kits: PR factory, persistent bots, full-strength team + trust ladder. |
| [`evals/`](evals/) | Skill-routing evals — prove the right skill fires. |

## Non-negotiables

- **The verifier is never the agent that wrote the code.**
- **No evidence bundle = no PR.** Tests/lint/types/build/smoke, actually run.
- **One task = one worktree = one branch = one budget.**
- **Bots draft; humans send, post, and merge** — until trust metrics earn more.
- **A failure is labelled a failure**, with a typed reason. Partial is reported partial.
- **Reuse first, smallest change.** Deleting counts as progress.
- **Secrets never enter prompts, files, or commits.** Guard hooks enforce it.

Full guardrails: [`docs/GUARDRAILS.md`](docs/GUARDRAILS.md) ·
Cost discipline: [`docs/COST-DISCIPLINE.md`](docs/COST-DISCIPLINE.md) ·
Memory & handoffs: [`docs/MEMORY-AND-HANDOFFS.md`](docs/MEMORY-AND-HANDOFFS.md) ·
Agent-file audit: [`docs/AGENT-FILE-AUDIT.md`](docs/AGENT-FILE-AUDIT.md) ·
Evals: [`docs/EVALS.md`](docs/EVALS.md)

## How is this different?

| | Single coding agent | Prompt collections | **Claude Agent Team** |
|---|---|---|---|
| Roles & handoffs | One context does everything | Copy-paste prompts | 8 roles, written handoffs from the record |
| Verification | "Trust me, tests pass" | None | Independent verifier + evidence bundle gate |
| Guardrails | Model's mood | Advice | Hooks that block dangerous ops, approval gates |
| Memory | Session amnesia | None | Per-bot memory, decision records, correction log |
| Cost control | Surprise bills | None | Budgets per task, cheap-model routing, restraint metric |
| Works with | One vendor | Any | Claude Code first, model-agnostic notes included |

## FAQ

**Do I need Claude?** The kits are Claude Code native (subagents, skills,
hooks). Every role/playbook/template is plain Markdown and ports to any agent
that reads instructions — see [`docs/MODEL-AGNOSTIC.md`](docs/MODEL-AGNOSTIC.md).

**Will it merge code by itself?** No. Draft PRs and human merge by default.
The trust ladder in Plan 3 earns autonomy with metrics, never by vibes.

**What does it cost to run?** You bring your own model access. Cost discipline
(budgets, routing, restraint) is built in — see the cost doc.

**Is this a framework I import?** No. It's files you copy into your repo and
own. No runtime dependency, no lock-in, MIT.

## Contributing

Issues and PRs welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). Security:
[SECURITY.md](SECURITY.md). Conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

> The daily agent-ecosystem scan that used to live here now has its own repo:
> [agent-ecosystem-scan](https://github.com/Sangeeth-Talluri/agent-ecosystem-scan).

MIT © Sangeeth Talluri
