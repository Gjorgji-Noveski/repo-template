# Kickoff checklist

Go through this at kickoff, e.g. ask Claude: "go through CHECKLIST.md with me". Answer each item or mark it **Out of scope**. Unknowns become questions for the client.

## Data
- [ ] Volume of data (now and expected growth)
- [ ] Types of data (structured, documents, images, PII?)
- [ ] Data locations (where it lives, who grants access)

## System
- [ ] Critical components (what must not break)
- [ ] Existing client systems to integrate with
- [ ] Deployment target and environments (dev/prod, cloud account)
- [ ] Auth and access (who uses it, how they log in)
- [ ] Latency / scale expectations
- [ ] Cost limits

## Compliance
- [ ] Specific compliance requirements (HIPAA, GDPR, SOC2, data residency...)

## Delivery
- [ ] POC, MVP or production? What "done" means
- [ ] Who owns and runs it after handover
- [ ] Where the code lives (repo host) and what tooling we can use there

## When done
1. List the unknowns as questions for the client.
2. Write `adr/0001-what-we-are-building.md`: scope (POC/MVP/Production), what's in and out, key constraints. Confirm it with the client.
3. Fill in `GOAL.md`.
4. Draw a simple diagram in `docs/architecture.md` (fewer than 10 boxes).
