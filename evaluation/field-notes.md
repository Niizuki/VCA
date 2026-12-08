# Field notes

Non-normative record of concrete incidents from applying VCA. Its purpose is to turn the README's practical-experience statement — currently an *inferred / unverified* self-assessment — into observed, checkable evidence, including incidents where VCA cost more than it returned or failed to prevent a defect.

## Rules for entries

- Record real incidents only. Never invent, merge or "illustrate" an entry; illustrative material belongs in [examples](../examples/worked-walkthrough.md).
- Classify the evidence using the classes in [verification](../specification/verification.md#evidence-quality): observed positive, observed negative, challenged and restored, independent corroboration, inferred / unverified.
- Record unfavorable outcomes with the same care as favorable ones: mutants that survived despite VCA, overhead that bought nothing, instructions agents ignored.
- Redact secrets, proprietary code and personal data; a summary with a reproducible reference is better than a pasted transcript.
- State what an entry does **not** show. One incident never establishes a general effect; that needs the [benchmark design](benchmark-design.md).

## Entry template

```markdown
### <YYYY-MM-DD> — <short title>

- **Context:** domain, language/stack, agent and model if known, VCA version string, adoption form.
- **Requirement(s):** identifiers involved (for example SE-EFF-1, VER-NEG-2).
- **What happened:** the observation, with counts and commands.
- **Evidence class:** observed positive / observed negative / challenged and restored / independent corroboration / inferred.
- **Counterfactual:** what would likely have happened without the practice, and how confident that estimate is.
- **Cost:** extra time, tokens or tool calls, if measured.
- **Does not show:** limits of the conclusion.
```

## Entries

### 2026-12-08 — Requirement-ID parity check exposed template drift in this repository

- **Context:** VCA repository maintenance (documentation only), VCA `0.1.1-draft` during its preparation; agent-assisted editing session.
- **Requirement(s):** CON-ADO-1, P3 (applied to this repository's own documentation checks).
- **What happened:** After requirement identifiers were added and the copy-ready templates were made to cite them, `tools/check_docs.py` reported 62 `ID-PARITY` findings against the structured-adoption example modules. Writing citations for those modules showed four rules that had been added to the profile and templates in earlier revisions but never carried into the example: static type-system guarantees (SE-TDD-4), behavioral vs. aesthetic UI checks (SE-SEL-2), platform honesty (SE-INT-2), and re-challenge invalidation in the core module (EXE-STG-7). Mapping the core template also showed that it never carried the re-challenge rule (EXE-STG-7) and carried VER-NEG-2 only as a reporting category, without the rule against claiming detection for a surviving challenge. The checker's `--self-test` detected all of its seeded faults in a temporary copy, so its clean result after the fix is evidence of correction rather than of a blind check.
- **Evidence class:** observed negative (the check detected real drift), then observed positive after correction.
- **Counterfactual:** the drift had persisted through six merged revisions, each of which re-synchronized other parts of the templates by hand, so manual synchronization alone was not catching it.
- **Cost:** one stdlib script, plus a short identifier in each template bullet.
- **Does not show:** anything about VCA's effect on agents' software engineering outcomes. This entry concerns this repository's documentation consistency only.
