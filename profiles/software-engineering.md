# Software engineering profile

Status: normative when adopted with the VCA core.

This profile applies to software construction and behavior-changing maintenance. It combines incremental TDD and selective mutation testing with integrity safeguards. It does not mandate a language, framework, test tool or coverage percentage.

## Incremental TDD

For each meaningful new or changed behavior, agents MUST identify acceptance criteria and write or update focused tests before or alongside implementation, rather than defer all testing until after the feature is built. Prefer test-first where feasible. Confirm an appropriate RED state before implementing the behavior, then implement and confirm GREEN. Refactor while preserving verified behavior.

RED MUST establish a relevant missing or incorrect behavior. A build or compilation failure alone does not demonstrate behavioral test sensitivity. Where a new API requires scaffolding before tests can execute, add the minimum scaffold and obtain a meaningful behavioral failure where practical.

Distinguish **absence/stub RED** (failing merely because new functionality is unimplemented, such as a placeholder returning `default` or throwing `NotImplementedException`) from **targeted behavioral RED** (such as a regression test reproducing a specific defect or wrong boundary against an otherwise working implementation). Absence/stub RED confirms that the test runs and fails when behavior is missing, not that its assertions catch plausible behavioral faults.

Where a language's type system or static analyzer makes an invalid state unrepresentable at compile time (for example, distinct strongly typed identifiers, non-nullable types, private single-case unions, or exhaustive pattern matching), that static guarantee directly satisfies the invariant; agents do not owe an artificial runtime behavioral RED test or runtime mutant for states that cannot compile. This complements — rather than weakens — the rule that a compilation error in a runtime test does not establish runtime test sensitivity.

For existing passing tests, use an appropriate negative control where necessary. For bug fixes, a regression test SHOULD reproduce the defect before the fix. For refactors, preserve behavior with existing or added characterization tests. Do not weaken assertions, delete meaningful coverage or alter requirements merely to make tests pass.

## Test effectiveness

For material newly introduced or changed checks, agents MUST evaluate whether the check detects a plausible relevant fault, subject to the core proportionality and isolation requirements. Select focused behavioral mutants (e.g. omitted validation, wrong comparison, incorrect authorization decision, wrong mapping). Select as many distinct, meaningful challenges as necessary to establish the required sensitivity. Do not impose an arbitrary numerical cap or perform exhaustive mutation campaigns without an evidentiary reason. Keep challenges ephemeral, disposable, in-session checks rather than proliferating committed meta-verifiers, mutation probe corpora, or prose-policing regex scripts. A previously observed targeted behavioral RED MAY suffice if it specifically establishes sensitivity to the relevant fault class; an absence/stub RED does not suffice by itself for material new behavior, and no single RED automatically proves sensitivity to other plausible defects.

Prefer **fixture-local or test-injected negative controls** whenever they directly exercise the check under evaluation with lower overhead (for example, feeding a malformed input or fixture to a data-driven validator, parser, schema, or query, or running a shared contract suite against a faulty double). Testing a faulty fake alone does **not** prove that a concrete production branch or operator is correct; use an executable mutant when challenging specific production logic. For executable code mutants, use the lightest isolated environment that faithfully evaluates the intended assertion and preserves full integrity without modifying the user's active worktree:
- A disposable `git worktree` (note that `git worktree add --detach` checks out a commit, so **staged changes, unstaged changes, and newly created untracked files** MUST all be carried over into the isolated copy rather than testing stale `HEAD`).
- A scoped temporary copy (excluding heavy build caches where appropriate) or a sandboxed runner/container. When a sandbox restricts paths outside the workspace root, a gitignored local scratch path may be used provided it is cleaned up and never staged or committed.

Ensure no production credentials, deployment, external writes or shared persistent state are exposed.

Confirm the intended assertion fails for the intended reason; discard the challenge; verify final code integrity and rerun the relevant tests on the intended state. Evaluate challenges against the final behavioral implementation and assertions: if subsequent refactoring or cleanup alters control flow or assertions in a way that could weaken sensitivity, re-run the affected challenge rather than reusing stale challenge evidence. A surviving mutant requires investigation or explicit disclosure, not a fabricated success; if a surviving mutant does not actually violate the behavioral contract (an equivalent mutant), discard it as a non-fault and select a contract-violating mutant rather than writing brittle, implementation-coupled tests merely to kill it. If no safe isolation mechanism is available, skip the executable mutation, disclose the limitation, and never mutate the active working tree as a fallback.

## Meaningful test selection

Use existing meaningful coverage before adding tests. Add or change tests for distinct behavior, regression risks or missing evidence, not merely because code was touched. Derive expected outcomes from requirements rather than duplicating the implementation's formula, and do not mock away the behavior under test so assertions merely echo mock configuration. Prefer focused tests during each coherent increment, parameterized cases where useful, and broader suites at integration boundaries. For UI or visual software, verify behavioral presentation and state logic with deterministic headless checks or pure resolvers, reserving manual visual inspection strictly for genuinely aesthetic qualities (such as legibility, proportion, or motion feel) and reporting manual checks explicitly rather than claiming automated coverage. A documentation-only edit ordinarily needs relevant document checks, not a full application test suite, unless it affects executable examples, build inputs or other behavior.

Do not create a test for every private helper or mutate every line as a ritual. Choose plausible faults for material behavior; a targeted behavioral RED or existing negative control may satisfy the same sensitivity requirement if its evidence remains valid. Do not reuse stale results after relevant changes, omit important integration checks, or skip required post-challenge checks. Follow the [core proportionality requirements](../specification/exceptions.md).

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

Run suitable impacted tests and broader regression checks according to risk. Build, static analysis, formatting and integration checks SHOULD be used when applicable. Record exact pre-existing failing test identifiers or errors at baseline, confirm no new failures are introduced, and never allow pre-existing failures to mask a new regression. Report actual commands/results, relevant mutations and their outcomes, skipped checks and reasons. Do not claim a green suite from a partial run.

## Project adaptation

Project instructions SHOULD identify build/test commands, relevant test suites, fixture conventions, isolation options, protected paths, and prohibited side effects. If these cannot be determined, state the gap rather than inventing commands. The agent MUST preserve unrelated user changes and respect project permissions.
