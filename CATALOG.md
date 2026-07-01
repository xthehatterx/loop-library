# Loop Library catalog

Snapshot of 70 loops from [Forward-Future/loopy](https://github.com/Forward-Future/loopy), upstream `updated: 2026-06-26`, mirrored locally on 2026-07-01.

## Content

- [The SEO/GEO visibility loop](loops/seo-geo-visibility-loop.md) — A repeatable search visibility workflow that fixes the highest-impact crawl, indexation, page-intent, citation, and answer-readiness gaps first.
- [The product update podcast loop](loops/product-update-podcast-loop.md) — A scheduled editorial workflow that turns meaningful public product changes into a short, source-grounded podcast episode.
- [The research-to-artifact loop](loops/research-to-artifact-loop.md) — A bounded research workflow that follows the most important evidence gaps until a memo, brief, specification, recommendation, or page is ready to use.
- [The talk-to-five-buyers loop](loops/talk-to-five-buyers-loop.md) — A bounded customer-research workflow that interviews recent buyers in batches, tracks recurring objections, and proposes evidence-backed landing-page copy.
- [The one-post-a-week loop](loops/one-post-a-week-loop.md) — A six-week content experiment that changes one element per post, measures replies, saves, and questions, and stops with a winner or an honest no-winner result.
- [The LaTeX document creation loop](loops/latex-document-creation-loop.md) — A strict AI document workflow for creating a seven-section LaTeX preprint with native figures, traceable claims, repeated compilation, and explicit weaknesses.
- [The pre-publish source-check loop](loops/pre-publish-source-check-loop.md) — A bounded editorial verification loop that inventories checkable claims, checks primary sources, repairs high-risk mismatches, and records unresolved decisions.

## Design

- [The Boeing 747 benchmark](loops/boeing-747-benchmark.md) — A vision benchmark in which an agent builds a Boeing 747 from Three.js primitives, renders nine repeatable angles, and fixes what each view reveals.
- [War Loops: frontend reconstruction](loops/war-loops-frontend-designer.md) — A War Loops workflow that captures a real page, builds a static Pencil mirror and moving Forge version, then repairs the weakest fidelity signals.
- [The Infinite Clickbait thumbnail loop](loops/infinite-clickbait-loop.md) — A thumbnail workflow that creates ten concepts, scores the top three against a relevant YouTube channel, and improves the winner without misleading viewers.
- [The UI/UX Score Loop](loops/ui-ux-score-loop.md) — A browser-based review that completes a real user task, scores each meaningful screen with the same checklist, improves weak spots, and retests the whole task.
- [The pixel-safe CSS trim loop](loops/pixel-safe-css-trim-loop.md) — A stylesheet cleanup workflow that removes one piece of unused or redundant CSS at a time and keeps it removed only when every tested screen looks identical.
- [The accessibility repair loop](loops/accessibility-repair-loop.md) — An accessibility review that confirms barriers against an agreed standard, fixes the issue with the greatest user impact, and repeats the same checks.

## Engineering

- [The docs sweep](loops/overnight-docs-sweep.md) — A reusable AI coding-agent workflow for comparing documentation with the current codebase, fixing drift, and opening a reviewable pull request.
- [The architecture satisfaction loop](loops/architecture-satisfaction-loop.md) — A bounded refactoring workflow that live-tests the system, runs an independent review, commits checkpoints, and records progress.
- [The sub-50 ms page-load loop](loops/sub-50ms-page-load-loop.md) — A performance optimization workflow for coding agents that uses one repeatable benchmark and stops only when every target page meets the threshold.
- [The production error sweep](loops/production-error-sweep.md) — A scheduled production-log workflow that traces actionable errors to root causes, verifies fixes, opens a pull request, and stops cleanly when no action is needed.
- [The 100% test coverage loop](loops/100-percent-test-coverage-loop.md) — A goal-based coding-agent workflow that identifies uncovered behavior, adds meaningful tests, and stops when the full suite passes at 100% coverage.
- [The logging coverage loop](loops/exhaustive-logging-coverage-loop.md) — A goal-based observability workflow that audits important paths, adds useful structured logs, and verifies success and failure events with tests.
- [The nightly changelog loop](loops/nightly-changelog-sweep.md) — A scheduled coding-agent workflow that reviews the previous day's changes and keeps user-facing release history complete and current.
- [The test-suite speed loop](loops/test-suite-speed-loop.md) — A performance workflow for reducing test runtime under repeatable conditions without weakening coverage, assertions, isolation, or behavior.
- [The repository cleanup loop](loops/repository-cleanup-loop.md) — A repository-hygiene workflow that audits branches, pull requests, commits, and worktrees, recovers valuable changes, and removes proven stale state.
- [The ticket-to-PR-ready loop](loops/ticket-to-pr-ready-loop.md) — A bounded engineering workflow that turns a ticket, failing behavior, or customer complaint into a proven root cause, minimal patch, and reviewer-ready handoff.
- [The Clodex adversarial-review loop](loops/clodex-adversarial-review-loop.md) — A Claude-and-Codex workflow that opens a pull request, runs an independent Codex review, fixes blocking findings, and repeats.
- [The Loop Harness verification loop](loops/loop-harness-verification-loop.md) — A scheduled Loop Harness workflow that runs Claude in an isolated worktree and ships staged output only after a second Claude session verifies it.
- [The fresh-clone loop](loops/fresh-clone-loop.md) — A disposable-environment workflow that follows the README from scratch, fixes every hidden setup assumption, and restarts until onboarding works cleanly.
- [The autonomy-loop builder-reviewer loop](loops/autonomy-loop.md) — An autonomy-loop workflow in which a builder and adversarial reviewer pass a git baton between worktrees and prove each new test can catch its fix.
- [The Codex completion-contract loop](loops/codex-completion-contract-loop.md) — A goal-planner-codex workflow that defines completion up front, tracks proof for every requirement, and prevents partial Codex work from being reported as done.
- [The five-minute repository maintainer loop](loops/five-minute-repository-maintainer-loop.md) — A five-minute Codex workflow that triages repositories, directs bounded maintenance to dedicated threads, and requires proof and permission before work lands.
- [The recent-feedback sweep](loops/recent-feedback-sweep.md) — A project audit that turns recent user-reported problems into reusable failure patterns, fixes every confirmed match, and verifies a clean final sweep.
- [The propagation compliance loop](loops/propagation-compliance-loop.md) — A consistency check for values copied across a code project: update every affected copy, find leftovers, and prove that only intentional old references remain.
- [The Goal Forge loop](loops/goal-forge-loop.md) — A planning workflow that interviews the user, writes what should be built in SPEC.md, and writes how Codex should execute and verify it in GOAL.md.
- [The cold-load trimmer loop](loops/cold-load-trimmer-loop.md) — A web performance workflow that reduces the data downloaded before the first screen appears, while tests and screenshots protect behavior and appearance.
- [The housekeeper loop](loops/housekeeper-loop.md) — A conservative code-project cleanup that proves one small opportunity is safe, makes the smallest useful change, and keeps it only after existing checks pass.
- [The prepare-a-new-project loop](loops/prepare-new-project-loop.md) — A planning workflow that closes documentation gaps until requirements, technical design, acceptance criteria, and test strategy describe one buildable system.
- [The test stabilizer loop](loops/test-stabilizer-loop.md) — A flaky-test repair workflow that measures inconsistent results, fixes one root cause at a time, and stops after a defined streak of stable full-suite runs.
- [The Groundtruth loop](loops/groundtruth-audit-loop.md) — A read-only project-audit workflow that verifies architecture, security, platform behavior, operations, and business logic from current evidence rather than assumptions.
- [The error-message rewrite loop](loops/error-message-rewrite-loop.md) — An AI coding-agent workflow for inventorying user-visible errors, replacing internal or confusing text, and proving each reachable error state communicates clearly.
- [The stable-frame-rate loop](loops/stable-frame-rate-loop.md) — A repeatable game-performance workflow that measures frame time, CPU, GPU, and memory under fixed conditions and keeps only regression-free optimizations.
- [The dependency-CVE burndown loop](loops/dependency-cve-burndown-loop.md) — A software-security workflow that ranks dependency CVEs by reachability and exposure, applies one bounded fix, and verifies the complete project before continuing.
- [The dependency triage loop](loops/dependency-triage-loop.md) — A safe Dependabot review loop that checks current diffs, release information, exact-head CI, and repository tests before repairing, merging, or escalating updates.
- [The React Doctor repair loop](loops/react-doctor-repair-loop.md) — An AI coding-agent workflow for baselining React Doctor, repairing a small batch of real errors or warnings, and verifying that each retained change improves the scan without regressions.
- [The React Doctor 100/100 loop](loops/react-doctor-100-loop.md) — An AI coding-agent workflow for inventorying every production React app, fixing React Doctor findings without suppression, and proving a genuine 100/100 result with full project checks.
- [The evidence-first feature loop](loops/evidence-first-feature-loop.md) — An AI coding-agent workflow for grounding one small feature change in current code, APIs, data contracts, and tests before implementation and user-path verification.
- [The architecture-preserving code refactor loop](loops/architecture-preserving-code-refactor-loop.md) — An AI coding-agent workflow for improving a targeted code area through dependency mapping, atomic refactors, baseline tests, and downstream regression checks without changing architecture or public contracts.

## Evaluation

- [The quality streak loop](loops/quality-streak-loop.md) — A realistic product-testing workflow that turns every failure into documented regression coverage and restarts the success streak after each fix.
- [The full product evaluation loop](loops/full-product-evaluation-loop.md) — A comprehensive product-quality workflow that evaluates realistic scenarios across every major capability, fixes weak outcomes, and reruns them to the defined bar.
- [The self-improving champion loop](loops/self-improving-champion-loop.md) — A prompt-optimization workflow that tests challengers on a working set, promotes only fresh holdout wins, and keeps the current champion on uncertainty.
- [The devil's-advocate loop](loops/devils-advocate-design-loop.md) — A critic-and-builder workflow that attacks a design, tracks every objection, and requires evidence before an objection can be closed.
- [The Revolve versioned-experiment loop](loops/revolve-self-improvement-loop.md) — A Revolve workflow that improves prompts, code, or configurations through checkpointed experiments whose scores remain comparable across sessions.
- [The promise-to-proof loop](loops/promise-to-proof-loop.md) — A product review that compares claims in marketing, documentation, demos, and AI answers with current evidence, then fixes or narrows unsupported promises.
- [The multi-LLM convergence loop](loops/multi-llm-convergence-loop.md) — Alternates two AI systems from different providers to review a plan, document, or code change until both approve the exact same version.
- [The easy onboarding loop](loops/easy-onboarding-loop.md) — A first-time-user test that starts with no saved account or browser state, fixes one confirmed onboarding obstacle, and retries the entire experience.
- [The Axelrod subagent arena loop](loops/axelrod-subagent-arena-loop.md) — A controlled tournament where two reasoning AI agents repeatedly choose to cooperate or defect, then are compared with players that always make one choice.
- [The artifact-to-skill loop](loops/artifact-to-skill-loop.md) — A reusable workflow for turning one proven artifact into a transferable skill, playbook, or procedure and validating it on a second case.
- [The Strip Miner loop](loops/strip-miner-loop.md) — An evidence-driven workflow-mining loop that finds repeated successes in authorized coding-agent history, rejects contradicted candidates, and validates extracted loops with fresh replay.
- [The next-action confidence check](loops/next-action-confidence-check.md) — A bounded AI-agent exit gate that verifies the current task, evaluates the next action, and returns control to the user before more work begins.
- [The cross-run playbook loop](loops/cross-run-playbook-loop.md) — A versioned AI-agent learning workflow that tests one recorded lesson at a time, keeps evidence across runs, and removes guidance that stops helping.
- [The loop-auditor loop](loops/loop-auditor-loop.md) — A read-only portfolio audit that recomputes measured-loop performance, evaluates operational loops on their own terms, and recommends what should continue.
- [The epistemic frontier loop](loops/epistemic-frontier-loop.md) — A bounded reasoning loop that separates facts from assumptions, tests falsifiable hypotheses, updates confidence, and selects the next highest-information experiment.
- [The literature-search verification loop](loops/literature-search-verification-loop.md) — A bounded literature-search workflow that deduplicates papers across live sources, verifies DOI metadata, measures topical relevance, and stops honestly when evidence is insufficient.

## Operations

- [The stale-safe batch release loop](loops/stale-safe-batch-release-loop.md) — A release-coordination workflow that excludes stale or unfinished work, combines valid changes, and ships complete artifacts from the latest integrated main.
- [The production data cleanup loop](loops/production-data-cleanup-loop.md) — A production-data quality workflow that removes disallowed records, improves classification logic, and verifies the remaining dataset against an explicit definition.
- [The post-release baseline loop](loops/post-release-baseline-loop.md) — A triggered release workflow that runs standard benchmarks against the completed release and records a reproducible baseline for future comparisons.
- [The customer AI deployment loop](loops/customer-ai-deployment-loop.md) — A supervised delivery workflow that advances one customer priority into a validated, gradually released AI system with monitoring, approvals, and outcome evidence.
- [The Living Story loop](loops/living-story-loop.md) — A recurring context-maintenance workflow that turns repository activity, goals, and prior open threads into a verified daily story for future agents.
- [The Recovery Proof loop](loops/recovery-proof-loop.md) — A disaster-recovery validation workflow that restores randomly selected real recovery points, verifies integrity and RPO/RTO, and preserves failures as regression drills.
- [The refund follow-up loop](loops/refund-follow-up-loop.md) — A persistent follow-up workflow that starts a refund claim, watches replies and deadlines, and keeps the case moving until the money arrives.
- [The Loop Hiring Manager](loops/loop-hiring-manager.md) — A portfolio review that finds unowned recurring outcomes, reuses published loops when possible, and recommends one bounded manual trial before adoption.
- [The restartable handoff loop](loops/restartable-handoff-loop.md) — A bounded AI-agent handoff workflow that records current state, evidence, risks, untouched scope, and exactly one safe next action before the session ends.
