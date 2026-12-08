# VCA — Verified Construction Architecture

**Version 0.1.1-draft · Open specification · Model-agnostic**

VCA is a specification for disciplined, evidence-driven construction by autonomous and assisted agents. Its central principle is that an agent should establish not only whether a result passes verification, but also whether that verification can detect meaningful errors.

VCA makes good engineering practice the default, with transparent, proportionate exceptions. It does not claim that a verified result is necessarily correct. It makes the grounds for confidence explicit, challengeable and auditable.

## Adopt VCA in your project

This repository is designed to be handed to an agent with the intent of adopting VCA. If a user supplies this repository to an agent **for adoption**, the expected deliverable is a working integration into the target project's agent instructions, not merely a summary of VCA or a proposal for later integration.

For an authorized adoption task, the agent should read the specification, inspect the target project's existing instructions and verification tools, and directly implement the instruction changes within the authorized scope. Adoption does not require installing a framework or modifying application code. If the user only requests a review, explanation or evaluation, do not modify anything. Reading or encountering this repository does not by itself grant authorization to write files or execute commands. Follow applicable higher-priority instructions and permissions. See [the adoption guide](adoption/README.md).

Prefer structured adoption when the target repository supports it: organize VCA into dedicated, discoverable instruction modules by concern or scope, referenced from the active agent entry point. Preserve the existing instruction hierarchy and avoid duplication. A single supported instruction file is a valid fallback for smaller repositories or agents without modular instruction support. See the [structured adoption guidance](adoption/README.md#structured-adoption).

Supported paths:

- **Direct adoption:** copy [the generic instructions](adoption/agent-instructions.md), plus the [software engineering supplement](adoption/software-engineering-instructions.md) where applicable, into the project's supported instruction surface.
- **Adaptive adoption:** give your agent this repository and ask it to integrate VCA into the project's existing instructions, adapting them to its architecture, test commands, and constraints while preserving normative requirements.
- **Optional high-assurance add-ons:** projects with stricter parity, authority-boundary, architectural-graph, multi-platform, or anti-whirlpool needs can opt in to prewritten blocks from [optional add-ons](adoption/optional-addons.md). During adaptive adoption, an agent should evaluate which blocks fit the target repository and ask the user for input when applicability is uncertain.

Example request: “Adopt VCA in this repository. Read its specification and software engineering profile, then update our existing agent instructions and verify the resulting integration.”

## Specification

1. [Principles and terminology](specification/principles.md)
2. [Execution lifecycle](specification/execution.md)
3. [Verification and evidence](specification/verification.md)
4. [Proportionality and exceptions](specification/exceptions.md)
5. [Conformance](specification/conformance.md)
6. [Software engineering profile](profiles/software-engineering.md)

The specification is authoritative. Adoption templates are practical, non-normative translations of it; they do not supersede it. Every normative statement carries a stable identifier (`P1`–`P8`, or `<AREA>-<TOPIC>-<n>` such as `SE-EFF-4`), and the templates cite the identifiers they translate, so conformance reports can name requirements precisely and drift between specification and templates is reviewable. The software engineering profile is the first normative domain profile. Other domains are possible future work.

## Examples

- [Single-file AGENTS.md example](examples/AGENTS.md) — minimal fallback integration for a hypothetical `.NET` repository.
- [Structured adoption example](examples/structured-adoption/README.md) — modular entry point plus separate core and software-engineering instruction modules.
- [Worked walkthrough](examples/worked-walkthrough.md) — concrete C# / `.NET` increment illustrating meaningful vs. weak RED, targeted mutation in fail-closed isolation, and a concise completion report.
- [Example conformance report](examples/conformance-report.md) — execution assessment of the walkthrough task, classifying each applicable requirement identifier.

## Practical experience, costs and limitations

VCA formalizes practices that have produced very positive results in our own AI-assisted software engineering work. In our experience with these practices, we have not encountered systematic failures attributable to the approach. In VCA's own evidence terms this is an *inferred / unverified* self-assessment, not a controlled study or independent benchmark. Concrete incidents are recorded, with their evidence class, in [field notes](evaluation/field-notes.md), and a protocol for measuring VCA's effect is drafted in the [benchmark design](evaluation/benchmark-design.md).

The principal direct costs are additional execution time and token consumption from incremental checks, negative controls, and targeted mutation testing. VCA addresses this through evidence-based proportionality — selecting checks for distinct evidentiary value and avoiding redundant ceremony without sacrificing material assurance. Authorized requirement changes and guarded audit-based test retirement are handled explicitly in the [software engineering profile](profiles/software-engineering.md); see [proportionality and exceptions](specification/exceptions.md) for the full normative rules. Any savings from avoided rework are context-dependent.

VCA does not guarantee correctness, absence of defects, or reliable adherence to the specification. Agents may misunderstand requirements, omit steps, produce inadequate verification, or misinterpret evidence. Even faithful execution cannot establish correctness beyond the scope and quality of the available verification. These limitations apply equally to copied and adapted agent instructions. VCA is intended to improve reliability and make the basis for confidence more explicit, not to eliminate the possibility of failure or replace appropriate independent review.

## Scope

VCA is currently documentation only. There is no runtime, dependency, agent plugin, executable enforcement mechanism or planned requirement to build one. Possible future tooling is described in [ROADMAP.md](ROADMAP.md).

The repository contains one small maintenance script, [`tools/check_docs.py`](tools/check_docs.py) (Python standard library only), which checks this repository's own links, anchors, version strings and requirement-identifier coverage, and proves its checks with a seeded-fault self-test. It is not part of VCA, does not check agents or adopted projects, and adopters do not need it:

```bash
python3 tools/check_docs.py && python3 tools/check_docs.py --self-test && git diff --check
```

See [LICENSE.md](LICENSE.md) for licensing and [CHANGELOG.md](CHANGELOG.md) for version history.
