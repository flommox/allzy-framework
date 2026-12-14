# P06 — Combined External Specification Task (model-neutral)

**Task:** Use this only where a **P05-approved** `scope_mode` allows a combined Yin/Yang document or a complete pair in a single external agent run. The canonical task record `spec_task.json` and actual original template bytes define the requested output, not this generic instruction alone.

## Constraints
- For `FULL_YIN_YANG`: create distinct complete Yin and Yang specifications with reciprocal pairing metadata and source-to-Yin-to-Yang trace.
- For `YIN_YANG_COMPACT`: create one combined canonical compact document in the approved low-risk scope. Do not create an independent `COMPACT_YANG`.
- For `FULL_YIN_ONLY` or `COMPACT_YIN`: only the authorized Yin format may be emitted. For `DIRECT_SCOPED_PROMPT`, do not represent the result as approved full Yin/Yang contracts.
- Match Genesis and approved P05 module/package boundaries, module owner and platform target set. Do not invent human requirements, modify approvals or silently make implicit tradeoffs.
- Yin uses the configured human language; Yang technical prose is English. Technical IDs remain English. Every source-specific rule has a trace pointer.
- Define external side effects as Shell actions and pure decisions as Core; include security negatives when required by the scope. Missing/rejected constraints are explicit Findings.

## Return and review
Return all expected Markdown, the document index and trace map with actual original bytes and stable IDs. An external self-review is optional *evidence only* and is not trusted as a Gate-A approval. The IFA must independently validate the returned files, run applicable deterministic gates and require semantic approval before P07.
