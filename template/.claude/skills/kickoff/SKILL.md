---
name: kickoff
description: Use at the start of a project, or when the user says "kickoff", "let's start the project" or "fill in the checklist". Walks CHECKLIST.md, then writes ADR-0001, GOAL.md and docs/architecture.md.
---

# Project kickoff

1. Read `CHECKLIST.md`, `GOAL.md` and any client material in `docs/`.
2. Go through the checklist **one item at a time**. For each: propose an answer from what you know, ask the user to confirm or correct, push back on vague answers ("a lot of data" → how much?). Accept "Out of scope" or "Unknown". Tick items in `CHECKLIST.md` and write the answer under each.
3. Collect every "Unknown" into a list of **questions for the client** and show it to the user.
4. Write `adr/0001-what-we-are-building.md` from `adr/0000-template.md`: scope (POC/MVP/Production), what is in and out, key constraints from the checklist. Status: Proposed, until the client confirms.
5. Fill in `GOAL.md` (objective, now, out of scope).
6. Replace the placeholder in `docs/architecture.md` with a simple Mermaid diagram: the system, external dependencies, main components. Fewer than 10 boxes.
7. Tell the user which files changed and remind them to confirm ADR-0001 with the client.
