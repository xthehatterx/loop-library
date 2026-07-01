# The sub-50 ms page-load loop

- **Slug:** `sub-50ms-page-load-loop`
- **Number:** 003
- **Category:** Engineering
- **Author:** Matthew Berman
- **Published:** 2026-06-12
- **Modified:** 2026-06-17
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/sub-50ms-page-load-loop/

## Description
A performance optimization workflow for coding agents that uses one repeatable benchmark and stops only when every target page meets the threshold.

## Use when
Use this when a product has a defined set of routes, a stable performance harness, and a 50 ms target that maps to a specific metric and environment.

## Prompt
> Continue optimizing the code for speed. After each significant change, measure page-load performance across every page under the same repeatable test conditions. Continue until every page loads in under 50 ms.

## Steps
1. Define the exact metric, routes, test environment, warm-up behavior, and number of benchmark runs.
2. Capture a baseline for every target page before making changes.
3. Make one significant optimization, rerun the same benchmark, and inspect regressions across all routes.
4. Continue until every page meets the threshold under the original test conditions.

## Verification
**Every page loads in under 50 ms.**
Use the same benchmark and confirm there are no regressions.

## Why
The fixed harness prevents performance work from turning into anecdotal tuning. Measuring every route after each change catches local wins that quietly slow down another page.

## Implementation note
Page load can mean server response, render completion, or a browser timing metric. Name the metric and hardware explicitly so the 50 ms target is reproducible and meaningful.

## Keywords
`AI coding agent`, `page load optimization`, `performance benchmark`, `web performance workflow`, `50 ms page load`

## Related loops
- [The architecture satisfaction loop](architecture-satisfaction-loop.md)
- [The production error sweep](production-error-sweep.md)
