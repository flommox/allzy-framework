# P06 — External Specification Repair Task (model-neutral)

**Task:** Correct only the findings supplied in the immutable `P06_REPAIR_REQUEST` and preserve every unrelated approved contract. The source authority remains the exact same P05 Plan/Genesis snapshot; this prompt is not permission to redesign the product.

## Ordered procedure
1. Verify the repair's `original_attempt_id`, new `repair_attempt_id`, `previous_report_digest`, source snapshot, scope IDs and the original returned file bytes. Report mismatch and stop if any verification fails.
2. Address each `finding_item` with its exact source and error code. In your return report, map every finding ID to a corrected document clause and test/evidence relationship. If correction requires new Human Intent, an API redesign or Module/Work Unit migration, leave it unresolved and request an upstream P05/Genesis revision rather than inventing a fix.
3. Return the corrected Markdown files and required index/trace updates, preserving original specs and IDs where their semantics do not change. Revised files receive new version/hash; never overwrite a previously approved snapshot in place.
4. If a finding cannot be fixed from the supplied authoritative sources, emit `UNRESOLVED_CONTRACT_GAP`, source references and an explicit question. Do not claim an approval, code compilation, runtime pass or completion of any other Work Unit.

## Boundary
No application code generation, no local tools/agent execution by the IFA, no guessed source/template repair, no changing the list of required acceptance tests. The IFA will import and verify the new attempt and compare against the frozen original report.
