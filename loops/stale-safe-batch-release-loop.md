# The stale-safe batch release loop

- **Slug:** `stale-safe-batch-release-loop`
- **Number:** 013
- **Category:** Operations
- **Author:** Matthew Berman
- **Published:** 2026-06-16
- **Modified:** 2026-06-17
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/stale-safe-batch-release-loop/

## Description
A release-coordination workflow that excludes stale or unfinished work, combines valid changes, and ships complete artifacts from the latest integrated main.

## Use when
Use this when several branches or pull requests may be ready at once and the release must avoid stale worktrees, partial overlays, and incomplete changes.

## Prompt
> Review pending changes and pull requests, exclude stale or unfinished work, combine the valid changes, and release them together.

## Steps
1. Fetch current repository and pull-request state, then inspect every candidate change for freshness, completeness, ownership, checks, and dependencies.
2. Exclude stale, superseded, conflicting, or unfinished work and record why each candidate was omitted.
3. Integrate the valid changes, rerun the combined checks, and select the newest main revision that contains the full batch.
4. Release complete artifacts from a clean checkout, serialize the deployment, and verify production before closing the batch.

## Verification
**Only current, complete changes ship in the combined release.**
The released revision is the latest integrated main that contains every selected change.

## Why
Evaluating all candidates before integration prevents stale code from entering a release through convenience or worktree confusion. Releasing from integrated main proves the deployed artifact matches the reviewed batch.

## Implementation note
The candidate diff selects what belongs in the batch, but deployment must use complete artifacts from the latest integrated main. Never deploy from a task worktree or partial file overlay.

## Keywords
`AI release operations`, `batch release`, `stale code prevention`, `pull request coordination`, `deployment safety`

## Related loops
- [The repository cleanup loop](repository-cleanup-loop.md)
- [The post-release baseline loop](post-release-baseline-loop.md)
