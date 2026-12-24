# repo-template

A [Copier](https://copier.readthedocs.io/) template for client projects worked on with coding agents (Claude Code, Codex, ...).

The aim of this repo is to provide a scaffold/template you can use, that makes the project's goal, decisions, and architecture visible, so that the team and the coding assistant stay on track.


## How to use it

Install [uv](https://docs.astral.sh/uv/) if you don't have it:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then:

```bash
uvx copier copy --trust gh:Gjorgji-Noveski/repo-template my-project
cd my-project
git init && uv sync && uv run pre-commit install
```

## How the workflow is envisioned if you are using this template

1. **Check you're ready.** Go through `CHECKLIST.md` by yourself or with your agent. Answering the checklist items ensures you don't miss anything.
2. **Write the goal.** GOAL.md is where the project's goal should be. This is in 1 or 2 sentence max what are both us and the client envisioning getting at the end of the project
3. **Create an Architecture Decision Record(ADR) 0001.** The first ADR tells us what we are building, the rest explain the decisions we took in this project moving forward. 
4. **Sketch the architecture.** This solidifies in everyone's head what are the components you are planning on building, or what components already are relevant.
5. **Build.** We build features as each person wants to. From time to time we create new ADRs, update the architecture diagram, and perhaps Goal. There are skills in place which the coding assistant should pick up that reminds you when a new ADR or update to architecture diagram needs to happen.
