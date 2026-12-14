# YY-E05 — Continuation, bounded attempts and instrumentation
Version 1.0.0 | Normative | YY-R08, R18

## Checkpoint contract
A checkpoint is derived in-flight state, separate from canonical truth and persistent long-term Memory. It contains selected unit and plan revision, authority/code/policy/context/instruction pins, actor and attempt ID, actual changes and their hashes, executed checks with evidence refs and actual status, accepted vs candidate facts, unresolved gaps/conflicts, remaining criteria, next operation, access required, retention policy reference, and reason for pause. It does not contain raw secret or unrestricted conversation dumps. A short task may use a transient note; persistence is optional. Do not invent expiry dates or fixed TTL; project policy defines retention, access and disposition. Expiration of a checkpoint is not deletion of source artifacts.

On resume or model switch, authenticate recipient and validate checkpoint integrity, latest current authority, actual source/code state, allowed scopes, permission/egress and validity of evidence. Compare pins; reconstruct from actual files and tests, reconcile any accepted changes, recompile current recipient-specific context, and re-run stale or unknown criteria. Checkpoint cannot override current authority or imply unfinished changes were accepted. If missing/untrusted, recover from actual sources, declare gap, and ask only for a genuinely necessary unresolved decision. If the task is complete, close checkpoint per retention policy; do not auto-promote summary into durable Memory. Preserve actual NOT_RUN states. Manual handoff requires the same meaning, not JSON or runtime.

## Change and recovery
Use active YY01 v1.0.1 change-record and evidence-binding unchanged; preserve full actual native evidence separately. New target requirements are explicit TO_BE, current code is AS_IS. Replan affected work, keep unchanged preimages, and record old/new revisions and impact. A failed operation may be retried only after scope/budget/authorization checks; preserve failed attempt facts. Stop and quarantine divergent returns. Remediation and rollback are new guarded changes, not simulated success. The method does not invent an owner blocker for delegated routine choices.

## Optional measurement
Instrument only when useful, with permission, and collect aggregates by default. Per attempt record task cohort, unit and attempt ID, actor/executor version, route, risk, workload class, time basis, observation window, input/output context measures and tokenizer or byte-count method, attempt/review/verification/tool/integration cost in explicit currency, actual accepted state, outcome and evidence provenance; unknown is null, not zero. Separate wall elapsed from active execution time, and avoid double counting concurrent elapsed time. Costs for failed/abandoned attempts included, allocate shared charges explicitly, disclose exchange-rate/time basis if converted. Estimates flagged separately and never added to observed metrics without labeling. Compare matched scope, complexity, acceptance, version, environment and window; report sample size and missingness. No centralized telemetry, cross-project data disclosure or permanent log requirement.

| Metric | Measurement |
|---|---|
| Time to Specification | approved sufficient G/S/M/Y time minus authorized intake time; include wait; report active time separately |
| Time to Verified Implementation | acceptance time minus intake time, including review/rework/integration; censor incomplete units |
| Cost per Accepted Work Unit | total attributable observed cost of all attempts and shared review/tools/integration in cohort / unique accepted units; undefined if zero or required cost inputs unknown |
| Context Overhead | justified mandatory/useful advisory content vs rendered bytes or comparable measured tokens; report wrappers, dropped advisory and count method; never compare unlike tokenizers as exact |
| First-Pass Acceptance | initially accepted units / all eligible initially returned units; report incomplete/abandoned separately |
| Rework Rate | returned units needing correction / returned units, with time and cost |
| Requirement Coverage | applicable mandatory obligations supported by valid current evidence / applicable mandatory obligations; unknown applicability and excluded separate |
| Regression Rate | observed regressions / previously accepted applicable behaviors actually rechecked; untested population separate |

A budget decision reserves required verification and integration before additional dispatch. If no comparable observed cost exists, record a qualified conservative selection or labeled estimate; do not assert superiority. The example cost oracle checks arithmetic on synthetic observations only. No claims of actual lower development time, hallucination rate or cost reduction.
