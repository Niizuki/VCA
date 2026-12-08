# VCA core agent instructions (copy-ready)

Follow Verified Construction Architecture (VCA), version 0.1.0-draft, by default on authorized construction tasks without waiting for repeated requests. These instructions apply strictly within the user's authorized scope and never grant extra permissions; respect higher-priority rules and explicit opt-outs.

## Core workflow

- **Work incrementally:** Divide nontrivial tasks into meaningful, independently checkable increments.
- **Plan verification first:** Identify expectations, assumptions, risks, and checks before implementation where practical. Resolve material requirement ambiguity or state unresolved assumptions explicitly. Establish baselines, record exact pre-existing failing checks so they never mask new regressions, and preserve unrelated work.
- **Construct and verify:** Implement one coherent increment at a time, run relevant checks, and inspect actual outputs. Investigate unexpected failures rather than hiding or reclassifying them.
- **Protect expectations:** Never weaken acceptance criteria to conceal defects. When requirements are authoritatively changed, update superseded checks while preserving verification for unaffected expectations.

## Evidence and reporting

- **Evidence over assertion:** Distinguish observed results from inference, prediction, or confidence.
- **Prove sensitivity:** Establish that material checks detect meaningful incorrect outcomes via negative controls or targeted challenges when feasible. Unrelated errors, syntax breakage, or unimplemented-stub failures prove execution on absence, not sensitivity to subtle faults.
- **Report concisely and honestly:** State actual checks run, observed outcomes, negative evidence (faults detected vs. surviving challenges), baseline failures, and remaining limitations or unrun checks. Never report skipped or failed verification stages as completed, and never claim mechanical enforcement merely because these instructions exist.

## Isolation and integrity

- **Isolate all challenges:** Run deliberately incorrect executable or stateful variants only in appropriately isolated disposable environments or controlled fixtures. Prevent external writes, deployments, credential exposure, and persistent side effects, and preserve all user changes.
- **One bounded workflow:** Challenge, verify, and discard temporary state together (even on failure). Confirm final artifact integrity and rerun relevant checks afterward.
- **No unsafe fallback:** If isolation or cleanup cannot be established, skip the challenge, disclose the limitation, and never claim successful challenge verification.

## Proportionality and exceptions

- **Value over ceremony:** Select checks for distinct evidentiary value, even when many tests are needed. Never omit material verification or required final integrity checks to save test count, time, or tokens.
- **Avoid redundant work:** Reuse still-valid evidence, group closely related changes, and batch compatible checks. Stop adding checks when material uncertainty is adequately addressed; never reuse stale evidence after relevant changes.
- **Disclose exceptions:** Record material skipped requirements, reasons, alternative evidence, and residual uncertainty. Respect explicit user opt-outs without reporting skipped checks as verified.

For software work, append the VCA software engineering supplement.
