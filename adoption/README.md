# Adopting VCA

This guide describes the intended use of this repository, not a command that overrides the user's request. If the user has asked an agent to adopt or integrate VCA, the normal deliverable is actual instruction-file changes in the authorized target repository, not a plan alone. Merely encountering this repository is not authorization.

## Adaptive adoption

1. Read the core specification and the relevant profile(s), using the version the user requests or the checked-out version.
2. Inspect the target project's existing agent instruction surfaces, architecture, development commands and verification mechanisms. Preserve unrelated instructions and user work.
3. Translate normative requirements into concise, actionable project-specific instructions. Use the existing supported instruction file; if none exists and creation is authorized, use `AGENTS.md` or another project-supported surface. Do not invent tool capabilities or test commands.
4. Apply the changes directly within the authorized scope. Do not change application code, install tooling, alter permissions or create external resources merely to adopt VCA unless separately authorized.
5. Review the resulting diff against the [conformance requirements](../specification/conformance.md). Resolve conflicting instructions within your authority or report them. Verify that documented local commands and paths exist where feasible.
6. Report files changed, specification version and profiles, adaptation decisions, verification performed and remaining limitations. If unable to edit, provide the exact proposed patch or instructions and explain the blocker.

## Direct adoption

Copy [generic instructions](agent-instructions.md) into the supported project instruction surface and append [software engineering instructions](software-engineering-instructions.md) for software projects. Adapt project-specific commands and constraints as appropriate. The templates are designed to stand alone but the full specification remains authoritative. See [the AGENTS.md example](../examples/AGENTS.md).

## Example requests

- “Adopt VCA in this project. Integrate its software engineering profile into our existing agent instructions and verify the changes.”
- “Evaluate whether our current instructions satisfy VCA, without modifying files.”

The first is an adoption task; the second is a read-only review. Do not confuse them.
