# NNNN. Decision title
<Example: 0003. Use Amazon Bedrock (Sonnet 5) for abstract summarisation>

- Status: Proposed        <!-- Proposed | Accepted | Superseded by NNNN -->
- Date: YYYY-MM-DD
- Scope: POC              <!-- POC | MVP | Production -->

## Context
Why we have to decide this now, and the constraints. 2-4 sentences.

<Example: We need to summarise ~5,000 PubMed abstracts per day. The client's data must stay in their AWS account, and the POC ends in 4 weeks.>

## Decision
We will ...

<Example: We will call Claude through Amazon Bedrock in the client's AWS account.>

## Alternatives considered
- Option: rejected because ...

<Example: OpenAI API, rejected because data would leave the client's AWS account. Self-hosted open-source model, rejected because setup takes longer than the POC allows.>

## Consequences
What becomes easier or harder, what we accept, follow-ups.

<Example: No new vendor contract needed. We depend on Bedrock quotas, so we must request a limit increase before production. Cost is per token; we'll track it weekly.>
