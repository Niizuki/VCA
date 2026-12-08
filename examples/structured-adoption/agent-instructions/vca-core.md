# VCA core verification rules (project module)

Illustrative module adapted to the repository's shared verification conventions (VCA `0.1.0-draft`).

- **Incremental work:** Split nontrivial changes into coherent, independently checkable increments. Define expectations, risks, and checks before implementation where practical; establish baseline results first.
- **Evidence over assertion:** Distinguish observed tool outputs from inference. Never weaken acceptance criteria to conceal defects.
- **Prove sensitivity:** Verify that material checks detect meaningful faults via negative controls or challenges. Compile errors, unrelated failures, or unimplemented-stub failures do not establish behavioral sensitivity.
- **Strict challenge isolation:** Execute deliberately incorrect code or stateful variants only in disposable isolated environments or controlled fixtures — never mutate the active working tree as a fallback. Discard challenge state even on failure, confirm final integrity, and rerun checks afterward. If isolation is unavailable, skip the challenge and report the limitation.
- **Evidence-based proportionality:** Select checks for distinct evidentiary value, even when many tests are needed. Reuse valid evidence and batch compatible checks; never skip material checks or final integrity verification to save test count, time, or tokens.
- **Honest reporting:** Record material exceptions (reason, alternative evidence, residual risk) and pre-existing baseline failures. Respect explicit user opt-outs without reporting skipped checks as verified.
