# Legacy frontmatter and graph compatibility

Legacy field semantics survive, with explicit projection rules. Preserve raw bytes before migration; mappings are derived records and require actual authority/identity checks. Optional fields need not be invented. Unknown historical fields are retained in raw source or a namespaced extension; no silent drop or default of normative content.

| Legacy source fields | Successor representation |
|---|---|
| `id`, `version`, `title`, `document_type`, `document_role`, `status`, `created`, `updated` | stable exact ID; independent revision; title/kind/class/active only after verified mapping; preserve original dates/type/role in `legacy:*` extension |
| `layer`, `module_id`, `submodule_id`, `scope_type`, `work_type` | project profile metadata and responsibility/scope references; no mandatory layer hierarchy |
| `parent`, `children` | one canonical `contains` responsibility edge or document navigation `references`; verify mirrored values, no false owner |
| `paired_yin`, `paired_yang`, `paired_with`, `related_yin`, `related_yang` | explicit `yin_to_yang` only if intent/obligation binding is actually authorized; otherwise `related`/`references`; distinguish document pair from normative anchor pairs |
| `depends_on`, `used_by` | consumer→required dependency with actual dependency kind and reason; derive inverse |
| `references`, `referenced_by`, `related` | `references` / `related`; derive inverse |
| `implements`, `documents`, `schemas`, `trace_map` | typed trace/description or required source dependency; graph links are not proof of implementation |
| `generated_from`, `source_block_id`, `source_document` | exact source/projection provenance; retain original Splice block identity and locator; no promoted norm from generated source |
| `supersedes`, `superseded_by`, `conflicts_with`, `aliases` | explicit authorized `supersedes`, conflict records, scoped alias map; no silent inferred successor |
| `tags`, `keywords`, `summary`, `retrieval_description`, `search_intent`, `retrieval_ready`, `retrieval_confidence`, `retrieval_priority`, `chunking_hint`, `preferred_retrieval_keys`, `excluded_from_retrieval` | optional search/index extensions and selection policy, no change to required authority closure; exclusion cannot silently hide an applicable norm |
| `uncertain_fields`, `missing_context`, `needs_human_review` | explicit gap/uncertainty/review findings; not invented confirmations |
| output language, prompt config, model/platform hints, config-first modes | separate presentation/transport profile; no normative authority, preserve selected IFA rules |
| `plan.md`, `memory.md`, `context_retrieval.md`, search logs, skills | task state, memory, retrieval evidence and instruction projections; no second source of project truth; YY02/YY04 |

Migration algorithm: identify exact current owner/source/revision; preserve raw legacy record; classify old relation by actual semantics; resolve exact pins; reject conflicts/ambiguous identity/missing required source; generate explicit projection and alias mapping; validate source/target coverage and selected native schema; revalidate affected contracts/evidence if meaning changed. YY05 performs actual source-target migration and integrity audit. No mutation here.
