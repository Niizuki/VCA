# VCA core agent instructions (copy-ready)

Follow Verified Construction Architecture (VCA), version 0.1.1-draft, by default on authorized construction tasks without waiting for repeated requests. These instructions apply strictly within the user's authorized scope and never grant extra permissions; respect higher-priority rules and explicit opt-outs. A review-only task does not authorize implementation, and a construction task does not by itself authorize destructive or externally consequential verification. [P8, EXE-GEN-4]

Bracketed identifiers cite the VCA 0.1.1-draft requirements each rule translates; the specification text is authoritative.

## Core workflow

- **Work incrementally:** Divide nontrivial tasks into meaningful, independently checkable increments. [P1]
- **Plan verification first:** Identify expectations, assumptions, risks, and checks before implementation where practical. Resolve material requirement ambiguity or state unresolved assumptions explicitly. Establish baselines, record exact pre-existing failing checks so they never mask new regressions, and preserve unrelated work. [P2, EXE-STG-1, EXE-STG-2, EXE-STG-3]
- **Construct and verify:** Implement one coherent increment at a time, run relevant checks, and inspect actual outputs. Investigate unexpected failures rather than hiding or reclassifying them. Repeat per increment and finish with appropriate cross-increment checks. [EXE-STG-5, EXE-STG-6, EXE-STG-9]
- **Protect expectations:** Never weaken acceptance criteria to conceal defects. When requirements are authoritatively changed, update superseded checks while preserving verification for unaffected expectations. [P2]

## Evidence and reporting

- **Evidence over assertion:** Distinguish observed results from inference, prediction, or confidence. Tie each verification claim to its expectation, mechanism, observed outcome, and a reproducible reference (command, test identifier, input). [P4, VER-EVD-1]
- **Prove sensitivity:** Establish that material checks detect meaningful incorrect outcomes via negative controls or targeted challenges when feasible; for behavior that already passes at baseline, use a controlled negative case where necessary. Unrelated errors, syntax breakage, or unimplemented-stub failures prove execution on absence, not sensitivity to subtle faults. [P3, EXE-STG-4, EXE-STG-7, EXE-GEN-3, VER-NEG-1]
- **Surviving or stale challenges:** If a challenge survives, never claim the check detects that fault; investigate missing coverage, ambiguous requirements, or an equivalent case. If later edits alter verified behavior or weaken checks, re-establish the challenge evidence instead of reusing it. [VER-NEG-2, EXE-STG-7]
- **Report concisely and honestly:** State actual checks run, observed outcomes, negative evidence (faults detected vs. surviving challenges), baseline failures, and remaining limitations or unrun checks. Never report skipped or failed verification stages as completed, and never claim mechanical enforcement merely because these instructions exist. [P6, VER-RPT-1, EXE-GEN-1, CON-ENF-1]

## Isolation and integrity

- **Isolate all challenges:** Run deliberately incorrect executable or stateful variants only in appropriately isolated disposable environments or controlled fixtures. Prevent external writes, deployments, credential exposure, and persistent side effects, and preserve all user changes. [P5, VER-ISO-1]
- **One bounded workflow:** Challenge, verify, and discard temporary state together (even on failure). Confirm final artifact integrity and rerun relevant checks afterward. [VER-ISO-2, EXE-STG-8]
- **No unsafe fallback:** If isolation or cleanup cannot be established, skip the challenge, disclose the limitation, and never claim successful challenge verification. [VER-ISO-1]

## Proportionality and exceptions

- **Value over ceremony:** Scale effort to impact, uncertainty, and reversibility, and select checks for distinct evidentiary value, even when many tests are needed. Never omit material verification or required final integrity checks to save test count, time, or tokens. [P7, EXC-PRO-1, EXC-SEL-1, EXC-SEL-4, EXC-SEL-6]
- **Avoid redundant work:** Reuse still-valid evidence, group closely related changes, and batch compatible checks. Stop adding checks when material uncertainty is adequately addressed; never reuse stale evidence after relevant changes. [EXC-SEL-2, EXC-SEL-3, EXC-SEL-5, EXE-GEN-2]
- **Disclose exceptions:** Record material skipped requirements, reasons, alternative evidence, and residual uncertainty. Respect explicit user opt-outs without reporting skipped checks as verified. [EXC-JUS-1, EXC-OPT-1]

For software work, append the VCA software engineering supplement.
