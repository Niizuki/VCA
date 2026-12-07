# Example project agent instructions

Illustrative example for a hypothetical .NET project; not the VCA repository's own governing instructions. Replace commands and paths with the actual project's supported mechanisms before adoption.

## Project conventions

- Follow existing architecture and preserve unrelated changes.
- Example build: `dotnet build`.
- Example test: `dotnet test`.
- Run tests against disposable fixtures; never use production databases or credentials.

## Verification

Apply VCA 0.1.0-draft: identify expected behavior and checks before implementation; work incrementally; establish baseline and meaningful negative evidence; verify the intended result; challenge important checks where safe; confirm final integrity; report observed evidence and limitations. Verification is the default, subject to proportionate justified exceptions and explicit authorized opt-out.

For behavior changes, write focused tests before or alongside each increment, preferably first. Demonstrate relevant RED, implement, demonstrate GREEN and refactor without weakening checks. For material test changes, use plausible negative controls or targeted mutants in a disposable isolated copy that preserves the user's intended state without modifying their working tree. A compile error or unrelated failure does not establish sensitivity. Discard challenge state, verify original integrity and rerun checks. Never perform unsafe mutation as a fallback. Disclose surviving mutants, skipped checks and reasons. Run suitable impacted and broader checks before completion; report actual results, not assumptions.

Prefer focused checks and existing relevant coverage; group related work and avoid redundant tests or mutations. Run broader checks when integration risk warrants them. Perform all meaningful verification even if numerous tests are needed; do not skip checks or reuse stale evidence to save time or tokens. For authorized requirement changes, update or remove superseded tests directly, without preserving unwanted behavior just to keep old tests green. Preserve still-valid assertions and compatibility obligations, verify replacement behavior and regressions, and record the rationale. Do not infer changed requirements from failing tests. In authorized audits, propose retirement only for obsolete requirements or verified equivalent coverage; document evidence, retain uncertain cases and verify regressions after authorized retirement.

The full VCA specification and software engineering profile define authoritative requirements. For real adoption, use the complete copy-ready templates or a reviewed project-specific translation; this short example illustrates placement and customization rather than independently establishing conformance.
