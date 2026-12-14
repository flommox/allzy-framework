---
document_id: YY.EXEC.METRICS
revision: 1.0.0
status: NORMATIVE_SUCCESSOR_CONSTRUCTION
requirements: [YY-R07, YY-R18]
---
# Optional engineering measurement

## ME01 — Scope and measurement
Extend YY01 E05/W04. Optional, local by default, purpose-limited, no compulsory telemetry or external account. Collect only authorized aggregate values, opaque unit/attempt/cohort IDs and measurements; never raw prompts, source, personal data or secrets by default. Disclosure and retention independently authorized. Keep route, risk, workload class, scope/baseline complexity, policy, tool/model/version, host context accounting, dates/window, comparable currency/rates, acceptance definition and observation method. Unknown values remain null with reason; do not treat as zero. Distinguish forecast vs measured. Sampling, exclusions and missing/censored data disclosed. Avoid productivity surveillance and proxy optimization. Benchmarks compare equivalent tasks/criteria and controls, not anecdote or provider claims.

## ME02 — Definitions
| Metric | Measurement |
|---|---|
| Time to accepted specification | authorized intake to required spec readiness, wall-clock including review/rework; note reused spec |
| Time to verified implementation | intake to accepted unit incl wait, context, all attempts/review/integration; separate active time where measured |
| Cost per accepted unit | total attributable measured model/tool/compute/review/repair cost of cohort incl failures/abandoned attempts divided by accepted comparable units; null if denominator 0 or unknown cost, show observed partial separately |
| Context overhead | delivered content neither mandatory nor justified useful advisory divided by total delivered measured bytes or same tokenizer; include framing declared in method; report unknown |
| First-pass acceptance | accepted on first evaluated attempt / units with evaluated first attempt; not mere schema valid |
| Rework rate | units requiring corrective attempt / evaluated units; also repair time/cost |
| Requirement coverage | accepted applicable obligations / declared applicable obligations; explicit unknown applicability and incomplete coverage separately, not silently excluded |
| Regression rate | observed regressions / relevant previously accepted behaviors actually rechecked; untested population separate |
| Allocation outcomes | eligible executor class, decision evidence, attempt count, escalation reason, accepted outcome; no unmeasured superiority |
| Context fit and recall | required closure count/coverage, admitted and omitted advisory by reason, currentness/authority failures; host-use evidence separately |

## ME03 — Denominator and lineage
Use stable evaluation cohort and parent acceptance IDs; split/merge child units cannot inflate accepted denominator. Attribute costs once; retries, rejected, cancelled, failed and incomplete attempts remain in numerator/population; count incomplete/censored time separately. Deduplicate attempt IDs and exact evidence, reject inconsistent duplicates. A unit accepted on retry is not first-pass success. Report actual unknown observations and not-applicable reasons; no division by zero. Comparable totals need all required measured values and consistent unit/currency/measurement window. Report sample sizes, distributions/uncertainty, no universal speedup or cost claims. Forecast and outcome shown separately. Use evidence-binding to actual source measurements, never guessed model rates or token counts.

## ME04 — Feedback
Review measured failures and cost/time, rework and coverage before revising allocation policy; authorized versioned change with impact, no automatic promotion of memory or project rules from metrics. A lesson from observed failure is a candidate until verified correction and successful relevant retest plus authorized review. If optional measurement off, retain required acceptance evidence and minimal attempt/handoff state; no extra instrumentation obligation.
