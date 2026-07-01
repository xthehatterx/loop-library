# The post-release baseline loop

- **Slug:** `post-release-baseline-loop`
- **Number:** 015
- **Category:** Operations
- **Author:** Matthew Berman
- **Published:** 2026-06-16
- **Modified:** 2026-06-17
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/post-release-baseline-loop/

## Description
A triggered release workflow that runs standard benchmarks against the completed release and records a reproducible baseline for future comparisons.

## Use when
Use this immediately after a release when future regressions or improvements need to be measured against the exact version now in production.

## Prompt
> After current releases finish, run the standard benchmarks and record the results as the new baseline.

## Steps
1. Confirm every in-scope release is complete and record the production revision or artifact identity.
2. Run the standard benchmark suite under its documented environment, data, warm-up, and repetition rules.
3. Investigate invalid or unstable runs, then rerun only under the same documented conditions.
4. Store the final results with the release identity and benchmark metadata, and mark them as the new comparison baseline.

## Verification
**The new baseline belongs to the completed release.**
Revision, environment, benchmark version, conditions, and results are recorded together.

## Why
Tying the baseline to a verified release creates a trustworthy reference point for later performance and quality work. Recording the conditions prevents unrelated environment changes from masquerading as product changes.

## Implementation note
Do not overwrite the previous baseline until the release identity and benchmark run are verified. Keep historical baselines available for trend analysis.

## Keywords
`AI release operations`, `post-release benchmark`, `performance baseline`, `release verification`, `benchmark history`

## Related loops
- [The stale-safe batch release loop](stale-safe-batch-release-loop.md)
- [The test-suite speed loop](test-suite-speed-loop.md)
