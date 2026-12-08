# Worked VCA walkthrough (C# / .NET)

Non-normative illustrative example for a hypothetical .NET project; not VCA's governing instructions or a standalone conformance standard.

## Scenario

Add promo code validation (`PromoCodeValidator.Validate(subtotal, expiresAtUtc, utcNow)`):
- Valid only when `subtotal >= 100m` and `expiresAtUtc > utcNow`.
- Return specific failure reasons (`BelowMinimumSubtotal`, `Expired`) so callers do not rely on a generic boolean.

## 1. Baseline and increment

- **Baseline:** `dotnet test` passes (18/18 existing tests).
- **Increment:** Implement `PromoCodeValidator.Validate` with boundary checks for subtotal (`99.99m` vs `100.00m`) and UTC expiry (`expiresAtUtc == utcNow` vs `expiresAtUtc > utcNow`).

## 2. Weak RED vs. meaningful RED

```csharp
// Weak absence/stub RED: fails on NotImplementedException, not on wrong logic.
// Even a broken implementation returning ValidationResult.Ok() or wrong bounds could slip past weak assertions.
[Fact]
public void Validate_ReturnsResult()
{
    var result = validator.Validate(100m, futureUtc, nowUtc);
    Assert.NotNull(result);
}

// Meaningful RED: targets exact boundaries and distinct failure reasons.
[Theory]
[InlineData(99.99, false, "BelowMinimumSubtotal")]
[InlineData(100.00, true, null)]
public void Validate_EnforcesMinimumSubtotal(decimal subtotal, bool expectedValid, string? expectedReason)
{
    var result = validator.Validate(subtotal, futureUtc, nowUtc);
    Assert.Equal(expectedValid, result.IsValid);
    Assert.Equal(expectedReason, result.FailureReason);
}
```

Confirm RED against a minimal stub (`throw new NotImplementedException()`). Note: because that stub failure only proves the test runs on missing behavior (**absence/stub RED**), it does **not** yet prove sensitivity to subtle boundary bugs once implemented.

## 3. GREEN and targeted challenge (good vs. bad mutant)

Implement the minimal validator so `dotnet test` passes (22/22). Then evaluate sensitivity for the new behavioral checks:

- **Bad mutant (invalid evidence):** Deleting a semicolon or breaking types causes a compile error (`CS1002`). Compile failures do not prove assertion sensitivity.
- **Plausible behavioral mutant (valid evidence):** Flip `subtotal >= 100m` to `subtotal > 100m` in an isolated copy.

Two lightweight isolation options (never mutate the active working tree as a fallback):

1. **Disposable `git worktree` (with uncommitted changes applied):**
   ```pwsh
   git diff > ../vca-work.patch
   git worktree add ../vca-challenge HEAD
   git -C ../vca-challenge apply ../vca-work.patch
   # Apply the >= to > mutant in ../vca-challenge, run dotnet test -> fails on InlineData(100.00, true, null)
   git worktree remove --force ../vca-challenge
   Remove-Item ../vca-work.patch
   ```
2. **Fixture-local negative control (zero production edits):** When testing a wrapper or policy configured via a delegate/rule parameter, pass a deliberately faulty predicate (`s => s > 100m`) in a test-only harness to confirm the test suite's assertions reject that fault without copying the repo.

**Catching a surviving mutant:** Suppose a second mutant removes the `expiresAtUtc > utcNow` check in the isolated worktree and the suite still passes (`22/22`) because all existing test cases passed `futureUtc`. The surviving mutant exposed missing coverage — add boundary cases for `expiresAtUtc == utcNow` (expired) and `expiresAtUtc == utcNow.AddSeconds(1)` (valid), confirm the mutant now fails for `Expired`, discard the worktree, and rerun `dotnet test` on the intact active tree (`24/24`).

## 4. Concise completion report ("what good looks like")

> **Scope:** Implemented `PromoCodeValidator.Validate` (`subtotal >= 100m`, `expiresAtUtc > utcNow`) under VCA `0.1.0-draft` (`software-engineering` profile).
> **Observed positive checks:**
> - Baseline: `dotnet test` — 18 passed, 0 failed.
> - Final state: `dotnet test --no-restore` — 24 passed, 0 failed (4 subtotal boundary cases, 2 UTC expiry boundary cases added).
> **Negative evidence / challenges (isolated `git worktree`, uncommitted diff applied):**
> - Subtotal mutant (`>=` -> `>`): caught by `Validate_EnforcesMinimumSubtotal(100.00)` (expected `IsValid=true`, got `false` / `BelowMinimumSubtotal`).
> - Expiry guard removed: initially survived; added `Validate_EnforcesUtcExpiry` (`== utcNow` / `+1s`), re-challenged in worktree, and caught (`Expired` expected).
> **Integrity & limitations:** Disposable worktree removed cleanly; `git status` verified intact; final `dotnet test` rerun passed on active working tree. Static analyzer (`dotnet format --verify-no-changes`) not run (not configured in project).
