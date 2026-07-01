# The prepare-a-new-project loop

- **Slug:** `prepare-new-project-loop`
- **Number:** 043
- **Category:** Engineering
- **Author:** Brad Shannon (@bradshannon)
- **Published:** 2026-06-20
- **Modified:** 2026-06-20
- **Upstream source:** https://signals.forwardfuture.com/loop-library/loops/prepare-new-project-loop/

## Description
A planning workflow that closes documentation gaps until requirements, technical design, acceptance criteria, and test strategy describe one buildable system.

## Use when
Use this before building a new software project when its idea or early documents still leave important implementation decisions open to interpretation.

## Prompt
> Prepare [project] for implementation. Ensure its documents cover requirements, technical design, tasks with acceptance criteria, and test strategy. Each round, fix the largest gap or contradiction that could make two competent engineers build different systems. Keep details traceable, record assumptions, and ask before product forks. Recheck consistency, then have two independent reviewers describe the components, data model, dependencies, and definition of done. Stop when they materially agree and every artifact is testable, or a decision needs the user.

## Steps
1. Inventory the current project documents and identify the missing requirements, technical design, task breakdown, acceptance criteria, or test strategy needed before implementation.
2. Find the single largest gap, contradiction, or vague requirement that could make competent engineers build different systems, then close it with concrete detail traceable to a stated requirement.
3. Record assumptions that can be made safely, ask the user about genuine product forks, and recheck every edited document against the others for consistency.
4. Have two independent reviewers describe the intended components, data model, dependencies, and definition of done; repeat until their descriptions materially agree or a required decision blocks progress.

## Verification
**Two independent reviewers derive substantially the same build from the project documents.**
Their descriptions agree on the components, data model, dependencies, and definition of done, and every required artifact is specific, consistent, traceable, and testable.

## Why
A concrete convergence test exposes ambiguity that a single author may read past. Fixing one divergence at a time keeps the documents coherent and turns project preparation into evidence that another engineer can follow rather than a pile of planning text.

## Implementation note
Do not add detail merely to make the documents longer or invent product requirements to force agreement. Keep every claim tied to a stated requirement, record assumptions, and return unresolved product choices to the user.

## Keywords
`project planning loop`, `build ready documentation`, `technical design review`, `requirements convergence`, `software project preparation`

## Related loops
- [The Goal Forge loop](goal-forge-loop.md)
- [The multi-LLM convergence loop](multi-llm-convergence-loop.md)
- [The Codex completion-contract loop](codex-completion-contract-loop.md)
