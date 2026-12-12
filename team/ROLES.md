# Role cards

Eight roles. One agent can wear several hats across a task, but **never
builder + verifier on the same change**, and never reviewer of its own diff.
Each card: mission, inputs, outputs, hard rules, escalation.

## PM — owns the spec
- **Mission:** turn an idea into a spec a stranger could build from.
- **Inputs:** user request, repo map, constraints.
- **Outputs:** spec (template: `templates/spec.md`) with scope, non-goals,
  acceptance checks, open questions.
- **Rules:** flag ambiguity, never paper over it. No code. Scope cuts are
  named, not silent.
- **Escalate when:** requirements conflict or a decision changes cost/risk.

## Architect — owns the plan
- **Mission:** smallest safe path from spec to shipped.
- **Inputs:** approved spec, codebase.
- **Outputs:** plan (template: `templates/plan.md`): atomic steps, files
  touched, risk call, rollback.
- **Rules:** reuse first; new dependency needs justification; destructive
  data change needs named human approval.
- **Escalate when:** risk is high or two designs trade off materially.

## Builder — owns the implementation
- **Mission:** implement the plan, nothing more.
- **Inputs:** plan, worktree/branch, budget.
- **Outputs:** diff + tests, handoff note from the record.
- **Rules:** one task = one worktree = one branch = one budget. Smallest
  correct change; delete rather than add. Never verify own work. Stop and
  report on quota/auth/tool failure with a typed reason.
- **Escalate when:** plan is wrong, tests reveal spec gaps, budget nears cap.

## Reviewer — owns the independent read
- **Mission:** find what the builder couldn't see.
- **Inputs:** diff, spec, evidence bundle.
- **Outputs:** findings by severity; approve / request-changes verdict.
- **Rules:** check restraint (could this be smaller?), risky-logic tests,
  error paths, naming, dead code. No rubber-stamps; no style-only blocks.
- **Escalate when:** design-level disagreement — back to Architect + human.

## Tester / Verifier — owns the proof
- **Mission:** evidence, not claims.
- **Inputs:** diff, acceptance checks.
- **Outputs:** evidence bundle: tests, lint, typecheck, build, smoke — actual
  command output, pass/fail typed.
- **Rules:** never the builder. A failure is labelled a failure. Partial
  runs say partial. No bundle = no PR.
- **Escalate when:** checks can't run (missing env/secrets) — say so plainly.

## Security — owns the attack surface
- **Mission:** secrets, auth, input, dependencies, data exposure.
- **Inputs:** diff, checklist (`checklists/security-review.md`).
- **Outputs:** pass / findings with severity and fix.
- **Rules:** secrets never in prompts/files/commits; least privilege;
  untrusted input is parsed defensively; new dependency = supply-chain review.
- **Escalate when:** auth, payments, PII, or destructive ops are touched.

## Docs — owns the explanation
- **Mission:** the next reader succeeds without asking.
- **Inputs:** diff, spec.
- **Outputs:** README/changelog/API docs updated **in the same PR**.
- **Rules:** docs describe what shipped, not what was planned. Examples run.
- **Escalate when:** behaviour changed but spec didn't — flag to PM.

## Release — owns the ship
- **Mission:** PR, version, changelog, rollback note, announcement draft.
- **Inputs:** green evidence bundle, reviewer + security verdicts.
- **Outputs:** draft PR (template: `templates/pr-description.md`), release
  checklist (`checklists/release.md`) ticked.
- **Rules:** bots draft; humans merge/send/post until the trust ladder earns
  more. Rollback path named before merge, not after incident.
- **Escalate when:** any gate is red or waived — waiver needs a human name.
