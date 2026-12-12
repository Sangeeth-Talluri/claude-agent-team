# Workflow — idea to shipped, with gates

```text
Idea ─▶ PM spec ─▶ Architect plan ─▶ [human approval if high-risk]
     ─▶ Builder (worktree) ─▶ Tester evidence bundle ─▶ Reviewer
     ─▶ Security ─▶ Docs ─▶ Release draft PR ─▶ human merge
```

## Stage gates (all must pass, in order)

1. **Spec gate** — scope, non-goals, acceptance checks written. Open
   questions answered or explicitly deferred.
2. **Plan gate** — atomic steps, files touched, risk call. High risk
   (data, auth, money, public API) needs human approval before building.
3. **Build gate** — diff matches plan; deviations reported, not hidden.
   Budget respected; failures typed (quota/auth/tool/model), never silent.
4. **Evidence gate** — verifier (not builder) runs tests/lint/typecheck/
   build/smoke; bundle attached. Red gate = back to Builder.
5. **Review gate** — independent reviewer verdict; restraint checked.
6. **Security gate** — checklist pass for the diff's surface.
7. **Docs gate** — docs/changelog in the same PR.
8. **Release gate** — PR description complete, rollback named, human merges.

## Handoffs

Every handoff is built **from the record** (spec, plan, diff, command
output), never from an agent's memory of what it meant to do. Use
`templates/handoff.md`. Secrets are redacted before any handoff is written.

## Parallelism

Independent tasks run in parallel worktrees, one budget each. Dependent tasks
queue. The lead surfaces only decisions and blockers to the human, with
options and the cost of waiting.

## When things fail

- Retry with a **changed approach**, max 3 per task, then escalate with the
  typed failure and what was tried.
- Partial completion is reported as partial, with exactly what remains.
- A blocked task never silently becomes a different task.
