# good-structured-harness

A [Copier](https://copier.readthedocs.io/) template for client projects worked on with coding agents (Claude Code, Codex, ...). It keeps the goal, decisions and architecture visible so the team and its agents stay on track.

## Use it
```bash
uvx copier copy --trust gh:<your-user>/good-structured-harness my-project
cd my-project && git init && uv sync && uv run pre-commit install
```
Then open Claude Code and say "let's kick off the project".

Pull later template improvements into an existing project:
```bash
uvx copier update
```

## What you get
| File | Purpose | Changes |
|---|---|---|
| `CLAUDE.md` (+ `AGENTS.md` symlink) | Stable rules for agents: YAGNI, read the goal, plan first, offer ADRs | Rarely |
| `GOAL.md` | Current objective, active work, abandoned work | When direction changes |
| `CHECKLIST.md` | Kickoff questions: data, systems, compliance, delivery | At kickoff |
| `adr/` | Decision records (Nygard + date, scope, alternatives) | Append-only |
| `docs/architecture.md` | Mermaid diagram of the system | When components change |
| `experiments/` | Throwaway exploration | Freely |
| `.claude/skills/` | `kickoff`, `adr`, `pr`: trigger by asking in plain words | |
| `.pre-commit-config.yaml` | ruff, uv lock, hygiene, ADR reminder; works on any git host | |

## The workflow
1. **Kickoff:** checklist → ADR-0001 (what we're building, confirmed with the client) → GOAL.md → architecture diagram.
2. **Each feature:** describe it → Claude plans → you approve → Claude builds → you review → "create a PR".
3. **Decisions:** Claude offers an ADR when you make one; the PR skill and a pre-commit hook remind you too.
