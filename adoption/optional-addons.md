# VCA optional high-assurance add-ons (copy-ready)

Optional, opt-in instruction blocks for projects with stricter assurance, architectural, or multi-implementation requirements (CC0 1.0 Public Domain). Default VCA (`agent-instructions.md` + `software-engineering-instructions.md`) covers general software work without requiring these blocks — cherry-pick only the sections your project needs so ordinary projects do not pay unnecessary token overhead.

## 1. Cross-implementation or independent-oracle parity

- Verify shared behavioral contracts across independent implementations or against an independent neutral oracle using shared machine-readable schemas, fixtures, or cross-process seams.
- Keep independent implementations decoupled from each other's internals and treat cross-implementation disagreements as specification or implementation evidence to resolve explicitly.

## 2. Fail-closed authority and boundary testing

- Test both accepted and refused cases at every authority, trust, capability, or validation boundary; unknown actors, capabilities, shapes, or operations must fail closed before side effects.
- Represent expected denials and validation outcomes as explicit typed values or structured error results rather than silent fallbacks or unhandled control-flow exceptions.

## 3. Static and architectural boundary gates

- Enforce warnings-as-errors and strict static/nullable analysis across production and test targets; fix warnings at the source or document narrow, justified suppressions locally.
- Where module layering or dependency direction is an architectural invariant, enforce acyclic dependency graphs and forbidden-reference boundaries with deterministic build or project-graph checks.

## 4. Bounded review and anti-whirlpool caps

- Separate normal blocking-only PR reviews (correctness, security, and executable tests) from formal specification ratification; never trigger infinite review-and-reword cycles over non-blocking style or wording remarks.
- Cap fresh-context milestone reviews (for example, at most one fresh-context review pass at major milestone completion); fix blocking findings with executable tests and fix trivial non-blocking remarks in-pass or record them as known limitations.
- Once a behavioral contract is clear, proceed to schemas, code, and executable tests rather than running prose-only closure loops; never add prose-regex policing or committed verifier-of-verifier scripts.

## 5. Reproducible local-gate reporting

- When automated CI is disabled, manual-only, or supplemented by local gates, record the exact verification gate invoked, operating system, and commit or revision alongside observed results so merge evidence remains reproducible.
