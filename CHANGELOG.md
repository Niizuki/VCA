# Changelog

## Unreleased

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
