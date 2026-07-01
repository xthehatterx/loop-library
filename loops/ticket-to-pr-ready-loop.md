# The ticket-to-PR-ready loop

- **Slug:** `ticket-to-pr-ready-loop`
- **Number:** 016
- **Category:** Engineering
- **Author:** Hiten Shah
- **Published:** 2026-06-18
- **Modified:** 2026-06-19
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/ticket-to-pr-ready-loop/

## Description
A bounded engineering workflow that turns a ticket, failing behavior, or customer complaint into a proven root cause, minimal patch, and reviewer-ready handoff.

## Use when
Use this when a real but loosely written ticket, bug report, or customer complaint needs to become a bounded engineering change with enough proof for a fast review.

## Prompt
> Take a ticket, bug report, failing behavior, or customer complaint and turn it into a review-ready patch. Reproduce the failure in the smallest representative environment, prove the root cause, make the smallest credible fix, and rerun the original reproduction plus relevant regression tests. If the issue cannot be reproduced after two serious attempts, say so. Do not fold unrelated refactors into the patch. Finish with the cause, changed files, before-and-after proof, risks, and pull-request summary.

## Steps
1. State the expected and actual behavior, then reproduce the failure in the smallest representative environment.
2. Trace the behavior to a root cause and confirm the causal link with evidence.
3. Implement the smallest credible fix, avoiding unrelated cleanup or hidden refactors.
4. Repeat the original reproduction, run relevant regression checks, and package the result for review.

## Verification
**The failure is fixed, verified, and ready for review.**
The issue reproduces before the fix, no longer reproduces afterward, and relevant regression checks pass.

## Why
The loop closes the gap between something being wrong and a reviewer being able to trust the patch. Reproduction, evidence, bounded scope, and a structured handoff remove the detective work from review.

## Implementation note
Match the proof to the failure: screenshots or recordings for UI issues, tests or logs for backend behavior, benchmark deltas for performance, and sanitized traces for integrations.

## Keywords
`AI coding agent`, `ticket to pull request`, `bug reproduction`, `root cause analysis`, `review-ready patch`

## Related loops
- [The production error sweep](production-error-sweep.md)
- [The quality streak loop](quality-streak-loop.md)
