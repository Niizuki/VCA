# VCA software engineering rules (.NET module)

Illustrative domain module for the hypothetical .NET project (VCA `0.1.1-draft`, `software-engineering` profile). Bracketed identifiers cite the profile requirements each rule translates.

## Incremental TDD

- Write or update xUnit tests before or alongside each meaningful increment (prefer test-first). Never defer all testing until the end or weaken assertions to hide defects. [SE-TDD-1]
- Confirm behavioral RED before implementing (`CS*` compile errors do not count; `NotImplementedException` / `default` stub failures prove execution on absence, not sensitivity to subtle faults). [SE-TDD-2, SE-TDD-3]
- Invalid states made unrepresentable by the type system (strongly typed IDs, non-nullable reference types with warnings as errors, exhaustive `switch` expressions over closed hierarchies) need no artificial runtime RED or mutant. [SE-TDD-4]
- Implement the minimal change for GREEN, then refactor while preserving verified behavior. Reproduce bugs with regression tests first; protect refactors with characterization tests; use a negative control for tests that already pass. [SE-TDD-1, SE-TDD-5]

## Targeted test effectiveness and .NET isolation

- Challenge material new or changed checks against plausible faults (omitted null/range guard, flipped comparison `>=`/`>`, wrong UTC comparison, incorrect mapping). Select as many distinct challenges as needed for evidence without imposing an arbitrary cap or running exhaustive mutation campaigns without cause. Prior targeted behavioral RED may satisfy sensitivity for that fault class; absence/stub RED does not. [SE-EFF-1]
- Mutants are discarded after evaluation and never committed; keeping a small deterministic self-test of a project-owned guard is fine. [SE-EFF-2]
- **Isolation options (never mutate the active working tree as a fallback):**
  1. **Fixture-local negative control:** Use when directly exercising the check under evaluation (such as malformed inputs to a data-driven validator/parser/schema or a faulty double in a contract suite). Testing a faulty fake alone does not prove a concrete production branch is right; use an executable mutant for specific production logic. [SE-EFF-3]
  2. **Disposable `git worktree`:** Use `git worktree add --detach` and carry over staged changes, unstaged changes (`git diff HEAD --binary --output=...`), and untracked files (`git ls-files -z --others --exclude-standard`) rather than testing stale `HEAD`; if parent dirs are sandbox-blocked, use a gitignored local scratch path and clean it up without ever staging it. Run PowerShell recipes fail-closed (`$ErrorActionPreference = 'Stop'`, `$PSNativeCommandUseErrorActionPreference = $true`) and remove only what the recipe created; see the [worked walkthrough](../../worked-walkthrough.md). [SE-EFF-4]
- Verify the intended assertion fails for the intended reason, clean up in a bounded `try/finally` flow even on failure, confirm `git status` integrity, and rerun `dotnet test` on the intact working tree. Evaluate challenges against the final behavioral implementation and assertions (re-challenge if later refactoring weakens sensitivity). Report surviving mutants or unavailable isolation honestly; discard equivalent mutants that do not violate the contract and pick a contract-violating mutant instead of adding brittle implementation-coupled tests. [SE-EFF-5]

## Meaningful test selection

- Use the commands in `AGENTS.md`; never invent commands, and never run the `[Trait("Category", "Interactive")]` or benchmark tests without explicit opt-in. [SE-ADP-1]
- Reuse valid existing coverage; add tests for distinct behavior, boundaries, or regression risks rather than every touched line or private helper. [SE-SEL-1, SE-SEL-3]
- Derive expected outcomes from requirements rather than duplicating the implementation's formula, and do not mock away the behavior under test so assertions merely echo mock setup. [SE-SEL-1]
- Run focused checks during construction (`dotnet test --filter`) and broader suites at integration boundaries; use document checks for doc-only edits unless executable behavior is affected. Never skip meaningful checks to save test count, time, or tokens, and never reuse stale evidence. [SE-SEL-1, SE-SEL-3]
- Verify view-model and state logic with headless unit tests; reserve manual inspection for aesthetic qualities and report it as manual. [SE-SEL-2]

## Requirement changes, audits, and final checks

- **Authorized requirement changes:** Update or remove obsolete tests directly in-scope (split mixed tests to preserve valid assertions; test replacement behavior including rejection of removed behavior where required; remove tests for genuinely withdrawn behavior without inventing replacements). Never retain unwanted behavior or add workarounds solely to pass old tests, never infer changed requirements from failing tests alone, never treat the new implementation itself as contract authority, and never hide failures with `Skip` or expected-failure markers unless explicitly authorized and disclosed. [SE-LIF-1, SE-LIF-2, SE-LIF-3, SE-LIF-4, SE-LIF-5, SE-LIF-6]
- **Authorized audits:** Propose or retire old tests only with evidence of obsolete requirements or verified equivalent coverage — never for age, cost, inconvenience, failure, or superficial similarity alone. Trace protected behaviors and risks, verify replacement effectiveness, retain uncertain cases, document rationale, and run regression checks. Outside audit scope, report candidates without modifying them; never remove or weaken tests to pass a task or reduce effort. [SE-RET-1, SE-RET-2, SE-RET-3]
- **Final integration:** Run impacted tests, broader regression suites (`dotnet test`), `dotnet build`, and `dotnet format --verify-no-changes`. Record exact pre-existing failing test identifiers at baseline, distinguish pre-existing vs. introduced failures so regressions are never masked, report exact commands, observed counts, challenges, and skipped checks, and never claim a full-suite pass from a partial run. [SE-INT-1]
- **Platform honesty:** CI runs on Linux only; say so rather than implying Windows or macOS verification. [SE-INT-2]
