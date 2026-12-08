# Changelog

## Unreleased

Non-normative changes (examples and repository hygiene; no requirement changed):

- Worked walkthrough and structured-adoption example now use NUnit instead of xUnit (`[Test]`, `[TestCaseSource]` with typed `TestCaseData<decimal, …>`, constraint-model `Assert.That`); the sample report quotes NUnit's actual failure output.
- The walkthrough's C# snippets and PowerShell worktree recipe were executed on Windows (PowerShell 7.6, .NET 10, NUnit 4.3) for the first time, including the survived, off-target, mutant-not-applied and failed-setup paths.
- Removed a committed Python bytecode file and ignored `__pycache__/` and `*.pyc`.

## 0.1.1-draft — 2026-12-08

Normative changes (new obligations, so released under a new version string per CON-VER-1):

- Added stable requirement identifiers to every normative statement (`P1`–`P8`, `EXE-*`, `VER-*`, `EXC-*`, `CON-*`, `SE-*`) and documented the identifier convention in `specification/principles.md`.
- Added CON-VER-1 (exact version strings; any normative change ships under a new version string) to `specification/conformance.md`; execution assessments now classify requirements by identifier (CON-EXE-1), and adopted instructions SHOULD cite the identifiers they translate (CON-ADO-1).
- Added to SE-EFF-4 that isolation recipes MUST fail closed and that cleanup must not touch paths a recipe did not create.
- Made `profiles/software-engineering.md` language-neutral (stub RED no longer described with .NET names) and replaced the default rule against committed meta-verifiers, mutation probe corpora and prose-policing regex scripts with SE-EFF-2 (challenge state is temporary; durable negative tests are ordinary tests). The stricter scaffolding limits remain available in optional add-on 4.

Templates, examples and tooling:

- Relicensed the whole repository under CC0 1.0 Universal (previously the specification and documentation used an attribution license, with templates and examples already under CC0); `tools/check_docs.py` now requires the CC0 URL and flags any remaining reference to the superseded license.
- Copy-ready templates and structured-adoption example modules now cite requirement identifiers per bullet; restored rules that had drifted out of them (core template: EXE-STG-7 re-challenge, VER-NEG-2; example modules: SE-TDD-4, SE-SEL-2, SE-INT-2, EXE-STG-7).
- Worked walkthrough: `TheoryData<decimal, …>` replaces double-typed `InlineData`; typed `PromoFailureReason` enum; PowerShell worktree recipe made fail-closed (`$ErrorActionPreference`, `$PSNativeCommandUseErrorActionPreference`), uses unique temp paths, removes only what it created, verifies the mutant applied, and checks that the intended test detected it.
- Added `examples/conformance-report.md` (CON-EXE-1 assessment showing met, justified exception, not applicable and unknown).
- Added `evaluation/field-notes.md` (incident record format and first real entry) and `evaluation/benchmark-design.md` (draft protocol); README's practical-experience statement is now labeled as an inferred self-assessment and points to both.
- Added `tools/check_docs.py`, a standard-library maintenance script for this repository (links, anchors, version strings, requirement-ID coverage and parity, specification neutrality heuristic, license paths) with a seeded-fault `--self-test`; updated `AGENTS.md`, `README.md` and `ROADMAP.md` scope statements accordingly.

Earlier changes since 0.1.0-draft:

- Backported cross-platform/environment verification honesty, custom-guard negative self-tests vs. meta-verifier sprawl, clean-candidate tiered receipts, and interactive/hardware/timing-sensitive check boundaries into `profiles/software-engineering.md`, `adoption/software-engineering-instructions.md`, and `adoption/optional-addons.md` (blocks 4–7).
- Added explicit guidance in `README.md`, `adoption/README.md`, and `adoption/optional-addons.md` for adopting agents to evaluate optional blocks per project and ask the user when applicability is uncertain.
- Documented the compiled single-root structured adoption pattern in `adoption/README.md` and behavioral vs. aesthetic UI verification separation in `profiles/software-engineering.md` and `adoption/software-engineering-instructions.md`.
- Clarified compile-time / type-system enforcement (unrepresentable invalid states need no artificial runtime RED or mutant) and ephemeral-challenge boundaries in `profiles/software-engineering.md` and `adoption/software-engineering-instructions.md`.
- Added copy-ready opt-in high-assurance blocks (`adoption/optional-addons.md`, dedicated under CC0 1.0 in `LICENSE.md`) and cross-linked from `README.md` and `adoption/README.md`.
- Added root `AGENTS.md` adopting VCA `0.1.0-draft` inside the VCA repository itself.
- Added re-challenge invalidation after post-challenge refactors (`specification/execution.md`, `profiles/software-engineering.md`, `adoption/software-engineering-instructions.md`) and explicit anti-tautological / anti-over-mocking test rules.
- Strengthened `specification/conformance.md` (supported module reference mechanisms, no mechanical-enforcement claims, domain-neutral checklist) and added concrete conflict-detection examples to `adoption/README.md`.
- Wrapped the PowerShell `git worktree` recipe in `try/finally` disposal in `examples/worked-walkthrough.md` and aligned `examples/AGENTS.md` and `examples/structured-adoption/` with all profile updates.
- Clarified fixture-local vs. executable mutant boundaries, `git worktree --detach` handling for staged/unstaged/untracked changes and sandboxed scratch paths, equivalent mutants, contract authority, and pre-existing failing baselines across `profiles/software-engineering.md`, `adoption/` templates, and `examples/`.
- Made `specification/verification.md` domain-neutral (removing language-specific placeholder wording) and aligned `profiles/software-engineering.md` wording on targeted behavioral RED.
- Fixed test-count arithmetic, PowerShell `git worktree` recipe, and Markdown blockquote spacing in `examples/worked-walkthrough.md`, and expanded `examples/structured-adoption/` modules to full normative parity.
- Clarified absence/stub RED vs. behavioral sensitivity and documented lightweight isolation patterns in `specification/verification.md` and `profiles/software-engineering.md`.
- Refactored copy-ready templates (`adoption/agent-instructions.md`, `adoption/software-engineering-instructions.md`) for scannable operational clarity while preserving all normative requirements.
- Added a worked C# / `.NET` walkthrough (`examples/worked-walkthrough.md`) and a modular structured-adoption example (`examples/structured-adoption/`).
- Reduced duplicated normative prose in `README.md`, finalized licensing in `LICENSE.md` (extending CC0 1.0 to `examples/`), and tidied `CHANGELOG.md`.
- Distinguished in-scope test changes for authorized requirement evolution from audit-driven retirement; clarified mixed assertions, withdrawn requirements, compatibility, regression protection and ambiguous contracts.
- Made evidence-driven verification and avoidance of redundant ceremony explicit in the normative core, software profile and adoption templates.
- Clarified that proportionality is about meaningful evidence, not minimizing test count, time or tokens. Added guarded test retirement during authorized audits.
- Removed references to external feature proposals.
- Added recommended structured adoption, including instruction discovery, scoping, deduplication and a single-file fallback.

## 0.1.0-draft — 2026-12-07

- Initial normative core: principles, lifecycle, evidence, exceptions and conformance.
- First domain profile: software engineering, incremental TDD and targeted test effectiveness.
- Direct and adaptive adoption guidance, copy-ready templates and an illustrative AGENTS.md example.
- Explicit authorization and isolation boundaries; future implementation is optional and uncommitted.

### Documentation clarification

- Documented practical experience, additional time and token costs, and the absence of correctness or agent-adherence guarantees in the README.
