# Quality gates checklist

- [ ] Spec gate: acceptance checks runnable, non-goals named
- [ ] Plan gate: atomic steps, risk call, approval if high-risk
- [ ] Build gate: diff matches plan, deviations reported, budget kept
- [ ] Evidence gate: independent verifier bundle green (tests/lint/types/build/smoke)
- [ ] Risky logic (money/auth/deletion/concurrency/untrusted parsing) has tests
- [ ] Review gate: independent verdict, restraint checked
- [ ] Security gate: checklist pass
- [ ] Docs gate: README/changelog updated in same PR
- [ ] Release gate: rollback named, human merges
