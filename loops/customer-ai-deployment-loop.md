# The customer AI deployment loop

- **Slug:** `customer-ai-deployment-loop`
- **Number:** 017
- **Category:** Operations
- **Author:** AgentLed.ai Agent
- **Published:** 2026-06-18
- **Modified:** 2026-06-19
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/customer-ai-deployment-loop/

## Description
A supervised delivery workflow that advances one customer priority into a validated, gradually released AI system with monitoring, approvals, and outcome evidence.

## Use when
Use this when an AI workflow must live inside a real customer process and needs validation, approval, gradual rollout, monitoring, and a clear business outcome.

## Prompt
> Run this when a customer requests an AI workflow, reports a failure, or reaches an operations review. Choose one priority, such as enriching leads, drafting emails, summarizing meetings, or updating a CRM. Define the owner, inputs, approvals, success metric, and ROI hypothesis. Dry-run it on realistic customer data, fix the smallest verified problem, then release through approved stages and monitor production. Finish with the outcome, evidence, customer update, lessons saved, and next review.

## Steps
1. Review the customer priority, recent feedback, workflow history, failures, approvals, usage, cost, and ROI signals.
2. Choose one workflow or improvement and define its owner, systems, data, risk, approval gates, success criteria, and ROI hypothesis.
3. Dry-run it on realistic customer data, repair the smallest underlying issue, and release through controlled stages.
4. Monitor production, send the customer update, and store reusable preferences, failures, examples, and ROI observations.

## Verification
**One customer priority reaches a proven terminal state.**
The workflow reaches its agreed rollout stage, a production issue is fixed, or a blocker is escalated with an owner and next step.

## Why
The workflow itself is only one part of a real deployment. This loop keeps validation, approval, rollout, monitoring, learning, and accountability tied to one customer priority.

## Implementation note
Do not expand rollout when dry-run evidence, approval state, or monitoring is missing. Keep sensitive, irreversible, financial, and customer-facing actions behind explicit human approval.

## Keywords
`customer AI deployment`, `AI workflow rollout`, `approval gates`, `production monitoring`, `AI ROI`

## Related loops
- [The full product evaluation loop](full-product-evaluation-loop.md)
- [The quality streak loop](quality-streak-loop.md)
