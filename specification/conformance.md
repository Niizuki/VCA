# Conformance

Status: normative.

VCA conformance is scoped to a specific adoption or execution and a declared specification version and profile. It is not a certification of a model or proof of artifact correctness.

## Instruction adoption

An instruction set conforms to VCA 0.1.0-draft when it preserves the mandatory core requirements and any declared profile requirements, identifies applicable project mechanisms and exception handling, and does not conflict with VCA's authorization or integrity boundaries. Any modular instruction files MUST be referenced through mechanisms the agent actually supports, and adopted instructions MUST NOT claim mechanical enforcement. Instruction adoption is not evidence that an agent subsequently followed those instructions.

## Execution assessment

For an assessed task, record the applicable requirements and classify them as met, justified exception, not applicable, unmet, or unknown. A justified exception is permitted only where the specification allows it and the reason and residual uncertainty are disclosed. Unknown or unmet mandatory requirements MUST NOT be described as met. An unqualified execution-conformance claim requires evidence for all applicable mandatory requirements, including valid exception handling.

## Enforcement modes

VCA can be adopted through instructions today. Orchestration-level gates and environment-level enforcement are possible future adoption mechanisms; neither is required for 0.1. Instruction-only adoption MUST NOT be represented as mechanically enforced compliance.

## Review checklist

- [ ] Scope, version and profile identified.
- [ ] Expectations and meaningful increments defined.
- [ ] Relevant baseline established or limitations recorded.
- [ ] Positive and meaningful negative evidence collected where applicable.
- [ ] Challenge isolation and final integrity established where applicable.
- [ ] Verification selected for meaningful evidence, not minimized for count, time or tokens; material evidence preserved.
- [ ] Checks and tests aligned with authorized requirement changes; obsolete expectations removed or revised, new expectations verified, and still-valid coverage preserved.
- [ ] Any audit-driven check or test retirement authorized, justified by obsolescence or verified equivalent coverage, documented and regression-checked.
- [ ] Exceptions, failures and remaining uncertainty disclosed.
- [ ] Claims supported by actual evidence.

This checklist is a review aid, not a standalone substitute for the normative text.
