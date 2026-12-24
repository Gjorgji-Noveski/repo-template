# repo-template

A [Copier](https://copier.readthedocs.io/) template for client projects worked on with coding agents (Claude Code, Codex, ...). It keeps the goal, decisions and architecture visible so the team and its agents stay on track.

## Use it
```bash
uvx copier copy --trust gh:<your-user>/repo-template my-project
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
1. **Kickoff:** open Claude Code and say "let's kick off the project". Claude walks through `CHECKLIST.md` with you, then writes:
   - `adr/0001`: what we're building (POC/MVP/production). Confirm it with the client.
   - `GOAL.md`: the objective and current work.
   - `docs/architecture.md`: a simple diagram.
2. **Each feature:** describe it → Claude plans → you approve → Claude builds → you review → "create a PR".
3. **Along the way:** when a decision is made, Claude offers to write an ADR. The PR skill and a pre-commit hook remind you too.
