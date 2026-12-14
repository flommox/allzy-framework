---
document_id: YY.METHOD.CONTINUOUS
revision: 1.0.1
status: NORMATIVE_SUCCESSOR_CONSTRUCTION
---
# Continuous engineering and measurement (YY-R18, method-level)

## Change transactions (E01–E04)

**E01.** Start with repository-aware factual diagnosis (or actual current source if no repository). Classify observed defect, proposed behavior/contract change, documentation-only correction, state/handoff defect, or unrelated work. If implementation violates an approved contract, correct implementation under the same spec lock and a new code snapshot. If intent or contract is wrong/incomplete, revise the authorized norm before committed implementation. If Yin/Yang conflict, resolve affected norm scope first. State/memory repair must not silently revise project truth. A trivial non-semantic correction can use Direct route; still record target and evidence.

**E02.** For norm/scope changes, create a versioned change record: source/contract pins, expected old baseline, actual change rationale, authority/decision, affected graph closure, retained and new obligations, allowed scope, required revalidation and recovery. State progression `DRAFT -> SUBMITTED -> APPROVED|REJECTED|NEEDS_CLARIFICATION -> PUBLISHED` (publish only from approved). Approval requires real delegated authority; `PUBLISHED` requires exact successor baseline, verified mapping and new current pointer under expected-old guard. No silent rewrite, no fake signature or retroactive approval. For implementation-only change retain spec baseline; require current code baseline guard and new actual result evidence. This generic transaction is a coordination record; YYSCC native change-request/baseline-lock remain binding if selected.

**E03.** Determine impact using G06 plus actual source inspection; lock applicable sources and code, reselect route, prepare/reuse only required slices, perform scoped implementation. Check stale baseline before writes and before acceptance; if actual head differs, stop affected scope, re-evaluate/rebase and generate new attempt. Preserve previous accepted bytes and findings, use explicit migration/rollback/compensation where applicable. Independent changes can continue if they do not depend on affected closure. Merge with expected preimage or exact compatible postimage; repeated identical authorized application is a no-op, conflicting payload rejected. Replay success is not test success. A changed interface requires consumer/integration checks even when patch itself is small.

**E04.** Evidence binding includes spec/contract/source revision/digest, code/result snapshot, applicable policy/scope, verifier/profile/method/version, actual evidence artifact and trust. Changes to any required input invalidate current use of old evidence unless the exact relevant key remains identical and the chosen profile explicitly permits reuse. Re-run affected tests/review, assess regression and cross-unit integration. A typo in source may preserve normative semantics but still needs a new source lock; an unchanged spec does not preserve old code evidence for changed code. Keep prior accepted and failed evidence separately. A failure is an actual finding; `NOT_RUN` means no performed test, `INCONCLUSIVE` means performed but insufficient evidence. YY03 maps native statuses without collapsing distinctions.

## Measurement (E05)

Metrics are optional, local by default, purpose-limited and aggregated with explicit population, units, measurement window, route/risk mix, attempt/rework boundaries and missing-data status. No collection of prompts, code, secret material or individual surveillance is required. Evaluate the method and execution choices against like-for-like acceptance criteria, risk and project scope; avoid optimizing a proxy.

| Metric | Definition / denominator |
|---|---|
| Time to accepted specification | elapsed wall time from authorized intake to required spec readiness, including review/rework; note reused spec |
| Time to verified implementation | elapsed wall time from authorized intake to accepted unit, including context/setup, wait, review, integration and repair; report percentiles/sample count |
| Cost per accepted work unit | total attributable model/tool/compute/rework/review cost across attempts / accepted units; include failed/cancelled cost in cohort, no division by zero |
| Context overhead | non-required delivered input bytes or measured tokens / total delivered input; define required context and tokenizer/estimator, report unknowns |
| First-pass acceptance | accepted on first attempt / units with evaluated first attempt; not simply compiler success |
| Rework rate | units requiring corrective attempt / evaluated units; also repair time/cost |
| Requirement coverage | accepted applicable obligations / declared applicable obligations; explicit unknown/missing not removed from denominator |
| Regression rate | observed regressions / evaluated relevant changes (or defined tested population); not zero when tests NOT_RUN |

Use distributions and confidence/limitations for comparisons; don't promise universal gains or assume small-model equivalence. Stop/re-scope/escalate if cumulative expected cost or risk of repeated repair exceeds a more capable route; never buy apparent low cost by dropping required evidence. YY02 owns specific executor capability, budget, retry and context-selection contracts and telemetry-free collection design.
