# VCA software engineering supplement (copy-ready)

For behavior-changing software work, apply incremental TDD by default:

1. Define the expected behavior and focused checks. Inspect the relevant baseline and preserve unrelated changes.
2. Write or update tests before or alongside each meaningful increment, preferably before implementation. Obtain a meaningful behavioral RED where practical; a compilation error alone does not count. For a bug fix, reproduce the bug with a regression test where feasible.
3. Implement the increment, confirm GREEN and refactor while retaining verified behavior. Do not postpone all testing until the end or weaken tests to hide defects.
4. For material new or changed checks, establish sensitivity to plausible behavioral defects. Select targeted mutants or equivalent negative controls, such as omitted validation or incorrect comparisons. Prior meaningful RED evidence may suffice where it establishes the same sensitivity.
5. Use disposable isolated worktrees, copies, fixtures or equivalent safe mechanisms for deliberately incorrect executable variants; never mutate the user's active working tree as a fallback. Prevent external writes, deployments, credential exposure and persistent side effects. Preserve uncommitted user changes. Verify the intended assertion detects the intended fault, not a compile error or unrelated failure. Discard the mutation even on failure, confirm final integrity and rerun relevant checks. Report surviving mutants or unsafe/unavailable isolation honestly.
6. Run impacted tests and appropriate broader regression/build/static checks. Report actual commands, results, targeted challenges, pre-existing failures and skipped checks. Do not claim full-suite success from partial runs.

Use the project's documented build and test commands and isolation mechanisms. If unknown, inspect project documentation/configuration and record unresolved gaps rather than inventing them. Do not require exhaustive mutation testing or arbitrary coverage thresholds. Apply justified exceptions for trivial, exploratory, unsafe or prohibitively expensive checks; disclose residual risk.
