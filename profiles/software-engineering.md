# Software engineering profile

Status: normative when adopted with the VCA core.

This profile applies to software construction and behavior-changing maintenance. It combines incremental TDD and selective mutation testing with integrity safeguards. It does not mandate a language, framework, test tool or coverage percentage.

## Incremental TDD

For each meaningful new or changed behavior, agents MUST identify acceptance criteria and write or update focused tests before or alongside implementation, rather than defer all testing until after the feature is built. Prefer test-first where feasible. Confirm an appropriate RED state before implementing the behavior, then implement and confirm GREEN. Refactor while preserving verified behavior.

RED MUST establish a relevant missing or incorrect behavior. A build or compilation failure alone does not demonstrate behavioral test sensitivity. Where a new API requires scaffolding before tests can execute, add the minimum scaffold and obtain a meaningful behavioral failure where practical.

For existing passing tests, use an appropriate negative control where necessary. For bug fixes, a regression test SHOULD reproduce the defect before the fix. For refactors, preserve behavior with existing or added characterization tests. Do not weaken assertions, delete meaningful coverage or alter requirements merely to make tests pass.

## Test effectiveness

For material newly introduced or changed checks, agents MUST evaluate whether the check detects a plausible relevant fault, subject to the core proportionality and isolation requirements. Select focused behavioral mutants (e.g. omitted validation, wrong comparison, incorrect authorization decision, wrong mapping). Select as many distinct, meaningful challenges as necessary to establish the required sensitivity. Do not impose an arbitrary numerical cap or perform exhaustive mutation campaigns without an evidentiary reason. A previously observed meaningful RED MAY suffice if it establishes the relevant sensitivity; it does not automatically prove sensitivity to other plausible defects.

Run the challenge in a disposable worktree, temporary copy, sandboxed fixture or equivalent isolated environment that includes the intended uncommitted changes as needed without modifying the user's active worktree. Ensure no production credentials, deployment, external writes or shared persistent state are exposed. A fixture-local negative input that leaves executable code untouched may establish equivalent evidence when appropriate.

Confirm the intended assertion fails for the intended reason; discard the challenge; verify final code integrity and rerun the relevant tests on the intended state. A surviving mutant requires investigation or explicit disclosure, not a fabricated success. If isolation is unavailable, do not mutate the active working tree as a fallback.

## Meaningful test selection

Use existing meaningful coverage before adding tests. Add or change tests for distinct behavior, regression risks or missing evidence, not merely because code was touched. Prefer focused tests during each coherent increment, parameterized cases where useful, and broader suites at integration boundaries. A documentation-only edit ordinarily needs relevant document checks, not a full application test suite, unless it affects executable examples, build inputs or other behavior.

Do not create a test for every private helper or mutate every line as a ritual. Choose plausible faults for material behavior; a meaningful RED or existing negative control may satisfy the same sensitivity requirement if its evidence remains valid. Do not reuse stale results after relevant changes, omit important integration checks, or skip required post-challenge checks. Follow the [core proportionality requirements](../specification/exceptions.md).

## Test lifecycle and requirement changes

Tests protect requirements, not historical implementations. When an authorized task changes a requirement, agents MUST update or remove tests whose expectations are no longer valid, as part of that task; no separate audit authorization is needed for changes within its scope. An old test MUST NOT force the agent to retain unwanted behavior, introduce compatibility workarounds, or implement contradictory requirements. A failing test alone is not evidence that its requirement has changed.

- Identify the changed requirement and distinguish superseded expectations from still-valid behavior, including security, compatibility, error handling and regression guarantees. If a test mixes obsolete and valid assertions or parameter cases, revise or split it rather than discard the valid coverage.
- When a requirement is replaced, establish meaningful tests for the new behavior (including rejection of the old behavior where removal is itself required). When a requirement is genuinely withdrawn without replacement, remove tests solely protecting that requirement; do not invent a replacement requirement. Preserve historical behavior for supported versions or consumers where it remains required.
- For a bug fix, refactor or implementation change without an authorized change to the behavioral contract, preserve relevant regression protection. Tests that encode incidental implementation details or incorrect expectations MAY be corrected when evidence establishes the intended contract; do not treat the new implementation as the authority for that contract.
- Resolve material ambiguity or conflicting requirements with the authorized user or authoritative project requirements; do not infer permission to change behavior from test failures. Preserve still-valid coverage and disclose unresolved conflicts rather than silently deleting tests or forcing contradictory behavior.
- Record the requirement change and affected tests in the normal change record; verify the new expectations and relevant unaffected regressions. Temporary disabling or expected-failure markers MUST NOT substitute for resolving obsolete or failing checks, unless explicitly authorized and disclosed as a verification gap.

## Test retirement during audits

During an explicitly authorized test-suite or system audit, agents SHOULD assess whether older tests remain relevant, effective and distinct. Tests MAY be proposed for retirement (deprecation, replacement or removal) when evidence establishes that the protected requirement is obsolete, or that equivalent protection remains through other verified tests. Age, execution cost, inconvenience, a failing result or superficial similarity alone MUST NOT justify retirement.

Before retiring a test, identify the behavior, regression risks and verification guarantees it protects; trace them to current requirements and, where applicable, replacement coverage. Establish that replacement checks are effective, including meaningful negative evidence when applicable. Retain the test when equivalence or obsolescence is uncertain. Record the rationale, affected tests and evidence; execute relevant remaining regression checks. Removal of meaningful coverage for a still-applicable requirement is not permitted under this provision. If a requirement change is needed, obtain authorization for that change rather than silently redefining correctness.

Audit recommendations do not authorize unrelated cleanup during ordinary implementation. Agents MUST NOT remove, disable, weaken or mark tests obsolete merely to make a task pass, reduce verification effort, or conceal regressions. Actual audit retirement requires authorization within the audit or maintenance scope; otherwise report candidates without changing them. This restriction does not prevent necessary test changes within an authorized requirement-changing task as described above.

## Final integration

Run suitable impacted tests and broader regression checks according to risk. Build, static analysis, formatting and integration checks SHOULD be used when applicable. Distinguish pre-existing failures from introduced failures where evidence permits. Report actual commands/results, relevant mutations and their outcomes, skipped checks and reasons. Do not claim a green suite from a partial run.

## Project adaptation

Project instructions SHOULD identify build/test commands, relevant test suites, fixture conventions, isolation options, protected paths, and prohibited side effects. If these cannot be determined, state the gap rather than inventing commands. The agent MUST preserve unrelated user changes and respect project permissions.
