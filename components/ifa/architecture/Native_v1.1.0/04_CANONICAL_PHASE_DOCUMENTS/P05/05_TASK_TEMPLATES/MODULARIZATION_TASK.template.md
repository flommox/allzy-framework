# External Task — Modularization

Task type: MODULARIZATION_TASK
Project: {{PROJECT_ID}}
Approved Genesis snapshot: {{GENESIS_SNAPSHOT_ID}}
Approved Segmentation revision: {{SEGMENTATION_REVISION}}
Input source manifest: {{SOURCE_MANIFEST_REF}}
Output contract: P05_MODULARIZATION_PLAN.schema.json

Transform the accepted Segmentation blocks into clear Modules and Submodules, preserving original Human/Product intent and all source references. Give each normative scope one primary owner; list secondary consumers and guards separately. State module responsibilities, excluded scope, input/output contract references, dependencies, risks, open questions and acceptance references. Do not assign a technology stack without a source-backed decision. Do not introduce new product functionality or additional target platforms.

Required: stable module/submodule IDs, explicit `source_block_ids`, resolvable parent module IDs, acyclic `depends_on` graph, no hidden duplicate primary owners, full source coverage with open/out-of-scope exceptions reviewed. Any attempted architecture change must be presented as a proposal requiring human approval.

Output: `modularization_plan.json` and `MODULARIZATION_REVIEW.md` (ownership matrix, dependency issues, coverage gaps, proposed changes). No Yin/Yang or code should be created in this task.
