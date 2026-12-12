# Security review checklist

- [ ] No secrets in diff, prompts, logs, or handoffs (redacted)
- [ ] AuthN/AuthZ: least privilege, ownership checked on every path
- [ ] Untrusted input validated; injection surfaces reviewed
- [ ] Data exposure: PII minimised, errors don't leak internals
- [ ] New dependencies justified + supply-chain sanity (maintained, licensed)
- [ ] Destructive operations gated by human approval
- [ ] Rate limits / abuse paths considered for public surfaces
