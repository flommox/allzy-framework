# YY01 controlled successor — public projection

YY01 v1.0.1 replaces v1.0.0 method construction only. Exact private predecessors remain preserved, not re-applied. Historical paths below are locators in their declaring revision, not repository hyperlinks.

| v1.0.0 authoritative document | v1.0.1 successor | Decision |
|---|---|---|
| 01_Core/01_CORE_AUTHORITY.md | Core/01_UNIVERSAL_CORE.md | authority, independence, evidence boundaries retained; delegation and exact scope clarified |
| 02_Methodology/01_ADAPTIVE_LIFECYCLE.md | Methodology/02_ADAPTIVE_LIFECYCLE.md | five logical obligations, route floors, readiness vs execution, reuse, strict profiles retained; tri-state risk facts |
| 02_Methodology/02_RESPONSIBILITY_DECOMPOSITION.md | Methodology/03_RESPONSIBILITY_AND_WORK_UNITS.md | durable responsibility / dynamic work separation, dependency and lineage retained |
| 03_Contracts/01_YIN_YANG.md | Contracts/04_YIN_YANG_CONTRACTS.md | intent and technical semantics, all applicable original facets, modality and applicability retained; reuse exact native formal registry where selected |
| 03_Contracts/02_METADATA_GRAPH.md | Contracts/05_METADATA_AND_DEPENDENCY_GRAPH.md | revision locks and deterministic closure retained; separate semantic dependencies from strict completion; explicit history/alias and required groups |
| 03_Contracts/03_WORK_AND_EVIDENCE.md | Contracts/06_WORK_HANDOFF_AND_EVIDENCE_INTERFACES.md | full work/permissions/context/return/evidence semantics retained; minimal separate coordination schemas |
| 02_Methodology/03_CONTINUOUS_ENGINEERING.md | Methodology/06_CONTINUOUS_ENGINEERING.md and Contracts/06_WORK_HANDOFF_AND_EVIDENCE_INTERFACES.md | guarded change, review, evidence identity and comparable metrics retained |
| 10_Release_and_Integrity/01_COMPONENT_COMPATIBILITY.md | Compatibility/07_COMPONENT_COMPATIBILITY.md | strict native profiles and gates unchanged; targeted FWM reconciliation in YY02 |
| 10_Release_and_Integrity/02_YY02_YY03_HANDOFF.md | 10_Release_and_Integrity/01_DOWNSTREAM_HANDOFF.md | fresh handoff to both phases; don't apply predecessor twice |

The 38 predecessor decisions and 30 overlapping refinements remain preserved in the private lineage; the original 14 full Yang facets continue through K02/K05/K06 and W01–W04.

## Machine-format migration

New coordination schemas have distinct URI identities (`urn:yy:method:schema:*:v1`) from the earlier `urn:yy:method:1.0.0:*` family. Each new format starts at schema_version 1.0.0; this is **not** a claim of wire compatibility with the earlier schema of a similar name. Old schema instances may remain historical/legacy source inputs; no new native engine is required. Do not silently cast, normalize or downgrade them. Require explicit validated projection, exact raw-source preservation and lossless normative semantics; unknown required field or inability to map -> review/stop affected import. A component using its own native format does not need to convert to this optional coordination format.

| Legacy schema | Successor exchange | Required mapping |
|---|---|---|
| authority-graph | graph-snapshot | old active IDs/revisions/hash preserved; source classes and explicit edge necessity; requires vs semantic dependencies; old history/aliases included with exact pins; ambiguous source conflict rejects |
| route-decision | route-decision | historical binary facts project only with actual evidence; missing/unknown -> UNKNOWN; stricter floor preserved; SATISFIED/REUSED/PENDING map to NEW/REUSED/UNRESOLVED; no weakening of READY predicates |
| work-unit | work-unit | carry exact baseline, route and graph digest, scope, policy and permission refs, criteria, prereq and expected output; no implicit actions or egress |
| yin-yang-contract | existing approved anchored contract and graph; native YYSCC registry when used | preserve full text, modality, applicability, Yin/Yang, negative oracles and dependencies; never replace norms with metadata alone; native import requires actual lossless adapter |
| change-request | change-record | preserve kind, old/new identity, approval and rationale, impact, old/new/retained obligation and verification refs; publication only from approved under guard |
| evidence-record | evidence-binding + full referenced result record | retain original evidence record, status, actor, method, environment/time, source/criterion, authority and result bytes; binding is index only, not status replacement |

This revision does not certify production migration of arbitrary v1.0.0 objects. It defines exact compatibility requirements and verifies synthetic successor fixtures and exact original native schemas/fixtures. YY02/YY03 implement documentary adapter contracts and validate the corresponding actual mappings. No runtime qualification.
