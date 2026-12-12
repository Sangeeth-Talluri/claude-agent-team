# Evals — prove the team works

- **Skill-routing evals** (`evals/`): the right skill/agent fires for the
  right task; measure routing accuracy before trusting autonomy.
- **Gate evals:** seed known-bad diffs (secret in code, missing test on risky
  logic, behaviour change in a refactor) and prove gates catch them.
- **Labelled claims:** every quality/cost claim is marked read-from-source vs
  inferred, complete vs partial. Unpriced/unmeasured stays unknown — never
  estimated into existence.
- **Trust ladder metrics:** evidence-bundle pass rate, reviewer catch rate,
  rollback rate, cost per successful task. Autonomy expands only as these hold.
- **Regression pack:** every incident/bug the team missed becomes a permanent
  eval case.
