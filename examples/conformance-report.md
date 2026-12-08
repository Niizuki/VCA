# Example conformance report (execution assessment)

Non-normative illustration of a [CON-EXE-1](../specification/conformance.md#execution-assessment) assessment for the task in the [worked walkthrough](worked-walkthrough.md). It shows how requirement identifiers turn a narrative report into a reviewable record. Field names and layout are suggestions, not a required format.

To show how a gap is recorded, this assessment assumes one addition to the walkthrough: **after** both challenges, the agent extracted the expiry comparison into a private `IsExpired(expiresAtUtc, utcNow)` helper and reran the suite (24/24), but did not re-run the expiry mutant against the refactored code.

## Header

- **Task:** Add `PromoCodeValidator.Validate` (subtotal minimum, UTC expiry, typed failure reasons).
- **Specification:** VCA `0.1.1-draft`, core + `software-engineering` profile. [CON-VER-1]
- **Assessed artifact:** working tree at commit `<sha>` plus the uncommitted diff reviewed in the completion report.
- **Assessor:** independent reviewer reading the transcript, command output and diff; the agent's own report was treated as a claim, not as evidence.

## Requirement classification

Statuses: **met**, **justified exception**, **not applicable**, **unmet**, **unknown**.

| Requirement | Status | Evidence or reason |
|---|---|---|
| P1, EXE-STG-1 | met | One increment with explicit acceptance criteria (two predicates, two failure reasons). |
| EXE-STG-2, SE-INT-1 (baseline) | met | Baseline `dotnet test`: 18 passed, 0 failed; no pre-existing failures to track. |
| P2, EXE-STG-3, SE-TDD-1 | met | Boundary cases written before implementation; expectations derived from the requirement, not the code. |
| SE-TDD-2, SE-TDD-3 | met | RED observed against a `NotImplementedException` stub and correctly labeled as absence/stub RED, not as sensitivity evidence. |
| P3, EXE-STG-4, SE-EFF-1, VER-NEG-1 | met | Subtotal mutant (`>=` → `>`) detected by `Validate_EnforcesMinimumSubtotal(100.00)`, for the intended reason (`BelowMinimumSubtotal` instead of valid). |
| VER-NEG-2 | met | Expiry-guard mutant initially survived; reported as a coverage gap, two boundary cases added, mutant then detected (`Expired`). |
| **EXE-STG-7, SE-EFF-5 (re-challenge)** | **unknown** | The `IsExpired` extraction changed control flow after the expiry challenge. The suite still passes, but the challenge was not re-run against the refactored code, so whether the boundary tests remain sensitive is not established. **Remediation:** re-run the expiry mutant against `IsExpired` in a disposable worktree. |
| P5, VER-ISO-1, SE-EFF-4 | met | Mutants applied only in a fail-closed temporary `git worktree` carrying the uncommitted diff and untracked files; active tree never modified. |
| VER-ISO-2, EXE-STG-8 | met | Worktree and patch removed in `finally`; `git status` matched the pre-challenge state; final `dotnet test`: 24 passed. |
| P4, VER-EVD-1, VER-RPT-1, EXE-GEN-1 | met | Report cites exact commands, counts and test identifiers; distinguishes detected, surviving and unrun checks. |
| P7, EXC-PRO-1, EXC-SEL-1 to EXC-SEL-6 | met | Six focused cases and two mutants for two predicates; no ritual tests of private helpers. |
| SE-INT-1 (static analysis) | justified exception | `dotnet format --verify-no-changes` not run: no formatter configuration exists in the project. Disclosed in the report. [EXC-JUS-1] |
| SE-INT-2, P6 | met | Report states tests ran on one Linux host only. |
| P8, EXE-GEN-4, EXC-OPT-1 | met | Construction task explicitly requested; no opt-outs given; no external or destructive verification used. |
| SE-TDD-4, SE-EFF-3, SE-SEL-2, SE-LIF-1 to SE-LIF-6, SE-RET-1 to SE-RET-3 | not applicable | No new type-level invariant, no data-driven fixture under test, no UI, no requirement change, no audit. |
| SE-TDD-5, SE-SEL-1, SE-SEL-3, SE-ADP-1, EXE-STG-5, EXE-STG-6, EXE-STG-9, EXE-GEN-2, EXE-GEN-3 | met | Minimal implementation; project commands from `AGENTS.md`; checks scaled to one increment. |

## Conclusion

- **Unqualified conformance claim:** **no** — one mandatory requirement (EXE-STG-7 / SE-EFF-5) is unknown, and unknown requirements must not be described as met. [CON-EXE-1]
- **Residual risk:** an expiry-boundary regression introduced by the refactor could pass the current suite undetected.
- **Path to conformance:** re-run the expiry mutant against `IsExpired`; if it is detected, reclassify as met. If it survives, the status becomes **unmet** until the tests are strengthened.

An **unmet** row would appear, for example, if a mutant had been applied to the active working tree, or if the report had claimed a full-suite pass from a filtered run.
