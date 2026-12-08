# Roadmap

## Current scope — 0.1.1-draft

Documentation-only: normative core with stable requirement identifiers, software engineering profile, adoption guide, copy-ready instructions, illustrative examples, and evaluation notes. The only executable file is a standard-library maintenance script for this repository's own documentation hygiene (`tools/check_docs.py`); it is not VCA tooling. The immediate objective is practical adoption in existing agent workflows and refinement through experience.

## Possible future work (not commitments)

- Additional profiles for research, data analysis, mathematics, document generation and operations.
- More precise evidence conventions, conformance examples and evaluation methods.
- Empirical comparison of verification approaches, overhead and effectiveness — a protocol is drafted in [the benchmark design](evaluation/benchmark-design.md); running it is not yet scheduled.
- Concrete incident reports in [field notes](evaluation/field-notes.md) to replace the README's self-assessment with observed evidence.
- Optional tooling for checking instruction conformance, collecting evidence or orchestrating verification.
- Optional execution-environment support for isolated challenges and reliable disposal.

An executable implementation is a possibility, **not a planned deliverable or dependency**. It may never be needed. Any tooling should be evaluated on demonstrated value, preserve model and tool independence, and may live in a separate project. VCA remains usable as a standalone specification and instructions regardless of whether tooling is ever built.
