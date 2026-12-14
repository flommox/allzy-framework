# External Task — Segmentation

Task type: SEGMENTATION_TASK
Project: {{PROJECT_ID}}
Approved source snapshot: {{SOURCE_SNAPSHOT_ID}}
Input manifest: {{SOURCE_MANIFEST_REF}}
Output contract: P05_SEGMENTATION_PLAN.schema.json

Use the **attached, approved Genesis Master/Compact and its verified source slices** as the only Product/Human authority. Return a project tree with Topic/Category/Cross-cutting blocks, source-slice mapping, boundary notes, issue IDs and open-source coverage. Do not finalize modules, define implementation, generate Yin/Yang or code. Do not convert proposals into confirmed human decisions.

Requirements: stable unique block IDs, existing source-slice IDs, parent IDs only if the parent exists, no tree cycles. Every relevant accepted Genesis source slice must be mapped to at least one block, explicitly open, or approved as out of scope; do not silently discard it. Keep all input source bytes unmodified. If you cannot resolve source content or face a semantic contradiction, mark NEEDS_REVIEW with exact source references and ask for clarification rather than inventing content.

Output: `segmentation_plan.json` plus concise human-readable `SEGMENTATION_REVIEW.md` with coverage, unresolved issues and change summary. The external AI creates both documents; the Application merely packages this instruction and validates the result.
