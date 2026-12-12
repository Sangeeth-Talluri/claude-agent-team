# Playbook: Incident — stop the bleeding

1. Declare: impact, scope, owner, comms channel. Mitigate before diagnosing deeply.
2. Rollback/feature-flag first if available; evidence over theories.
3. Timeline from the record (logs, deploys), secrets redacted.
4. Fix via bugfix playbook; regression test + alert for this failure mode.
5. Postmortem: blameless, typed causes, action items with owners and dates.

Gates: see [`../WORKFLOW.md`](../WORKFLOW.md). Roles: [`../ROLES.md`](../ROLES.md).
