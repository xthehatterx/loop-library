# The architecture satisfaction loop

- **Slug:** `architecture-satisfaction-loop`
- **Number:** 002
- **Category:** Engineering
- **Author:** Peter Steinberger
- **Published:** 2026-06-12
- **Modified:** 2026-06-17
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/architecture-satisfaction-loop/

## Description
A bounded refactoring workflow that live-tests the system, runs an independent review, commits checkpoints, and records progress.

## Use when
Use this for a deliberate architectural refactor where the destination can be stated in concrete terms and the current system can be tested after each meaningful change.

## Prompt
> Refactor until you are happy with the architecture. After each significant step, live-test the system, run autoreview, and commit. Track progress in /tmp/refactor-{projectname}.md.

## Steps
1. Write down the architectural target, constraints, and current risks before editing code.
2. Make one significant, reviewable change at a time.
3. Live-test the affected behavior and run an independent review after each significant step.
4. Commit each verified checkpoint and update the temporary progress file with decisions, blockers, and the next action.

## Verification
**The architecture is satisfactory and checks pass.**
Live-test, autoreview, and commit each significant step.

## Why
Small verified checkpoints reduce refactor risk and preserve rollback points. The progress file keeps the goal and decisions available across long sessions or handoffs.

## Implementation note
Define what satisfactory means before starting, such as module boundaries, dependency direction, passing tests, and acceptable performance. A subjective stop condition can otherwise run indefinitely.

## Keywords
`AI coding agent`, `architecture refactor`, `autoreview`, `incremental refactoring`, `coding agent workflow`

## Related loops
- [The docs sweep](overnight-docs-sweep.md)
- [The sub-50 ms page-load loop](sub-50ms-page-load-loop.md)
