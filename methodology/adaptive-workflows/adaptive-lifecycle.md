---
document_id: YY.METHOD.ADAPTIVE
revision: 1.0.1
status: NORMATIVE_SUCCESSOR_CONSTRUCTION
---
# Adaptive lifecycle

## Logical obligations, not administrative phases

**M01.** Keep the five original logical stages and their outputs. They are readiness obligations, not five mandatory sequential document-production jobs. A project may combine, iterate or satisfy them by current accepted sources. Genesis is the intent/problem activity; it does not itself authorize code or freeze technical architecture. Technical design may be explored in parallel but must be reconciled before commitment. No need to regenerate an unchanged master document, segment tree or specification for a local correction.

| Logical obligation | Required input | Minimal output / exit condition |
|---|---|---|
| Genesis (`GENESIS`) | actual problem, authorized source and constraints | accepted intent/outcome, non-goals, relevant risks and unresolved decisions; master document for larger projects |
| Segmentation (`SEGMENTATION`) | accepted intent and known system context | concern/ownership coverage, boundaries and dependencies; reuse existing map for small changes |
| Modularization (`MODULARIZATION`) | responsibility map and dependencies | stable responsible unit(s), interfaces, applicable constraints and change scope; no artificial new module |
| Specification (`SPECIFICATION`) | known scope, accepted intent, applicable policies/interfaces | necessary Yin/Yang obligations, trace, negative cases where meaningful, acceptance and gap check; existing locked contracts may suffice |
| Execution (`EXECUTION`) | applicable readiness obligations and authorization | bounded change, evidence, integration/acceptance disposition, maintenance follow-up |

Obligation state: `SATISFIED_NEW`, `SATISFIED_REUSED`, `NOT_APPLICABLE` (only when no such obligation exists, with specific evidence-based reason), `UNRESOLVED`. A consolidated record can contain multiple states. For an accepted implementation all applicable obligations must be satisfied; `NOT_APPLICABLE` must never be used for missing authority, missing mandatory artifacts in a selected profile, or absent tests. Direct correction reuses known intent and responsibility instead of marking them inapplicable. Execution is never N/A for a claimed implementation; documentary-only acceptance defines its own authorized evidence and keeps runtime NOT_RUN.

Dependencies are partial order: accepted intent and responsibility must be adequate before binding specification; affected technical norms and acceptance must be locked before committed change; verification follows actual work, with earlier design checks and test planning throughout. Re-enter any obligation on impact/change. Existing accepted stages may be referenced by ID/revision/hash. No universal approval ceremony per logical stage, but applicable owner, profile and safety predicates are required. Independent review can occur before/after scoped execution according to risk. IFA's explicit stage gates are a separate stricter profile.

## Route selection (M02–M04)

**M02.** Evaluate before implementation and whenever facts change. The route is the maximum of applicable risk/uncertainty/complexity triggers, not a token budget or an arbitrary line-count. Use the same rule for humans and agents. Profiles can raise the minimum, never lower it. Unknown authority or material unresolved conflict -> `AFFECTED_SCOPE_STOP`; unknown material risk -> Full preparation (resolve before execute). Unknowns are not "no". A route is preparation depth, not permission.

| Predicate | Direct | Compact | Full |
|---|---|---|---|
| Current authority and boundary | resolved; existing accepted constraints | resolved, bounded | resolve before execution; may initially be incomplete |
| Normative behavior / shared interfaces | no change | isolated local behavior or correction of existing contract | new/changed shared interface, cross-owner invariant, material data/state or external integration |
| Security/authorization/privacy/safety/regulatory/irreversibility | no effect | no material effect; existing invariant remains | material change, high impact, unknown risk or recovery uncertainty |
| Scope/recovery | isolated and readily reversible | bounded with known dependencies and recovery | broad, multi-owner, uncertain or difficult recovery |
| Artifact depth | concise change record + existing references | combined compact spec + bounded task/evidence plan | explicit intent, responsibility map, required contracts, impact/dependencies, evidence/recovery plan |
| Verification | applicable targeted evidence (not always a code test) | positive/negative applicable behavior plus regression | full applicable obligation/interaction/regression/safety evidence, independent acceptance as required |

