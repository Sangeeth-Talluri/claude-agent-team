# Changelog

## Unreleased
- Agent-file audit: `docs/AGENT-FILE-AUDIT.md` periodic playbook/checklist
  (keep/move/delete/archive, ~200-line context budget, lint/skill leakage,
  skill/MCP/hook/memory review) plus dependency-free
  `scripts/audit-agent-files.py` measuring line counts/token estimates and
  flagging over-budget files and weak skill descriptions. Linked from
  README and the release checklist. This repo passes its own audit: kit
  `CLAUDE.md` files are 51 and 49 lines.

## Unreleased — productized (2026-12-12)
- Daily ecosystem scan split into its own repo (agent-ecosystem-scan);
  pointer left in README.
- Team layer added: 8 role cards, workflow with stage gates, 5 playbooks
  (feature/bugfix/refactor/launch/incident), templates, checklists.
- Docs: quickstart, guardrails, cost discipline, memory & handoffs, evals,
  model-agnostic porting notes, launch drafts, social preview.
- `install.sh` one-command kit installer (never overwrites).
- README rebuilt as product page; LICENSE (MIT), CONTRIBUTING, SECURITY,
  CODE_OF_CONDUCT, issue/PR templates added.
- Source attributions scrubbed from plans; ideas kept, rebuilt in own words.
