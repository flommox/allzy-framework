# External Coding Handoff (transport-only template)

**Selected project / package / work unit:** `<project_id> / <package_id> / <work_unit_id>`  
**Task contract:** `<p07_coding_handoff_index_ref>`  
**Approved source:** `<source_snapshot_id>`, `<approved_spec_digest>`, `<approved_docset_digest>`  
**Current plan / approvals:** `<p05_package_plan_revision>`, `<gate_a_approval_id>`, `<gate_b_approval_id>`  
**Required prerequisites and tests:** `<required_prerequisite_unit_ids[]>`, `<required_test_refs[]>`.

Perform **exactly the selected Work Unit** in your own external development environment. Use the attached, already approved `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md` and relevant Yin/Yang contract slices. Do not redesign module ownership, add hidden obligations or change protected scopes. Return the actual changed file bytes/accurate hashes, manifest, revision details, implementation summary and genuine test outputs with provenance. If requirements cannot be met without changing the approved specification, issue a change request instead of inventing source authority.

**Expected return:** `P09_CODE_RETURN`, `P09_CHANGED_FILE_MANIFEST`, code files/bytes, evidence records + immutable source refs. **Do not claim tests executed unless you really executed them externally and can supply verifiable evidence.**