Decision algorithm:
1. If required authority is missing/conflicting, stop affected execution, record exact issue and scope. Continue authorized discovery/unaffected tasks.
2. Select Full when any high-risk/material cross-boundary/uncertain predicate applies: new or changed authorization, identity, security/privacy/data handling, durability/migration, public/shared API, external effects, concurrency/ordering, money/safety/compliance, material performance/reliability, hard rollback, multiple independent owners, unclear impact or a major/new architecture. A small edit can require Full. A selected strict profile can require its own full spec regardless of size.
3. Otherwise select Direct only if all affirmative conditions hold: known scope, existing accepted intent, no normative behavior/invariant/boundary change, no material risk, reversible, targeted evidence known. An apparent UI/copy fix that affects accessibility, meaning or behavioral contract is not Direct on appearance alone.
4. Otherwise select Compact for a bounded, understood, recoverable change with complete applicable local obligations; escalate to Full on discovery of material risk or missing decomposition. Changes in a security-critical existing implementation generally retain Full or the applicable existing full contract; a risk-reviewed narrow correction may reuse the full contract instead of recreating it. No loss of required tests or independent acceptance.
5. Apply profile floor and any stricter gate. A human or agent can voluntarily use more rigor. Downgrade only with documented evidence removing the trigger and no weakening of profile rules; retain original decision. An unresolved trigger is not removable by prompt instruction.

**M03 — Minimal artifacts by route.**
- Direct: authorized task, observed issue/desired non-norm-changing outcome, exact target/reference, allowed change, forbidden changes, applicable accepted contract or rule, evidence and acceptance record. No new standalone Yin/Yang document unless needed.
- Compact: concise Yin + Yang (combined or linked), existing responsibility/contract refs, affected interfaces and applicable obligations, allowed scope and expected behavior including errors, testable positive/negative criteria, recovery and handoff. Explicitly identify what is reused and what is revised.
- Full: accepted intent master/slices, scope and concern coverage, stable responsibility and interface inventory, necessary source/contract/schema/trace and verification maps, risks, change/recovery policy, dependencies, work-unit decomposition and acceptance responsibilities. Split artifacts only where maintenance, ownership or traceability warrants.
- Read-only discovery/design/audit: selected route governs documentary depth; no source mutation or code/runtime claim without separate scope. No forced implementation unit for purely advisory inquiry.

## Work orchestration

**M05.** For a new project: build the smallest coherent specification slice that enables valuable implementation, while establishing global constraints and cross-cutting contracts early enough. Avoid a "complete whole system before any code" rule. For existing projects: inspect actual current sources first, classify change versus defect, reuse accepted contracts and only revise affected portions. Do not mix unrelated scopes simply because an executor can handle them. For large work, decompose along stable responsibilities and schedule eligible work units from declared prerequisites. A work unit may cover part of one module or an explicitly authorized integration seam; it may never bypass required approval or write restrictions.

**M06 — Execution modes.** Manual, assisted, agentic, multi-agent share the same route, source locks and acceptance. A human can maintain simple inline evidence; a harness may automate retrieval/scheduling. No mandatory task manager, two-agent deployment or continuous memory. Separate diagnosis, decision, bounded implementation and factual acceptance logically; physically separate actors only where risk/policy requires. Executor can propose, not silently authorize, changed scope. If actual repository contradicts a binding source, stop affected work and present concrete source paths/claims/impact. Resolve using real authority; don't block unrelated work.

## Acceptance and economics

**M07.** Before execution, verify authorized reads/writes/egress, route, evidence obligations, source currentness, dependencies, capability and recovery. During execution, stop on drift/conflict/unsupported action, preserve progress, limit retries and re-scope or escalate. After execution, compare actual diff/outputs and relevant evidence to locked contracts, perform applicable integration/regression, record missing checks honestly. If change fails, distinguish contract gap versus implementation defect and fix correct layer. Do not close package or release from one accepted unit. No artificial blocker where authority and capability are available.

Minimize total time to accepted work, including setup, review, repair, integration and waiting. Optimize context and execution cost only under acceptance, security and quality constraints. YY02 defines model allocation, context compiler, work budget and measured escalation; YY03 defines detailed evidence composition. A model's own claim cannot satisfy a test or independent review requirement.

## Compatibility refinement for v1.0.0 route records
A `READY_FOR_PREFLIGHT` classification is **not** `READY` to execute. The work progression is proposed → scoped → ready → executing → returned → accepted, with scoped repair, suspension, cancellation and re-entry. Before ready/executing, G/S/M/Y applicable states must be satisfied or validly reused, accepted intent/authority, actual dependency and baseline knowledge, applicable acceptance criteria, risk and write/side-effect permissions resolved, and all selected profile gates current. Unknown material applicability, missing acceptance, unsafe boundary or absent authority is not readiness. `UNRESOLVED` covers historical PENDING; SATISFIED_NEW / SATISFIED_REUSED correspond to historical SATISFIED / REUSED (reuse additionally needs current applicability evidence). NOT_APPLICABLE is an explicitly authorized narrow status, never a way to omit the five logical concerns or evidence. E remains pending until actual completion evidence. For IFA WF-MIN, its native logical stages and all gates remain mandatory.
