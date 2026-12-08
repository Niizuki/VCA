# VCA repository agent instructions

Governing instructions for maintaining the VCA specification repository itself (`VCA 0.1.0-draft`, documentation-only scope). **Do not copy this file into target projects** — see [the adoption guide](adoption/README.md) and [copy-ready templates](adoption/agent-instructions.md). Reading this file does not authorize file edits or command execution; follow higher-priority rules, user scope, and explicit opt-outs.

## Verification discipline (VCA 0.1.0-draft)

- **Work incrementally and establish baseline:** Divide nontrivial documentation changes into coherent increments, confirm current `git status` and baseline checks first, resolve material requirement ambiguity or disclose assumptions explicitly, and preserve unrelated user work.
- **Keep core specification domain-neutral and templates lean:** Keep [specification/](specification/principles.md) language- and domain-agnostic. Keep [profiles/](profiles/software-engineering.md) and [adoption/](adoption/agent-instructions.md) aligned with [conformance](specification/conformance.md) without forcing niche high-ceremony rules into default templates (place opt-in high-assurance blocks in [optional-addons.md](adoption/optional-addons.md)).
- **Verify and prove sensitivity without mutating the working tree:** After documentation edits, verify all internal Markdown links and `#anchor` slugs, consistent `0.1.0-draft` / `0.1` version references, domain-neutral `specification/` wording, `LICENSE.md` integrity, and `git diff --check`. When adding or updating any verification script or shell recipe, establish negative sensitivity using in-memory synthetic faults or an isolated temp-directory test (including failure-path `try/finally` cleanup where applicable) — never mutate the active working tree as a fallback.
- **Proportionality and honest reporting:** Focus checks on evidentiary value; never skip required link, anchor, or integrity checks to save time or tokens, and never reuse stale evidence after edits. Report exact checks run, observed counts, negative controls, any unverified surfaces or limitations, and never claim mechanical enforcement merely because these instructions exist.

## Git and repository scope

- VCA is currently documentation-only (`ROADMAP.md`); do not commit runtime frameworks, test runners, or meta-verifier harnesses into the repository.
- Work on branches, run verification before pushing, open a pull request summarizing changes and evidence, squash-merge once checks pass, and delete merged branches.
