# The architecture-preserving code refactor loop

- **Slug:** `architecture-preserving-code-refactor-loop`
- **Number:** 069
- **Category:** Engineering
- **Author:** Subramanyam Badhika (@subbu6699)
- **Published:** 2026-06-24
- **Modified:** 2026-06-24
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/architecture-preserving-code-refactor-loop/

## Description
An AI coding-agent workflow for improving a targeted code area through dependency mapping, atomic refactors, baseline tests, and downstream regression checks without changing architecture or public contracts.

## Use when
Use this for a focused readability, typing, maintainability, or performance refactor whose intended behavior and public contracts should remain unchanged.

## Prompt
> Refactor [target] toward [measurable goal] in [repository]. If the target or goal is missing, ask and stop. Record current behavior and affected dependencies; select representative tests for boundaries and failure modes, then make one atomic change without altering public contracts unless authorized. Run the same tests, type and lint checks, and affected-consumer checks, keeping only regression-free improvements. Repeat for at most five rounds. Stop on success, blocked architecture, approval required, exhaustion, or no progress. Preserve unrelated work and finish with the diff, impact map, evidence, rejected attempts, and remaining debt.

## Steps
1. Define the target, measurable goal, current behavior, public contracts, and applicable baseline checks.
2. Map internal call sites, upstream dependencies, and downstream consumers using the repository evidence available.
3. Select or add representative tests for boundaries, type constraints, and failure modes without forcing arbitrary coverage work.
4. Apply one atomic refactor and rerun the baseline, static checks, and affected-consumer checks.
5. Keep only verified improvements and repeat for no more than five rounds before entering a terminal state.

## Verification
**The target improves without changing contracts or downstream behavior.**
The stated measurable goal is met, baseline behavior and public interfaces remain intact, and the relevant tests, type checks, lint checks, and affected-consumer checks pass under recorded conditions.

## Why
A blast-radius map prevents a locally attractive change from breaking consumers elsewhere. Atomic iterations and fixed checks make it possible to reject a failed attempt without compounding uncertainty across later changes.

## Implementation note
Do not discard unrelated work, modify public signatures or contracts without authorization, or manufacture a clean result by weakening tests or checks. An AST or generated dependency graph is optional when direct repository evidence provides a clearer impact map.

## Keywords
`architecture-preserving refactor`, `blast radius analysis`, `atomic refactoring`, `regression testing`, `AI coding agent`

## Related loops
- [The architecture satisfaction loop](architecture-satisfaction-loop.md)
- [The ticket-to-PR-ready loop](ticket-to-pr-ready-loop.md)
- [The Groundtruth loop](groundtruth-audit-loop.md)
