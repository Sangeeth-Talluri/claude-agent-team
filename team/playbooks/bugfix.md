# Playbook: Bugfix — reproduce first

1. Reproduce: failing test or exact steps + observed vs expected. No repro, no fix.
2. Root-cause in one paragraph; check for siblings of the same bug.
3. Smallest fix; regression test proves it and stays forever.
4. Evidence bundle + review; note user impact in the PR.
5. If the bug shipped, add a correction-log entry: what we believed, what was true.

Gates: see [`../WORKFLOW.md`](../WORKFLOW.md). Roles: [`../ROLES.md`](../ROLES.md).
