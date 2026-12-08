# Proportionality and exceptions

Status: normative.

**EXC-PRO-1 — Proportionate effort.** Verification effort MUST be proportionate. Consider impact, uncertainty, reversibility, complexity, likelihood of regression, distinct behavioral expectations and the available safe mechanisms.

- Trivial editorial changes may need only a diff and relevant formatting checks.
- Ordinary behavior changes generally warrant incremental tests and targeted effectiveness checks.
- High-impact or irreversible changes warrant stronger independent evidence, appropriate isolation, and human review or approval where required.

## Select verification for evidentiary value

**EXC-SEL-1 — Evidentiary value, not volume.** Agents MUST select checks for the distinct evidence they provide about the requested outcome, not for the number of tests, lifecycle stages or tool calls completed. Proportionality concerns the relevance and strength of evidence, not minimizing test count, execution time or token consumption. Agents MUST perform meaningful verification sufficient to address the material risks and acceptance criteria, even when this requires numerous tests or extensive verification. Distinct behaviors, boundaries, failure modes and regression risks may warrant separate checks.

- **EXC-SEL-2 — Reuse valid evidence only.** Reuse existing tests, baseline results and negative evidence when they cover the same relevant behavior and remain valid for the current state. Do not repeat equivalent checks merely to satisfy a ritual or checklist. Evidence invalidated by a change MUST NOT be reused as current evidence.
- **EXC-SEL-3 — Coherent batching.** Group closely related changes into a coherent increment and batch compatible checks when this preserves meaningful feedback and the ability to diagnose failures. Do not defer all verification until the end of nontrivial work.
- **EXC-SEL-4 — Focused and broader checks.** Prefer focused checks during construction; use broader integration or regression checks at appropriate boundaries according to cross-component risk. Required final-state and post-challenge integrity checks MUST still be performed or explicitly accounted for under an allowed exception.
- **EXC-SEL-5 — Stopping rule.** Stop expanding verification when material expectations and risks are adequately addressed and additional checks would provide no meaningful evidence. Avoid speculative testing of unrelated behavior, duplicated assertions and exhaustive permutations without a risk-based reason.

**EXC-SEL-6 — No silent minimization.** Agents MUST NOT use proportionality to silently omit material verification, substitute a weaker check without acknowledging its limitations, or declare untested behavior correct. Time or token savings MUST NOT be used to classify meaningful verification as redundant or to lower the required assurance. Actual resource limits that prevent verification MUST be reported as limitations under the exception rules, not as evidence of sufficiency. Decisions to omit genuinely redundant checks do not require individual exception reports; material gaps do.

## Exceptions

**EXC-JUS-1 — Justified exceptions.** Exceptions MAY be appropriate for exploratory work, unavailable tooling, nondeterministic checks, actual resource constraints that prevent execution, or unsafe challenges. Convenience alone is not a justification for silently skipping material checks. Where an applicable requirement cannot be met, record the affected requirement, reason, residual uncertainty and any alternative evidence.

**EXC-OPT-1 — User opt-outs.** An explicit user opt-out MUST be respected within applicable constraints and documented where it affects verification claims. An opt-out does not turn unverified work into verified work.

VCA does not require exhaustive mutation testing, arbitrary coverage targets, a particular number of tests, or an identical workflow for every increment. It does not require agents to install tools, access external services, or change permissions without authorization.
