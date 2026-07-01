# The production data cleanup loop

- **Slug:** `production-data-cleanup-loop`
- **Number:** 014
- **Category:** Operations
- **Author:** Matthew Berman
- **Published:** 2026-06-16
- **Modified:** 2026-06-17
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/production-data-cleanup-loop/

## Description
A production-data quality workflow that removes disallowed records, improves classification logic, and verifies the remaining dataset against an explicit definition.

## Use when
Use this when a production dataset contains records that no longer match a product, policy, taxonomy, or quality definition and the classifier allowed them through.

## Prompt
> Review production records, remove anything that does not meet the allowed definition, improve the classification logic, and verify the remaining data.

## Steps
1. Write the allowed definition as explicit inclusion, exclusion, and edge-case rules before changing data.
2. Audit production records, preserve a recoverable record of proposed removals, and separate clear violations from uncertain cases.
3. Remove confirmed invalid records through the approved production path and improve the classifier with regression examples.
4. Rerun classification tests and audit the remaining production data until every sampled and queried record meets the definition.

## Verification
**Every remaining record meets the allowed definition.**
Representative classification tests and a post-cleanup audit prove the retained data is valid.

## Why
Fixing both the existing records and the classifier closes the immediate data problem and reduces recurrence. Explicit rules and regression examples make future cleanup decisions reviewable.

## Implementation note
Follow access, retention, privacy, and audit requirements. Use backups or reversible operations where appropriate, and do not delete uncertain records without review.

## Keywords
`AI data operations`, `production data cleanup`, `classification logic`, `data quality audit`, `regression examples`

## Related loops
- [The full product evaluation loop](full-product-evaluation-loop.md)
- [The logging coverage loop](exhaustive-logging-coverage-loop.md)
