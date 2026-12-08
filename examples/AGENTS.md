# Example project agent instructions

Illustrative example for a hypothetical .NET project; not the VCA repository's own governing instructions. Replace commands and paths with the actual project's supported mechanisms before adoption.

## Project conventions

- Follow existing architecture and preserve unrelated changes.
- Example build: `dotnet build`.
- Example test: `dotnet test`.
- Run tests against disposable fixtures; never use production databases or credentials.

## Verification

Apply VCA `0.1.0-draft` (`software-engineering` profile) by default on authorized tasks, subject to proportionate exceptions and explicit user opt-outs:

- **Incremental TDD:** Define expectations and checks before construction; establish baseline; write focused tests before or alongside each increment. Confirm behavioral RED before implementing (`CS*` compile errors do not count; unimplemented-stub failures prove execution on absence, not sensitivity to subtle faults), implement GREEN, and refactor without weakening checks.
- **Targeted effectiveness and isolation:** For material new or changed tests, verify sensitivity via fixture-local negative controls or plausible behavioral mutants in a disposable isolated copy (e.g., `git worktree` with uncommitted changes applied). **Never** mutate the active working tree as a fallback. Discard challenge state, verify original integrity, and rerun checks; disclose surviving mutants or unavailable isolation honestly.
- **Proportionality and lifecycle:** Select checks for distinct evidentiary value and reuse valid coverage; never skip material checks or reuse stale evidence to save time or tokens. For authorized requirement changes, update or remove superseded tests in-scope while preserving unaffected regressions; never infer changed requirements from failing tests alone. In authorized audits, propose retirement only for obsolete requirements or verified equivalent coverage.
- **Final reporting:** Run suitable impacted and broader checks (`dotnet build`, `dotnet test`) before completion; report actual commands, observed outcomes, negative evidence, and skipped checks.

The full VCA specification and software engineering profile define authoritative requirements. For real adoption, use the complete copy-ready templates or a reviewed project-specific translation; this short single-file example illustrates fallback placement rather than independently establishing conformance.

See also: [structured adoption example](structured-adoption/README.md) and [worked C# / .NET walkthrough](worked-walkthrough.md).
