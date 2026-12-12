# Cost & token discipline

- **Budget per task** before building; report spend against it in the handoff.
- **Route by difficulty:** cheap/fast models for triage, formatting, and
  sub-tasks; strong models for planning, review, and hard debugging.
- **Reuse first, smallest change:** the cheapest code is code not written;
  deleting counts as progress. Measure **risky-logic test coverage**, not lines.
- **Context hygiene:** repo maps and specs over re-reading the world; prune
  stale context; handoffs from the record instead of re-explaining.
- **Cache-friendly prompts:** stable prefixes, volatile parts last.
- **Judge on billed cost per successful task**, not tokens per attempt.
  Retries with changed approach (max 3), then escalate — loops burn money.
- **Quota honesty:** a 429 is a stop signal for model calls that day, not a
  retry-until-it-works signal.
