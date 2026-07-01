# The nightly changelog loop

- **Slug:** `nightly-changelog-sweep`
- **Number:** 008
- **Category:** Engineering
- **Author:** Matthew Berman
- **Published:** 2026-06-16
- **Modified:** 2026-06-17
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/nightly-changelog-sweep/

## Description
A scheduled coding-agent workflow that reviews the previous day's changes and keeps user-facing release history complete and current.

## Use when
Use this when a project changes frequently enough that user-facing release notes can drift from merged pull requests, commits, deployments, and product changes.

## Prompt
> Each night, review changes from the previous day and update the changelog with anything users should know.

## Steps
1. Collect the previous day's merged pull requests, commits, deployments, and other in-scope changes.
2. Identify which changes affect users and compare them with the current changelog.
3. Add concise dated entries with useful references while preserving existing content and avoiding duplicates.
4. Run the relevant checks and record either the validated update or the fact that no user-facing entry was needed.

## Verification
**Every user-relevant change from the previous day is accounted for.**
The changelog is updated and validated, or the no-change result is recorded.

## Why
A daily reconciliation makes omissions visible while the context is still fresh. Limiting entries to what users should know keeps the changelog useful instead of turning it into a raw commit feed.

## Implementation note
Use the underlying change and product behavior as the source of truth. Commit titles alone can overstate, understate, or misclassify what users experienced.

## Keywords
`AI coding agent`, `nightly changelog`, `release notes workflow`, `changelog automation`, `daily repository review`

## Related loops
- [The docs sweep](overnight-docs-sweep.md)
- [The repository cleanup loop](repository-cleanup-loop.md)
