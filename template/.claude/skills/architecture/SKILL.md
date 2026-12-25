---
name: architecture
description: Use when the user asks to draw, update, review or explain the architecture or system diagram, or when a change adds or removes a component or external dependency and docs/architecture.md no longer matches the code.
---

# Update the architecture doc

`docs/architecture.md` shows the system at a glance: components, external dependencies, data flow. Not classes, functions or file layout.

1. Read `docs/architecture.md`, `GOAL.md` and recent ADRs in `adr/`.
2. Read the code to find what actually exists: top-level modules in `src/`, entry points (CLI, API, jobs), and external services (dependencies in `pyproject.toml`, clients, env vars, URLs). Ignore `experiments/`.
3. List the differences between the doc and the code. If none, say so and stop.
4. Update the doc:
   - Mermaid `flowchart LR`. At most ~10 nodes; group anything smaller. `[( )]` for stores and external services, `[ ]` for our components.
   - Label arrows only when the data flow isn't obvious (`-->|events|`).
   - One line per component and per external dependency: what it does, or what we use it for.
   - Keep parts that aren't built yet, labelled `(planned)`, and drop the label once they are. Remove a part only if it was deleted from the code or the user or an ADR says it was dropped. If you can't tell, ask.
5. If a component or external dependency was added or removed and no ADR covers it, offer in one line to draft one (the `adr` skill).
6. Show the user the diff of the doc.
