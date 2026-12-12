# Playbook: Feature — idea to shipped PR

1. PM writes spec from `templates/spec.md`; acceptance checks are runnable.
2. Architect plans atomic steps + risk call; human approves if high-risk.
3. Builder implements in a worktree, tests included, reuse-first.
4. Verifier produces the evidence bundle; Reviewer + Security verdicts.
5. Docs in the same PR; Release opens draft PR with rollback note.
6. Human merges. Changelog entry ships with the feature, not after.

Gates: see [`../WORKFLOW.md`](../WORKFLOW.md). Roles: [`../ROLES.md`](../ROLES.md).
