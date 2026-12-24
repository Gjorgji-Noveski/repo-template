# Architecture Decision Records

One short file per important decision: what we decided and why. This makes it easier to track our own reasoning throughout the project. Can be helpful for staying on scope and writing up the final documentation for when the project ends.

**Why:** code shows *what* was built, not *why*. Months later (or when someone new joins, or the client asks "why not X?"), these files answer it in a minute. They also stop us and the coding agent from re-proposing ideas we already dropped, and ADR-0001 makes sure we and the client agree on what we're building.

- **When:** you pick a technology, change direction, drop an approach, or finish an experiment. Your coding assistant and the pre-commit hook will remind you.
- **How:** ask your coding assistant to "write an ADR"; it asks a few questions and drafts it. Commit it with the related code.
- **Never edit an accepted ADR.** Write a new one and mark the old one `Superseded by NNNN`.
- Name files `NNNN-short-title.md`. `0001` is always "what are we building".
