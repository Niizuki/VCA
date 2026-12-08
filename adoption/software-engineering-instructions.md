# VCA software engineering supplement (copy-ready)

For behavior-changing software work, apply incremental TDD and targeted effectiveness checks by default:

## Incremental TDD

- **Test before or alongside:** Write or update focused tests before or alongside each meaningful increment (prefer test-first). Never defer all testing until the end or weaken assertions to hide defects.
- **Confirm meaningful RED:** Obtain a behavioral failure before implementing. Compile errors do not count; an absence/stub RED (e.g., `NotImplementedException` or `default` return) proves execution on missing behavior, not sensitivity to subtle faults.
- **Implement and refactor:** Make tests GREEN with the smallest coherent change, then refactor while keeping verified behavior intact. Reproduce bugs with regression tests before fixing; protect refactors with existing or added characterization tests.

## Targeted test effectiveness and isolation

- **Challenge material checks:** For material new or changed tests, verify sensitivity to plausible behavioral defects (omitted validation, wrong comparison, incorrect authorization, wrong mapping) using targeted mutants or fixture-local negative controls. Select as many distinct challenges as needed for evidence; do not impose an arbitrary cap or run exhaustive mutation campaigns without cause. Prior targeted behavioral RED may suffice for that same fault class; absence/stub RED does not.
- **Prefer lightweight safe isolation:** Use fixture-local or test-injected negative controls whenever they establish equivalent sensitivity without touching production files. For executable mutants, use a disposable `git worktree` (apply uncommitted changes via diff/patch rather than testing stale `HEAD`), a scoped temporary copy, or a sandboxed environment.
- **Never mutate the active working tree:** Never use the user's active working tree as a fallback if isolation is unavailable. Prevent external writes, deployments, credential exposure, and persistent side effects, and preserve uncommitted user changes.
- **Verify, dispose, and confirm integrity:** Confirm the intended assertion catches the intended fault (not a compile or unrelated error), discard challenge state even on failure, confirm final code integrity, and rerun relevant tests. Report surviving mutants or unavailable isolation honestly.

## Meaningful test selection

- **Use project mechanisms:** Follow the project's documented build, test, and isolation commands. Inspect project docs/config and report gaps rather than inventing commands.
- **Target distinct risk:** Reuse valid existing coverage; add tests for distinct behavior, boundaries, or regression risks rather than every touched line or private helper.
- **Scale by increment and risk:** Run focused checks during construction and broader suites at integration boundaries; use document checks for doc-only edits unless executable behavior is affected. Never skip meaningful checks to reduce test count, time, or tokens, and never reuse stale evidence. Apply justified exceptions for trivial, exploratory, unsafe, or resource-blocked checks with disclosed residual risk.

## Authorized requirement changes

- **Update superseded tests in-scope:** When an authorized task changes a requirement, update or remove obsolete tests directly within that task (no separate audit needed). Never keep unwanted behavior or add workarounds solely to pass old tests.
- **Preserve unaffected coverage:** Split mixed tests to retain still-valid assertions, compatibility guarantees, and unrelated regression checks. Test replacement behavior (including rejection of old behavior where required); remove tests for genuinely withdrawn requirements without inventing replacements.
- **Never guess contract changes:** A failing test alone is not proof that a requirement changed. Resolve material ambiguity with the user or authoritative docs, record the change, and never conceal failures using skipped or expected-failure markers unless explicitly authorized and disclosed.

## Authorized audit test retirement

- **Retire only on evidence:** During an explicitly authorized audit, propose or perform test retirement only for demonstrably obsolete requirements or verified equivalent coverage — never for age, execution cost, inconvenience, a failing result, or superficial similarity alone.
- **Trace and verify first:** Map protected behaviors and regression risks, verify replacement sensitivity, retain uncertain cases, document rationale, and run regression checks. Outside authorized audit scope, report candidates without modifying them; never remove or weaken tests to make work pass or reduce effort.

## Final integration and reporting

- **Verify integration:** Run impacted tests, risk-appropriate broader regression suites, and applicable build, static analysis, and formatting checks.
- **Report actual evidence:** State exact commands, observed results, targeted challenges and outcomes, pre-existing vs. introduced failures, and skipped checks with reasons. Never claim a full-suite pass from a partial run.
