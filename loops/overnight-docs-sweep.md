# The docs sweep

- **Slug:** `overnight-docs-sweep`
- **Number:** 001
- **Category:** Engineering
- **Author:** Matthew Berman
- **Published:** 2026-06-12
- **Modified:** 2026-06-18
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/overnight-docs-sweep/

## Description
A reusable AI coding-agent workflow for comparing documentation with the current codebase, fixing drift, and opening a reviewable pull request.

## Use when
Use this whenever implementation changes may have left READMEs, setup guides, API references, examples, or runbooks behind.

## Prompt
> Whenever a documentation pass is needed, review the codebase in full and make sure all documentation reflects the current implementation. Update stale documentation, verify the changes, then open a pull request.

## Steps
1. Review implementation changes since the last documentation pass.
2. Compare the repository's documentation with the code, configuration, commands, and behavior that now ship.
3. Update only stale material, then verify commands, links, and examples against the current repository.
4. Run the relevant checks and open a pull request that explains the documentation drift and the fixes.

## Verification
**Documentation matches the current implementation.**
Finish with a reviewable pull request.

## Why
The loop ties documentation to the implementation instead of relying on memory. Requiring a pull request creates a visible diff, a review point, and a durable record of what changed.

## Implementation note
Keep the scope tied to real implementation changes. Do not rewrite accurate documentation just to create activity.

## Keywords
`AI coding agent`, `documentation audit`, `documentation drift`, `documentation maintenance`, `pull request workflow`

## Related loops
- [The production error sweep](production-error-sweep.md)
- [The architecture satisfaction loop](architecture-satisfaction-loop.md)
