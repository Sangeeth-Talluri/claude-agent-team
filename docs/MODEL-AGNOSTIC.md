# Model-agnostic notes

The kits are Claude Code native: subagents (`.claude/agents/`), skills
(`.claude/skills/`), hooks (`.claude/settings.json`), `CLAUDE.md`.

Everything else is plain Markdown and ports anywhere:

| Concept | Claude Code | Elsewhere |
|---|---|---|
| Role cards | `.claude/agents/*.md` | System prompts / agent definitions in your harness |
| Skills | `.claude/skills/*/SKILL.md` | Instruction files your agent loads on demand |
| Guard hooks | settings hooks + shell scripts | Pre-tool hooks / CI checks / wrapper scripts |
| Project rules | `CLAUDE.md` | `AGENTS.md` or your tool's rules file |
| Evidence bundle | verify skill + CLI | Same commands in CI; bundle = job artifacts |

Rules that survive every port: verifier ≠ builder, evidence before PR,
approval gates, budgets, honest typed failure. If your harness can't enforce
a gate mechanically, enforce it in CI — a gate that depends on the model
remembering is not a gate.
