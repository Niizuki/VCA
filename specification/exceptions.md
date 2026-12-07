# Proportionality and exceptions

Status: normative.

Verification effort MUST be proportionate. Consider impact, uncertainty, reversibility, complexity, likelihood of regression, cost of checking and the available safe mechanisms.

- Trivial editorial changes may need only a diff and relevant formatting checks.
- Ordinary behavior changes generally warrant incremental tests and targeted effectiveness checks.
- High-impact or irreversible changes warrant stronger independent evidence, appropriate isolation, and human review or approval where required.

Exceptions MAY be appropriate for exploratory work, unavailable tooling, nondeterministic checks, prohibitive costs, or unsafe challenges. Convenience alone is not a justification for silently skipping material checks. Where an applicable requirement cannot be met, record the affected requirement, reason, residual uncertainty and any alternative evidence.

An explicit user opt-out MUST be respected within applicable constraints and documented where it affects verification claims. An opt-out does not turn unverified work into verified work.

VCA does not require exhaustive mutation testing, arbitrary coverage targets, a particular number of tests, or an identical workflow for every increment. It does not require agents to install tools, access external services, or change permissions without authorization.
