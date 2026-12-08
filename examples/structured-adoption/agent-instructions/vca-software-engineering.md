# VCA software engineering rules (.NET module)

Illustrative domain module for the hypothetical .NET project (VCA `0.1.0-draft`, `software-engineering` profile).

## Incremental TDD

- Write or update xUnit/NUnit tests before or alongside each meaningful increment (prefer test-first). Never defer all testing until the end or weaken assertions to hide defects.
- Confirm behavioral RED before implementing (`CS*` compile errors do not count; `NotImplementedException` / `default` stub failures prove execution on absence, not sensitivity to subtle faults).
- Implement the minimal change for GREEN, then refactor while preserving verified behavior. Reproduce bugs with regression tests first; protect refactors with characterization tests.

## Targeted test effectiveness and .NET isolation

- Challenge material new or changed checks against plausible faults (omitted null/range guard, flipped comparison `>=`/`>`, wrong UTC comparison, incorrect mapping). Select as many distinct challenges as needed for evidence without imposing an arbitrary cap or running exhaustive mutation campaigns without cause. Prior targeted behavioral RED may satisfy sensitivity for that fault class; absence/stub RED does not.
- **Isolation options (never mutate the active working tree as a fallback):**
  1. **Fixture-local negative control:** Use when directly exercising the check under evaluation (such as malformed inputs to a data-driven validator/parser/schema or a faulty double in a contract suite). Testing a faulty fake alone does not prove a concrete production branch is right; use an executable mutant for specific production logic.
  2. **Disposable `git worktree`:** Use `git worktree add --detach` and carry over staged changes, unstaged changes (`git diff HEAD --binary --output=...`), and untracked files (`git ls-files --others --exclude-standard`) rather than testing stale `HEAD`; if parent dirs are sandbox-blocked, use a gitignored local scratch path and clean it up without ever staging it.
- Verify the intended assertion fails for the intended reason, clean up even on failure, confirm `git status` integrity, and rerun `dotnet test` on the intact working tree. Report surviving mutants or unavailable isolation honestly; discard equivalent mutants that do not violate the contract and pick a contract-violating mutant instead of adding brittle implementation-coupled tests.

## Requirement changes, audits, and final checks

- **Authorized requirement changes:** Update or remove obsolete tests directly in-scope (split mixed tests to preserve valid assertions; test replacement behavior including rejection of removed behavior where required; remove tests for genuinely withdrawn behavior without inventing replacements). Never retain unwanted behavior or add workarounds solely to pass old tests, never infer changed requirements from failing tests alone, never treat the new implementation itself as contract authority, and never hide failures with skip or expected-failure markers unless explicitly authorized and disclosed.
- **Authorized audits:** Propose or retire old tests only with evidence of obsolete requirements or verified equivalent coverage — never for age, cost, inconvenience, failure, or superficial similarity alone. Trace protected behaviors and risks, verify replacement effectiveness, retain uncertain cases, document rationale, and run regression checks. Outside audit scope, report candidates without modifying them; never remove or weaken tests to pass a task or reduce effort.
- **Final integration:** Run impacted tests, broader regression suites (`dotnet test`), `dotnet build`, and `dotnet format --verify-no-changes`. Record exact pre-existing failing test identifiers at baseline, distinguish pre-existing vs. introduced failures so regressions are never masked, report exact commands, observed counts, challenges, and skipped checks, and never claim a full-suite pass from a partial run.
