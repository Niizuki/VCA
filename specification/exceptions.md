# Proportionality and exceptions

Status: normative.

Verification effort MUST be proportionate. Consider impact, uncertainty, reversibility, complexity, likelihood of regression, cost of checking and the available safe mechanisms.

- Trivial editorial changes may need only a diff and relevant formatting checks.
- Ordinary behavior changes generally warrant incremental tests and targeted effectiveness checks.
- High-impact or irreversible changes warrant stronger independent evidence, appropriate isolation, and human review or approval where required.

## Select verification for evidentiary value

Agents MUST select checks for the distinct evidence they provide about the requested outcome, not for the number of tests, lifecycle stages or tool calls completed. Prefer the least costly safe set of checks sufficient for the material risks and acceptance criteria. Consider execution time, token consumption, maintenance burden and the cost of a missed defect together.

- Reuse existing tests, baseline results and negative evidence when they cover the same relevant behavior and remain valid for the current state. Do not repeat equivalent checks merely to satisfy a ritual or checklist. Evidence invalidated by a change MUST NOT be reused as current evidence.
- Group closely related changes into a coherent increment and batch compatible checks when this preserves meaningful feedback and the ability to diagnose failures. Do not defer all verification until the end of nontrivial work.
- Prefer focused checks during construction; use broader integration or regression checks at appropriate boundaries according to cross-component risk. Required final-state and post-challenge integrity checks MUST still be performed or explicitly accounted for under an allowed exception.
- Stop expanding verification when material expectations and risks are adequately addressed and additional checks would provide no meaningful evidence. Avoid speculative testing of unrelated behavior, duplicated assertions and exhaustive permutations without a risk-based reason.

Agents MUST NOT use proportionality to silently omit material verification, substitute a weaker check without acknowledging its limitations, or declare untested behavior correct. A cheap check is preferable only when it provides sufficient evidence; additional time and tokens are justified when they materially reduce uncertainty. Decisions to omit genuinely redundant checks do not require individual exception reports; material gaps do.

## Exceptions

Exceptions MAY be appropriate for exploratory work, unavailable tooling, nondeterministic checks, prohibitive costs, or unsafe challenges. Convenience alone is not a justification for silently skipping material checks. Where an applicable requirement cannot be met, record the affected requirement, reason, residual uncertainty and any alternative evidence.

An explicit user opt-out MUST be respected within applicable constraints and documented where it affects verification claims. An opt-out does not turn unverified work into verified work.

VCA does not require exhaustive mutation testing, arbitrary coverage targets, a particular number of tests, or an identical workflow for every increment. It does not require agents to install tools, access external services, or change permissions without authorization.
