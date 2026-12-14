---
document_id: YY.METHOD.DECOMPOSITION
revision: 1.0.1
status: NORMATIVE_SUCCESSOR_CONSTRUCTION
---
# Responsibility decomposition and execution granularity

**D01.** Segment by actual concerns: domain intent, capabilities, crosscutting invariants, integration boundaries or other project-appropriate organization. Segmentation is not deployment architecture. Maintain a coverage map from accepted scope/intent to responsible units; shared concerns get a clear authority and consumers, not duplicate owners. A single-function utility can use one existing responsibility; no mandatory hierarchy or layers.

**D02.** A module represents durable coherent responsibility and an owner. A submodule refines it only when separate contracts, independent changes, testing, dependency boundaries or comprehension justify it. Identify stable ID, purpose, owned behavior/data, inputs/outputs, consumed/provided contracts, invariants, negative scope, verification and explicit handovers. Prefer cohesion and low coupling. Physical folder, service, package or agent size is not its identity. Split only if each new unit has a meaningful responsibility and explicit interfaces; merge if artificial boundaries create repeated context/coordination. Do not force microservices, functional programming, a backend, a UI, or a specific directory arrangement.

**D03.** Keep architecture and execution granularities distinct:

| Concept | Lifetime | Boundary |
|---|---|---|
| Segment | evolving concern map | intent/ownership coverage |
| Module/submodule | stable across model upgrades | coherent responsibility and contract |
| Work unit | specific execution attempt group | bounded changes and required evidence |
| Attempt | one authorized execution/retry | executor, exact inputs and outcome |
| Package | optional accepted group of work units | closure and integration predicate |

A model window is not a module-size requirement. A work unit should fit a human or authorized executor's capabilities with sufficient context and reliable evidence. It may be dynamically split by independent obligations or combined if dependency/ownership/risk permits; splitting must preserve total obligation coverage, shared invariants, acceptance, and write-scope constraints. A unit that only owns integration may span modules when explicitly scoped and authorized. No new implicit submodule or API solely to accommodate a smaller model.

**D04 — Boundary contract.** Separate responsibility dependency from scheduling prerequisite. `depends_on` expresses semantic consumption (interface/data/policy/etc.); `requires_completion` is a work scheduling constraint. Mutual interfaces may be designed together with locked shared contracts; cyclic completion prerequisites cannot be scheduled and require decomposition or an atomic authorized integration unit. Explicitly identify common policies, stable interface snapshots, shared resources and conflict-sensitive operations. Never infer that two units are parallel-safe from directory names or graph reachability alone; check overlapping writes, shared external resources, contracts and mergeability.

**D05 — Work-unit minimum handoff.** The work-unit envelope defined in `Schemas/work-unit.schema.json` is a portable coordination index, not a replacement for IFA WorkUnit or YYSCC native Norm/Check. It binds stable unit and revision, authority and project scope, responsible IDs, accepted route, graph snapshot digest, actual code baseline (or explicit new/no-code baseline), normative slices, acceptance refs, permitted reads/writes/resources, explicit non-goals, prerequisite IDs, and recovery notes. All artifacts are locked against exact bytes. `attempt_id` belongs to the later execution record, not normative task identity. No credentials in the envelope. If a necessary source exceeds budget, do not truncate; rescope, provide authorized slices with original provenance or use a capable executor. YY02 adds context bundle, attempt, model selection, scheduling and checkpoint mechanics while preserving this interface.

**D06 — Acceptance.** A completed unit must show coverage of its specified obligations, actual outputs/diff, relevant evidence and unresolved findings. A unit acceptance does not imply integration or release. Package-level dependencies, shared invariants and test evidence aggregate separately. A failed or cancelled attempt leaves source authority and accepted prior baselines intact; preserve safe checkpoint and reconcile actual partial writes before reuse.

## Optional profiles

Examples: single-file script, library, UI component, layered modular monolith, functional core/imperative shell, event-driven service, distributed system, data pipeline, infrastructure-as-code. These are possible project shapes, not required classes. A legacy layer hierarchy can remain as a project-defined profile with explicit dependency direction and ownership. Adopt profile constraints as norms only if authorized; otherwise informative recommendations. A profile may add gates/fields, not remove core obligations.
