# The repository cleanup loop

- **Slug:** `repository-cleanup-loop`
- **Number:** 012
- **Category:** Engineering
- **Author:** Matthew Berman
- **Published:** 2026-06-16
- **Modified:** 2026-06-17
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/repository-cleanup-loop/

## Description
A repository-hygiene workflow that audits branches, pull requests, commits, and worktrees, recovers valuable changes, and removes proven stale state.

## Use when
Use this when abandoned branches, old worktrees, unclear pull requests, or unmerged commits make it difficult to know which repository state still matters.

## Prompt
> Inspect local and remote branches, pull requests, commits, and worktrees. Recover valuable work and clean everything stale until the repository is current and organized.

## Steps
1. Inventory local and remote branches, open and recently closed pull requests, unmerged commits, and registered worktrees.
2. Classify each item as current, valuable but unfinished, superseded, merged, abandoned, or uncertain, recording evidence and ownership.
3. Recover valuable changes into an appropriate current branch before removing any stale reference.
4. Clean only proven stale state, fetch and prune safely, then rerun the inventory until every remaining item is intentional.

## Verification
**Valuable work is recovered and remaining repository state is intentional.**
Branches, pull requests, commits, and worktrees are current, owned, or safely removed with evidence.

## Why
Inventory and classification separate recoverable work from clutter before cleanup begins. Repeating the inventory proves the repository is organized instead of merely smaller.

## Implementation note
Do not delete uncertain work, discard uncommitted changes, or close someone else's pull request without confirmation. Preserve evidence for every destructive cleanup action.

## Keywords
`AI coding agent`, `repository cleanup`, `git worktree audit`, `branch hygiene`, `pull request triage`

## Related loops
- [The stale-safe batch release loop](stale-safe-batch-release-loop.md)
- [The nightly changelog loop](nightly-changelog-sweep.md)
