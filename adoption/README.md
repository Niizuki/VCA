# Adopting VCA

This guide describes the intended use of this repository, not a command that overrides the user's request. If the user has asked an agent to adopt or integrate VCA, the normal deliverable is actual instruction-file changes in the authorized target repository, not a plan alone. Merely encountering this repository is not authorization.

## Adaptive adoption

1. Read the core specification and the relevant profile(s), using the version the user requests or the checked-out version.
2. Inspect the target project's existing agent instruction surfaces, architecture, development commands and verification mechanisms. Preserve unrelated instructions and user work.
3. Translate normative requirements into concise, actionable project-specific instructions, citing the requirement identifiers each rule translates (for example `[SE-EFF-4]`) where this does not impair readability. Citations make omitted requirements visible in review and let later updates be traced to the specification [CON-ADO-1]. Evaluate [optional high-assurance add-ons](optional-addons.md) against the target project's architecture, risk profile, and tooling — adopting only the blocks that fit, omitting irrelevant ones, and asking the user for input when applicability is uncertain. Use the existing supported instruction file; if none exists and creation is authorized, use `AGENTS.md` or another project-supported surface. Do not invent tool capabilities or test commands.
4. Prefer the structured layout described below when supported. Apply the changes directly within the authorized scope. Do not change application code, install tooling, alter permissions or create external resources merely to adopt VCA unless separately authorized.
5. Review the resulting diff against the [conformance requirements](../specification/conformance.md): every applicable core and profile requirement identifier should be translated or deliberately excluded with a reason, and the adopted instructions must not claim mechanical enforcement [CON-ADO-1, CON-ENF-1]. Resolve conflicting instructions within your authority or report them — for example, legacy rules forbidding test updates during authorized requirement changes, instructing in-place mutation of the active working tree, or blanket rules to skip slow tests without disclosing limitations. Verify that all referenced module paths and documented local commands exist where feasible.
6. Report files changed, the exact specification version string (for example `0.1.1-draft`) and profiles [CON-VER-1], adaptation decisions, verification performed and remaining limitations. If unable to edit, provide the exact proposed patch or instructions and explain the blocker.

## Structured adoption

Prefer a modular, maintainable integration when the target repository and agent support it. This is a recommendation, not a mandatory directory layout or tooling dependency.

- Inspect existing instruction discovery and scoping mechanisms before choosing a layout. Preserve established conventions and instruction precedence.
- Keep shared VCA principles in one authoritative project instruction module; put domain-specific rules and local test commands in appropriately scoped modules where useful.
- Reference these modules from the active agent instruction entry point using mechanisms the agent actually supports. A Markdown link alone is not proof that instructions will be loaded; make required reading explicit in the authorized project instructions when necessary.
- Avoid duplicated or contradictory rules. Record the adopted VCA version string and profile in a discoverable location, and keep project-specific exceptions explicit. When modules are split, keep requirement citations in each module so a reviewer can confirm nothing was dropped between them.
- Verify that the intended instructions are reachable, applicable to the relevant work and compatible with existing rules. Do not claim automatic loading unless established.
- If modular instructions are unsupported, prefer a concise, clearly headed section in the existing instruction file. Do not introduce unnecessary infrastructure or change application code just to achieve a modular layout.
- Another valid structured pattern is authoring modular topic files and compiling them into one root instruction file (for example, `AGENTS.md`) guarded by a drift check, which combines modular editing with guaranteed loading across runtimes that do not follow Markdown links automatically.

For larger repositories, see [the structured adoption example](../examples/structured-adoption/README.md) illustrating an active `AGENTS.md` entry point, a shared verification module, and a software-engineering module with local testing and isolation guidance. Use actual project conventions rather than imposing those filenames.

## Direct adoption

Copy [generic instructions](agent-instructions.md) into the supported project instruction surface and append [software engineering instructions](software-engineering-instructions.md) for software projects. Adapt project-specific commands and constraints as appropriate. The templates are designed to stand alone but the full specification remains authoritative. See [the single-file AGENTS.md example](../examples/AGENTS.md) and [the worked C# / .NET walkthrough](../examples/worked-walkthrough.md).

## Optional high-assurance add-ons

Default VCA templates target general software construction without forcing high-ceremony rules onto every project. During adaptive adoption, agents should evaluate which prewritten blocks from [optional high-assurance add-ons](optional-addons.md) fit the target project (cross-implementation parity, fail-closed authority testing, static/architectural boundary gates, bounded anti-whirlpool review caps, reproducible local-gate/clean-candidate receipts, multi-platform evidence tracking, and interactive/hardware/timing-sensitive checks) and ask the user for input when uncertain.

## Example requests

- “Adopt VCA in this project. Integrate its software engineering profile into our existing agent instructions and verify the changes.”
- “Evaluate whether our current instructions satisfy VCA, without modifying files.”

The first is an adoption task; the second is a read-only review. Do not confuse them. A review that assesses a specific task's execution should classify each applicable requirement identifier as met, justified exception, not applicable, unmet, or unknown [CON-EXE-1]; see the [example conformance report](../examples/conformance-report.md).
