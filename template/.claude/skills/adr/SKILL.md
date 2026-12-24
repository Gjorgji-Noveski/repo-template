---
name: adr
description: Use when the user asks to write, draft or record an ADR or decision, or accepts your offer to record one (technology choice, direction change, dropped approach, experiment conclusion, etc.).
---

# Write an ADR

1. Read `adr/` to find the next number and any ADR this one supersedes.
2. Ask at most 3 short questions, only for what you can't infer from the conversation: why now, what alternatives were considered, what we accept as a downside.
3. Write `adr/NNNN-short-title.md` from `adr/0000-template.md`, removing the `<Example: ...>` lines and HTML comments. Under one page. Status: Accepted, unless the user says it still needs agreement. Date: today.
4. If it supersedes an older ADR, change only that ADR's Status line to `Superseded by NNNN`.
5. If the decision adds or removes a component or external dependency, update `docs/architecture.md`. If it changes direction, update `GOAL.md` (move dropped work to "Out of scope / abandoned").
6. Show the user the ADR.
