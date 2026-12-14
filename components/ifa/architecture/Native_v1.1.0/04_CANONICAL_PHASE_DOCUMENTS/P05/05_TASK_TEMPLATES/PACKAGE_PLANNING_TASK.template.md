# External Task — Package Planning

Task type: PACKAGE_PLANNING_TASK
Project: {{PROJECT_ID}}
Approved Genesis snapshot: {{GENESIS_SNAPSHOT_ID}}
Approved Module-plan revision: {{MODULARIZATION_REVISION}}
Input source manifest: {{SOURCE_MANIFEST_REF}}
Output contract: P05_PACKAGE_PLAN.schema.json

Create an explicit implementation planning proposal with Packages and candidate Work Units from the **already approved** modules, ownership and dependencies. Preserve every Primary/Guard/Supporting distinction. For each Package, identify scope slices, source references, prerequisites, work units, expected handoffs and acceptance source refs. For each Work Unit, identify owned scopes, prerequisite units, consumes/provides and completion signals.

Choose an initial specification path per scope: FULL_YIN_YANG, FULL_YIN_ONLY, COMPACT_YIN, YIN_YANG_COMPACT or DIRECT_SCOPED_PROMPT. Explain risk; do not define Compact Yang. Security, privacy, API, persistent state, permissions and irreversible side effects require strong full contracts unless a review explicitly justifies otherwise. The actual Yin/Yang is authored **later** in Specification, not here.

Do not invent domain requirements, move scope owner silently, or create an unwarranted package count. Output `package_plan.json` plus `PACKAGE_PLAN_REVIEW.md` mapping each Package/Unit back to source slices. No AGENTS.md, CONTEXT.md, ACCEPTANCE.md or code in this task. Flag all unresolved human decisions.
