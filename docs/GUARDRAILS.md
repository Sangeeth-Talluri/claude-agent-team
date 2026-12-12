# Guardrails — never strip these

1. **Verifier ≠ builder.** Independent verification with an evidence bundle.
2. **Approval gate.** High-risk changes (data, auth, money, public API,
   destructive ops) need named human approval before building/merging.
3. **Sandbox + write scope.** Agents work in isolated worktrees/branches;
   writes outside scope are blocked, not warned about.
4. **Secrets hygiene.** Credentials never enter prompts, files, commits, or
   handoffs. Guard hooks block dangerous operations mechanically.
5. **Honest failure.** Failures are labelled with typed reasons
   (quota/auth/rate-limit/tool/model); partial is reported partial; cleanup
   that can't read its target fails loudly.
6. **Bots draft, humans send.** External posts, emails, and merges stay
   human until trust metrics earn autonomy (Plan 3 trust ladder).
7. **Budgets.** One task = one budget. Overruns escalate, never silently spend.
8. **No fake proof.** Tests actually run; numbers actually measured; author
   benchmarks labelled as such.
