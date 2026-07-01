# The logging coverage loop

- **Slug:** `exhaustive-logging-coverage-loop`
- **Number:** 007
- **Category:** Engineering
- **Author:** Matthew Berman
- **Published:** 2026-06-16
- **Modified:** 2026-06-17
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/exhaustive-logging-coverage-loop/

## Description
A goal-based observability workflow that audits important paths, adds useful structured logs, and verifies success and failure events with tests.

## Use when
Use this when important user flows, service boundaries, background jobs, or failure paths are difficult to trace because the system's logging is incomplete or inconsistent.

## Prompt
> Review the system's logging and add missing coverage until every important path produces useful, tested logs.

## Steps
1. Inventory the important paths and define the event, outcome, severity, correlation context, and fields each one should emit.
2. Add structured logs to uncovered paths without duplicating events or adding low-value noise.
3. Add tests for successful and failed outcomes, then inspect representative emitted logs for useful context.
4. Verify redaction and repeat until every important path has tested coverage or a documented reason not to log.

## Verification
**Every important path emits useful, tested logs.**
Representative success and failure tests prove coverage without exposing sensitive data.

## Why
Treating logging as testable coverage turns observability from scattered statements into a reviewable system requirement. Inspecting emitted events catches gaps that source review alone misses.

## Implementation note
Never log credentials, tokens, secrets, or sensitive personal data. Prefer stable event names and structured fields over interpolated prose.

## Keywords
`AI coding agent`, `structured logging`, `observability coverage`, `logging tests`, `production diagnostics`

## Related loops
- [The production error sweep](production-error-sweep.md)
- [The 100% test coverage loop](100-percent-test-coverage-loop.md)
