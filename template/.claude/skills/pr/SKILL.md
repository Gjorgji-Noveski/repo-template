---
name: pr
description: Use when the user asks to create a PR, pull request or merge request, or to commit and push finished work.
---

# Create a pull request

## 1. Check the change
Run `git status` and `git diff` (against the default branch if already committed).
- **Scope:** does every change serve the task? Point out unrelated edits, debug code, dead code or speculative abstractions (YAGNI) and offer to remove them before going on.
- **Size:** if the diff mixes unrelated topics or is very large, suggest splitting it.
- **Goal:** read `GOAL.md`. Ask: "Does this change GOAL.md?" (finished workstream, new one, something dropped). Update it if yes.
- **Decision:** if the diff adds or removes a dependency, adds a top-level module, changes `docs/architecture.md`, or moves code out of `experiments/`, and no ADR is in the diff, ask: "This looks like a decision. Draft an ADR?" Use the `adr` skill if yes.

## 2. Commit and push
- Branch if on the default branch: `feat/…`, `fix/…`, `chore/…`, lowercase with hyphens.
- Commit message: imperative, under 72 chars, e.g. `Add PubMed fetcher with retry`.
- Run `uv run pre-commit run` if hooks aren't installed. Push.

## 3. Description
Keep it short:

```
## Why
One or two sentences: the goal this serves (link GOAL.md item or ticket).

## What
- Bullet list of changes

## How to test
Commands or steps.

## Decisions
ADR links, or "None".
```

## 4. Open it
Use the host's CLI if available: `gh pr create` (GitHub), `az repos pr create` (Azure DevOps), `glab mr create` (GitLab). Otherwise print the description and the branch so the user can open it in the browser.
