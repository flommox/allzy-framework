---
document_id: YY.YYSCC.NATIVE_BRIDGE
revision: 1.0.0
scope: YY-R12
native_version: 1.0.0
---
# YYSCC native conformance bridge

## Authority and boundary
The P00–P12 original archives and the P12 scoped decisions define native YYSCC; clean export witnesses are byte-checked against original phases. No new checker, mandatory runtime, architecture pattern, language, tool, provider or cloud. Checker operates after code/config exists against fixed Yin/Yang revision; it verifies, reports, diagnoses and prepares repair handoffs, never writes implementation/specification to make it pass. Optional runner executes only explicitly authorized isolated scoped tests under P06/P11. A base project may choose ordinary verifiers/humans instead; native conformance can only be claimed with native requirements. Common YY03 status does not issue native P04 verdict, P08 qualification or P12 release status.

## Phase responsibilities (original phases preserved)
| Phase | Native contract scope / YY03 seam |
|---|---|
| P00 | Original authority, independent boundary, requirements, contract anchor and gate/evidence vocabulary; exact P00 hash in phase register; no mandatory foreign infrastructure. |
| P01 | Product master and ownership, human/agent neutral, adaptive Yang pattern, separate check/diagnose/implement. |
| P02 | Typed registry, source inventory, Yin/Yang pairing, applicability AST, facet/test/error declarations, versioned schema and baseline lock/change. |
| P03 | Inventory closure, trace/coverage, applicability decisions, capability map, required method and oracle; unresolved scope/capability cannot pass. |
| P04 | Preflight, five digest locks, decision policy, dependency execution and aggregation; strict applicable criterion completeness, qualified evidence; no default PASS from zero/unknown inventory. |
| P05 | Static/formal analyzers, API/schema/control-flow and source locations; candidate outcomes with proof limits, unsupported/unknown distinguished. |
| P06 | Runtime test definitions/plans/actual authorized runs, assertions, capabilities, isolation, side-effect and cleanup evidence; NOT_RUN/ERROR distinct. |
| P07 | Semantic and cross-contract verification, interface/state assumptions, findings and required independent review; AI findings advisory unless actually qualified. |
| P08 | Evidence record/qualification, trust policy, attestation, freshness/revocation, test inventory seal, reproducibility and detached audit package; integrity distinct from authority. |
| P09 | Finding/repair/triage/recheck/regression and authorized spec change; no checker mutation, retain failures and scoped recheck versus full release verification. |
| P10 | CLI, adapters, export/rendering, foreign evidence, CI policy and machine-readable verdict; transport success is not conformance. |
| P11 | Untrusted source/security boundary, leases, sandbox/resource controls, authorization and network exception, retention/recovery/headless; no implied runtime or unsafe fallback. |
| P12 | Original source closure, requirement audit/finality and precise CLI exit-code scope; documentary freeze only, no product test or release inference. |

## Baseline and canonicalization
Retain native P02 registry with stable typed IDs and P00 anchor schema, original source byte digests, exact manifest/inventory, authority/trust and revision scope. Native baseline-lock outer `lock_digest` is SHA-256(RFC8785-JCS(payload)); declared `sha256:` representation and canonicalization identifier preserved, not hash of entire wrapper, not arbitrary JSON reserialization. Source byte hashes are computed on actual original bytes, not canonicalized text. P04/P08 bind five native digests (spec, code, policy, tool, environment); verify actual commit/product snapshot, scope, all relevant digests and evidence authenticity at acceptance. A generic YY01 pin is not a native lock. JCS production implementation must conform to RFC8785 including Unicode sorting/number rules and input validity, no duplicate JSON keys or unsupported values. Included reference test only canonicalizes the original simple ASCII/string-only synthetic example (no general JCS implementation or qualification). Old lock/report remains immutable; any changed relevant input, policy, environment or trust requires new qualified binding/recheck, not overwritten old digest. Owner-approved source change requires new published snapshot; pending change cannot affect current normative state.

## Applicability and verification profile
Use native P02/P03 declarative typed bounded AST: literal/equal/in/not/and/or; no code execution or network. Three-valued semantics true/false/unknown (Kleene truth tables), unknown never defaults false. `OUT_OF_SCOPE` only when authorized frozen scope predicate evaluates false against complete trusted context. Otherwise unresolved blocks required acceptance. Facet N/A is not contract N/A. Check every declared applicable required method and oracle and explicit positive/negative cases; a missing capability, incomplete inventory, missing code/test or unformalized obligation becomes unresolved/spec gap, not optional. Preserve native status fields, actual proof assumptions and coverage trace, require independent review if mandated. No artificial FCIS/DTO pattern, module architecture or engine.

## Evidence and gate
P05/P06/P07 outputs are candidate claims. Native P08 independently qualifies identity, actual verifier/actor/tool/environment, trust policy, evidence type/attestation, claim/criterion, lock and actual run/inventory coverage, freshness, revocation and cleanup. Actual run evidence is separate from planned definition. Hash equality or parsed JUnit/SARIF is integrity/format only; trust and authorization are separate. P04 gate requires complete applicable criterion inventory and native required evidence, no unknown/NOT_RUN/error/fail/stale; a permitted native N/A has explicit proved applicability. Native release scope cannot be relaxed by custom diagnostic route, generic document acceptance or model self-claim. Retain all native fields in source payload; generic observation references exact native report/qualification. Actual release requires native gate and separate authorized project acceptance plus integration/release requirements. 
