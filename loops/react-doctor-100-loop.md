# The React Doctor 100/100 loop

- **Slug:** `react-doctor-100-loop`
- **Number:** 067
- **Category:** Engineering
- **Author:** leviathofnoesia (@leviath666)
- **Published:** 2026-06-24
- **Modified:** 2026-06-24
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/react-doctor-100-loop/

## Description
An AI coding-agent workflow for inventorying every production React app, fixing React Doctor findings without suppression, and proving a genuine 100/100 result with full project checks.

## Use when
Use this for an authorized repository-wide React health pass when every production React app can be identified and a complete scan plus project checks can run locally.

## Prompt
> Bring every production React app in [repository] to a freshly verified React Doctor score of 100/100. Inventory app roots, record a full `npx react-doctor@latest --verbose` baseline, fix one root cause at a time, and rerun the full scan plus relevant typecheck, lint, tests, and builds. Never hide findings with exclusions, ignores, suppressions, deleted behavior, or relaxed rules. Stop at 100/100 for every app, blocked, approval-required, or no measurable progress; preserve unrelated work and report exact proof.

## Steps
1. Inventory the repository, production React app roots, current worktree state, and available validation commands.
2. Run and record a full React Doctor baseline for every production app.
3. Group findings by root cause and repair one coherent cause without weakening rules or changing unrelated behavior.
4. Rerun the full scan and relevant typecheck, lint, tests, and builds, keeping only verified improvements.
5. Escalate from symptom patches to ownership or data-flow analysis when a finding survives repeated repairs.
6. Stop only at the success, blocked, approval-required, or no-progress state and return exact evidence.

## Verification
**Every production React app has a genuine fresh 100/100 result.**
Record the React Doctor version, app roots, full final scan, and repository validation results; distinguish pre-existing failures and blockers from regressions caused by the repair work.

## Why
A complete app inventory and fresh full scans prevent local or diff-only checks from masquerading as repository-wide health. Root-cause repair and anti-suppression rules make the final score evidence of better code rather than a configured-away problem.

## Implementation note
Do not reset or overwrite unrelated work, disable findings, exclude files, relax severity, add unsafe casts or ignore directives, or delete meaningful behavior. Ask before breaking dependency upgrades or architectural changes outside the stated scope.

## Keywords
`React Doctor 100`, `React code health`, `repository audit`, `coding agent`, `React verification`

## Related loops
- [The Groundtruth loop](groundtruth-audit-loop.md)
- [The full product evaluation loop](full-product-evaluation-loop.md)
- [The ticket-to-PR-ready loop](ticket-to-pr-ready-loop.md)
