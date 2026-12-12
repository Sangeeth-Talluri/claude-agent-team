# Walkthrough: "Add due dates to the todo API"

A small feature, full team workflow. Artifacts abbreviated; templates in
`../team/templates/`.

## 1. PM spec (excerpt)
Scope: optional `due_at` (ISO 8601, UTC) on create/update; list filter
`?due_before=`. Non-goals: reminders, recurrence, timezones per user.
Acceptance: migration reversible; invalid date → 422; filter covered by tests;
existing clients unaffected (field optional).

## 2. Architect plan (excerpt)
Steps: (1) migration + model, (2) API validation, (3) filter + index,
(4) docs. Risk: low — additive column. Rollback: drop column, revert PR.
Reuse: existing validation helper; no new dependency.

## 3. Builder
Worktree `feat/due-dates`, 4 commits matching plan steps, 11 new tests.
Deviation reported: filter uses `<` not `<=` (spec said "before") — PM confirms.

## 4. Verifier evidence bundle
```text
tests:      142 passed (11 new)          ✓
lint:       clean                        ✓
typecheck:  clean                        ✓
build:      ok                           ✓
smoke:      POST /todos {due_at} → 201; bad date → 422   ✓
```

## 5. Reviewer + Security
Reviewer: index name collides with convention — renamed. Restraint: could the
filter reuse the existing query builder? Yes — done, −30 lines.
Security: no new surface; input validated; no secrets in diff. Pass.

## 6. Docs + Release
README API table + changelog in same PR. Draft PR opened with evidence bundle
and rollback note. Human merges. Total human time: spec approval + merge.
