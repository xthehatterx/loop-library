# The fresh-clone loop

- **Slug:** `fresh-clone-loop`
- **Number:** 025
- **Category:** Engineering
- **Author:** 0xUmbra
- **Published:** 2026-06-18
- **Modified:** 2026-06-19
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/fresh-clone-loop/

## Description
A disposable-environment workflow that follows the README from scratch, fixes every hidden setup assumption, and restarts until onboarding works cleanly.

## Use when
Use this to test whether a repository's onboarding instructions work in a clean environment without undocumented help.

## Prompt
> Clone [repository] into a disposable environment and follow only its README to the documented ready state, such as running the app or building the package. When a step fails or assumes missing knowledge, record the gap, fix the setup or documentation issue, discard the environment, and start again. Carry no dependencies, configuration, credentials, or repairs between attempts. Stop when one uninterrupted fresh clone reaches that state, progress stalls, or [budget] ends. Return exact commands, gaps closed, and remaining blockers.

## Steps
1. Create a disposable environment with no project dependencies or configuration carried over from another checkout.
2. Fresh-clone the repository and follow only the README, recording every missing step, hidden assumption, and failure.
3. Fix the smallest setup or documentation gap, discard the environment completely, and begin again.
4. Repeat until one clean run reaches the documented ready state without intervention, then report the exact commands and gaps closed.

## Verification
**A clean environment reaches the documented ready state using only the README.**
The final run uses only the onboarding guide and needs no unstated dependency, configuration, or manual repair.

## Why
Destroying the environment after each repair prevents local state from hiding the next problem. The final uninterrupted run is direct evidence that the README, not the operator's memory, is sufficient.

## Implementation note
Use an isolated disposable environment and review the repository before executing it. Never copy personal credentials into the test environment or run untrusted setup scripts on a production host.

## Keywords
`fresh clone loop`, `README verification`, `developer onboarding test`, `clean environment setup`, `repository documentation workflow`

## Related loops
- [The docs sweep](overnight-docs-sweep.md)
- [The repository cleanup loop](repository-cleanup-loop.md)
