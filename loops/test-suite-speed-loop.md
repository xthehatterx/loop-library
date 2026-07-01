# The test-suite speed loop

- **Slug:** `test-suite-speed-loop`
- **Number:** 011
- **Category:** Engineering
- **Author:** Matthew Berman
- **Published:** 2026-06-16
- **Modified:** 2026-06-17
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/test-suite-speed-loop/

## Description
A performance workflow for reducing test runtime under repeatable conditions without weakening coverage, assertions, isolation, or behavior.

## Use when
Use this when slow tests are delaying local feedback or continuous integration and the project has stable commands for measuring runtime and coverage.

## Prompt
> Optimize the test suite to run as quickly as possible without reducing coverage or changing behavior.

## Steps
1. Record the full-suite runtime, coverage, environment, worker settings, and repeatable timing method.
2. Profile the suite to find expensive setup, redundant work, poor isolation, unnecessary integration paths, or safe parallelization opportunities.
3. Make one optimization at a time, then rerun the full suite and compare timing, coverage, and behavior.
4. Stop at the agreed runtime target or diminishing-returns rule with all original checks still passing.

## Verification
**The suite is faster with no coverage or behavior regression.**
Repeatable timing, the full passing suite, and the original coverage report prove the result.

## Why
A fixed baseline prevents speed work from quietly trading away coverage or correctness. Profiling directs effort toward measured bottlenecks instead of speculative rewrites.

## Implementation note
Define a runtime target or diminishing-returns rule before starting. Faster tests are not an improvement if they become flaky, order-dependent, or less representative.

## Keywords
`AI coding agent`, `test suite performance`, `faster CI`, `test optimization`, `coverage preservation`

## Related loops
- [The 100% test coverage loop](100-percent-test-coverage-loop.md)
- [The sub-50 ms page-load loop](sub-50ms-page-load-loop.md)
