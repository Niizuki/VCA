# VCA software engineering rules (.NET module)

Illustrative domain module for the hypothetical .NET project (VCA `0.1.0-draft`, `software-engineering` profile).

## Incremental TDD

- Write or update xUnit/NUnit tests before or alongside each meaningful increment (prefer test-first). Never defer all testing until the end.
- Confirm behavioral RED before implementing (`CS*` compile errors do not count; `NotImplementedException` / `default` stub failures prove execution on absence, not sensitivity to subtle faults).
- Implement the minimal change for GREEN, then refactor while preserving verified behavior. Reproduce bugs with regression tests first; protect refactors with characterization tests.

## Targeted test effectiveness and .NET isolation

- Challenge material new or changed checks against plausible faults (omitted null/range guard, flipped comparison `>=`/`>`, wrong UTC comparison, incorrect mapping). Prior targeted behavioral RED may satisfy sensitivity for that fault class; absence/stub RED does not.
- **Isolation options (never mutate the active working tree as a fallback):**
  1. **Fixture-local negative control:** Inject a faulty predicate, clock, or stub collaborator inside test code whenever equivalent.
  2. **Disposable `git worktree`:** Export uncommitted changes (`git diff > ../challenge.patch`), create `git worktree add ../challenge HEAD`, apply the patch, mutate and run `dotnet test`, then `git worktree remove --force ../challenge` and delete the patch.
- Verify the intended test fails for the intended reason, clean up even on failure, confirm `git status` integrity, and rerun `dotnet test` on the intact working tree. Report surviving mutants or unavailable isolation honestly.

## Requirement changes, audits, and final checks

- **Authorized requirement changes:** Update or remove obsolete tests directly in-scope (split mixed tests to preserve valid assertions; test replacement behavior; remove tests for genuinely withdrawn behavior). Never infer changed requirements from failing tests alone.
- **Authorized audits:** Propose or retire old tests only with evidence of obsolete requirements or verified equivalent coverage; outside audit scope, report candidates without modifying them.
- **Final integration:** Run impacted tests, broader regression suites (`dotnet test`), `dotnet build`, and `dotnet format --verify-no-changes`. Report exact commands, observed counts, challenges, and any skipped checks.
