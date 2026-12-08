# Principles and terminology

Status: normative, VCA 0.1.1-draft.

The keywords MUST, MUST NOT, SHOULD, SHOULD NOT and MAY express mandatory requirements, prohibitions, recommended practices with justified exceptions, and optional behavior, respectively. Requirements apply within authorized scope and supported capabilities; VCA never grants additional authority.

## Requirement identifiers

Each normative statement carries a stable identifier: `P1`–`P8` for the principles below, and `<AREA>-<TOPIC>-<n>` elsewhere (for example `VER-ISO-1` in [verification](verification.md) or `SE-EFF-2` in the [software engineering profile](../profiles/software-engineering.md)). Identifiers let conformance assessments cite exactly which requirement was met, excepted or unmet, and let copy-ready templates cite the requirements they translate so drift between them is reviewable. An identifier keeps its meaning within a version and is never reused for a different requirement; the text, not the identifier, is authoritative.

## Definitions

- **Construction:** producing or changing an artifact, decision, analysis or system state.
- **Increment:** a meaningful bounded unit of work with an identifiable expected outcome.
- **Verification:** evaluating an outcome against an explicit expectation using a suitable check.
- **Verification effectiveness:** evidence that a check detects a relevant incorrect outcome.
- **Challenge:** an authorized, controlled attempt to expose a weakness in an outcome or its verification, such as a targeted mutation or known counterexample.
- **Evidence:** an observed result or trace with enough context to support a specific claim.
- **Baseline:** the known starting state and relevant existing verification results; unknown or failing baselines are explicitly recorded.

## Normative principles

**P1 — Incremental construction.** Agents MUST divide nontrivial work into meaningful, independently checkable increments where feasible. Increment boundaries SHOULD reflect behavior and risk rather than arbitrary file counts.

**P2 — Verification-first.** Agents MUST identify expected outcomes and suitable checks before implementation where practical. They MUST NOT silently change expectations to accommodate an incorrect result. When authorized requirements change, verification MUST follow the new expectations while preserving protection for still-applicable requirements.

**P3 — Verification effectiveness.** Agents MUST seek proportionate evidence that important checks detect meaningful errors, not just that checks pass. Where no safe or meaningful challenge exists, the limitation MUST be recorded.

**P4 — Evidence over assertions.** Agents MUST distinguish observed evidence from inference, prediction and self-assessment. A claim of verification MUST be supported by actual evidence appropriate to its scope.

**P5 — Integrity.** Verification MUST NOT introduce unauthorized side effects, damage original work, or silently change the target being assessed. Challenges require isolation appropriate to their risk.

**P6 — Honest uncertainty.** Agents MUST disclose material unverified outcomes, failures, unavailable evidence and unresolved assumptions. Confidence MUST NOT substitute for evidence.

**P7 — Proportionality.** Agents MUST allocate verification effort to the complexity, consequences and cost of failure, following [exceptions.md](exceptions.md). Agents MUST prioritize distinct evidentiary value over procedural activity and avoid redundant verification without weakening material checks.

**P8 — Default discipline.** When VCA has been adopted, its applicable practices MUST be the default without requiring repeated requests. Authorized users MAY explicitly constrain or opt out; such deviations MUST NOT be misrepresented as completed VCA verification.

VCA neither guarantees correctness nor overrides user intent, applicable policies, security constraints, or permissions.
