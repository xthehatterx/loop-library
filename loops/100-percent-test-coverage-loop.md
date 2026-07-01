# The 100% test coverage loop

- **Slug:** `100-percent-test-coverage-loop`
- **Number:** 005
- **Category:** Engineering
- **Author:** Matthew Berman
- **Published:** 2026-06-13
- **Modified:** 2026-06-17
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/100-percent-test-coverage-loop/

## Description
A goal-based coding-agent workflow that identifies uncovered behavior, adds meaningful tests, and stops when the full suite passes at 100% coverage.

## Use when
Use this when 100% coverage is an explicit project requirement and the repository has a trustworthy coverage command, clear exclusions, and a test suite that can be run repeatedly.

## Prompt
> Add tests until we have 100% test coverage.

## Steps
1. Run the complete test suite with coverage and save the baseline report.
2. Prioritize uncovered branches and behavior by risk instead of file order.
3. Add tests that assert meaningful outcomes, failure paths, and boundary conditions.
4. Repeat until the full suite passes and the configured coverage report reaches 100%.

## Verification
**The full test suite passes at 100% coverage.**
Use the project's coverage report as the source of truth.

## Why
A concrete coverage target gives the agent a measurable stopping condition and makes skipped code visible. Risk-first ordering keeps the work focused on behavior that matters.

## Implementation note
Coverage measures which code ran, not whether the assertions are good. Review test quality, avoid tests that only execute lines, and keep justified generated-code or platform exclusions explicit.

## Keywords
`AI coding agent`, `100 percent test coverage`, `test coverage workflow`, `automated testing`, `coding agent prompt`

## Related loops
- [The architecture satisfaction loop](architecture-satisfaction-loop.md)
- [The production error sweep](production-error-sweep.md)
