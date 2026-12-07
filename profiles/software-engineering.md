# Software engineering profile

Status: normative when adopted with the VCA core.

This profile applies to software construction and behavior-changing maintenance. It combines incremental TDD and selective mutation testing with integrity safeguards. It does not mandate a language, framework, test tool or coverage percentage.

## Incremental TDD

For each meaningful new or changed behavior, agents MUST identify acceptance criteria and write or update focused tests before or alongside implementation, rather than defer all testing until after the feature is built. Prefer test-first where feasible. Confirm an appropriate RED state before implementing the behavior, then implement and confirm GREEN. Refactor while preserving verified behavior.

RED MUST establish a relevant missing or incorrect behavior. A build or compilation failure alone does not demonstrate behavioral test sensitivity. Where a new API requires scaffolding before tests can execute, add the minimum scaffold and obtain a meaningful behavioral failure where practical.

For existing passing tests, use an appropriate negative control where necessary. For bug fixes, a regression test SHOULD reproduce the defect before the fix. For refactors, preserve behavior with existing or added characterization tests. Do not weaken assertions, delete meaningful coverage or alter requirements merely to make tests pass.

## Test effectiveness

For material newly introduced or changed checks, agents MUST evaluate whether the check detects a plausible relevant fault, subject to the core proportionality and isolation requirements. Select focused behavioral mutants (e.g. omitted validation, wrong comparison, incorrect authorization decision, wrong mapping). Prefer one or a small number of high-value challenges over exhaustive mutation campaigns. A previously observed meaningful RED MAY suffice if it establishes the relevant sensitivity; it does not automatically prove sensitivity to other plausible defects.

Run the challenge in a disposable worktree, temporary copy, sandboxed fixture or equivalent isolated environment that includes the intended uncommitted changes as needed without modifying the user's active worktree. Ensure no production credentials, deployment, external writes or shared persistent state are exposed. A fixture-local negative input that leaves executable code untouched may establish equivalent evidence when appropriate.

Confirm the intended assertion fails for the intended reason; discard the challenge; verify final code integrity and rerun the relevant tests on the intended state. A surviving mutant requires investigation or explicit disclosure, not a fabricated success. If isolation is unavailable, do not mutate the active working tree as a fallback.

## Efficient test selection

Use existing meaningful coverage before adding tests. Add or change tests for distinct behavior, regression risks or missing evidence, not merely because code was touched. Prefer focused tests during each coherent increment, parameterized cases where useful, and broader suites at integration boundaries. A documentation-only edit ordinarily needs relevant document checks, not a full application test suite, unless it affects executable examples, build inputs or other behavior.

Do not create a test for every private helper or mutate every line as a ritual. Choose plausible faults for material behavior; a meaningful RED or existing negative control may satisfy the same sensitivity requirement if its evidence remains valid. Do not reuse stale results after relevant changes, omit important integration checks, or skip required post-challenge checks. Follow the [core proportionality requirements](../specification/exceptions.md).

## Final integration

Run suitable impacted tests and broader regression checks according to risk. Build, static analysis, formatting and integration checks SHOULD be used when applicable. Distinguish pre-existing failures from introduced failures where evidence permits. Report actual commands/results, relevant mutations and their outcomes, skipped checks and reasons. Do not claim a green suite from a partial run.

## Project adaptation

Project instructions SHOULD identify build/test commands, relevant test suites, fixture conventions, isolation options, protected paths, and prohibited side effects. If these cannot be determined, state the gap rather than inventing commands. The agent MUST preserve unrelated user changes and respect project permissions.
