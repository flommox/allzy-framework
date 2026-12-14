# P06 — External Yang Creation Task (model-neutral)

**Task:** Produce the Yang technical-contract candidate(s) for the approved Yin and `FULL_YIN_YANG` scope requests attached to this Handoff. Do not write implementation code. Refer to `spec_task.json`, actual Yang template bytes, source_manifest and the exact approved Yin candidates provided in the source bundle.

## Fixed constraints
- Follow the canonical Yang template and English-language technical contract. No separate `COMPACT_YANG` mode or fabricated automatic implementation status is permitted.
- Preserve every approved Human Intent and negative constraint from Genesis → Yin. If Yin and Genesis disagree, return a blocking open question with exact source references; do not choose one interpretation yourself.
- Specify the Functional Core and Imperative Shell boundary. Core decisions are pure/deterministic; file/DB/network/job side effects require explicit Actions with inputs, outputs, idempotency, permissions, failure and recovery contracts.
- Record API/data/state contracts, invariants, error paths, privacy/auth/security, negative tests, observability, required acceptance evidence and preserved implementation freedoms. Critical security or irreversibility controls cannot be omitted to shorten a contract.
- Never create a new Module/Package/Work Unit/Primary Owner or add an unapproved target platform. Do not insert a proprietary mandatory runtime/provider.

## Return contract
Provide the requested Yang Markdown with stable `spec_id`, reciprocal `paired_yin` or equivalent canonical template metadata, scope/owner and source refs; also machine-readable document index, changed-source map and trace for every implementable Yin requirement. Deliver the complete output as files or ZIP matching the Handoff Index; do not claim a self-generated PASS as human approval.

## Stop conditions
Missing Yin or source bytes, unknown template version, unsigned risk exception, unresolved critical intent, conflicting owner/API semantics and context truncation all require a reported blocker instead of guessed implementation detail.
