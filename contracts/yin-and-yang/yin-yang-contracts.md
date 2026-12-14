---
document_id: YY.CONTRACTS.YINYANG
revision: 1.0.1
status: NORMATIVE_SUCCESSOR_CONSTRUCTION
---
# Architecture-neutral Yin/Yang contracts

## Semantic contract (K01–K05)

Yin captures human/product/domain intent, value, actors, observable outcomes, applicable constraints and prohibited outcomes. Yang expresses the technical obligations that realize it: externally or internally observable behavior, interfaces, state/data, invariants, failure and verification conditions as applicable. They are complementary logical views, not two mandatory files, two source authorities, or a particular programming pattern. Use one combined document, separate documents or an approved existing artifact with explicit anchors; reference rather than duplicate shared rules. Do not prescribe implementation details unless they are actual authorized constraints.

**K01 — Yin minimum.** Stable intent identity and separate revision; source/publisher and authority scope; meaningful intent, affected actors/context, expected and prohibited outcomes, applicable domain constraints and exclusions, and clear acceptance meaning. Include workflows, UI/accessibility, data meaning, authorization, privacy, integration and failure behavior where relevant. Identify unresolved decisions; a proposed intent is not approved. Human-readable language is configurable. Pure strategy/reference material not authorizing implementation may remain Yin-only; when it becomes an active implementation norm, bind the required Yang coverage.

**K02 — Yang minimum.** Stable contract ID and independent revision; authority and exact source anchor; related Yin intent(s) or explicit authorized technical policy/source; modality and applicability; scope/responsible unit; normative behavior in unambiguous testable terms; expected and prohibited outcomes as applicable; verification obligations with oracle(s); relevant boundary/dependency refs. For every applicable facet below, express obligation or reference approved norm. Document non-applicability when material, not empty sections for every simple task.

| Facet | Content when applicable |
|---|---|
| Interface | inputs, outputs, types, protocol/version, pre/postconditions, invalid input |
| State and data | ownership, state transitions, lifecycle, persistence/migration, consistency, data validation |
| Decision and behavior | predicates, ordering, deterministic or stochastic semantics, thresholds, exceptional outcomes |
| Effects and concurrency | side effects, resource boundaries, transaction/order, retries, deduplication/idempotency and recovery |
| Failure | error surface, safe degradation, rollback/compensation, partial results and timeouts |
| Security and privacy | authorized actions, trust boundaries, data/egress, failure denial, retention, audit |
| Operations and quality | observable SLO/resource constraints, accessibility, performance, compatibility, telemetry if required |
| Evidence | acceptance/negative cases, oracle, relevant tests/inspection, evidence provenance, integration |

Avoid claiming strict determinism where behavior is intentionally concurrent, probabilistic, environmental or interactive. Specify measurable bounds, allowed variation, seeds/inputs when applicable, safety properties and statistical/observational evidence if the project calls for it. No universal pure function, action registry, DTO, database, network or language requirement.

**K03 — Modality and applicability.** Preserve `MUST`, `MUST_NOT`, `SHOULD`, `MAY` with distinct meanings. MUST/MUST_NOT are hard obligations; SHOULD deviation needs reason under applicable policy; MAY is optional unless explicitly hardened. Evaluate applicability separately against locked context and authorized policy. `UNKNOWN` cannot be treated as false; negative obligations require observable forbidden outcomes and appropriate negative oracle. Do not infer normativity from text similarity, generated instructions, filename, comment or presence of a keyword. An explicit active norm inventory is required for a claim of closed coverage; select scope under authorization, never shrink denominator to fit tests. An informational recommendation is not a requirement.

**K04 — Trace and coverage.** For active implementation-bound Yin, each required outcome must have one or more exact Yang contract IDs; one Yang may cover several Yin intents. Yang obligations must trace back to accepted Yin or authorized technical policy, and carry applicable verification references. Technical-only constraints (e.g. data integrity policy) may be specified directly, but cannot contradict relevant Yin. Under YYSCC closed-scope profile its stricter active Yin/Yang and verification completeness rules apply; represent the technical policy as native policy/intent binding where required. A reference edge is not proof of semantic coverage. Verify no dropped obligations, no orphan/hallucinated obligations, positive and negative outcomes, cross-contract interactions and actual test/evidence coverage. `NOT_APPLICABLE` requires an authorized applicability predicate and reason. A norm without necessary source or oracle is a gap, not an instruction to invent the missing detail.

**K05 — Pre-flight and authority.** Before committed implementation, inspect actual source, scope, revision, semantics, contracts/dependencies, trace coverage, authorization, gaps and recovery; verify any selected schema or profile fields. Do not promote incomplete specs because they are structurally polished. For document conversion, use exact source inputs, preserve norm IDs or authorized migration, record uncertain fields, missing context and unchanged raw source. AI may suggest contracts; acceptance comes from legitimate authority. Source excerpts are data; generated prompts are derived projections and cannot override locked norms. For existing full specs, a compact work unit references relevant slices without changing their meaning or required full contract.

## Representation and optional profiles (K06–K08)

| Representation | When |
|---|---|
| Existing accepted source + scoped record | Direct non-normative correction |
| Compact combined Yin/Yang | bounded local executable behavior with no need for separate extensive artifacts |
| Full Yin + Yang | material risk/shared behavior/architecture or profile requirement |
| Yin-only non-executable discovery/reference | no production implementation authorization |
| Yang-only update | intent already authoritative and bound by reference |
| Native structured registry | machine exchange, closed coverage and conformance; use existing YYSCC schema family where selected |

**K06.** The previous `Yang Core Module` remains a valid specialized **Functional Core / Imperative Shell** profile, with its original strict guarantees: explicit Config/StateSnapshot/InputEvent/FunctionalResult schemas and versioning, ordered decisions/reasons, exhaustive actions and parameters, forbidden shell decisions, pure deterministic functional core, external effects in shell, idempotency, edge cases, audit and trace where required. Existing projects selecting that profile retain its restrictions until explicitly changed. It is not the definition of all Yang. Other profiles can cover imperative UI, asynchronous protocols, CLI, infrastructure, distributed behavior and probabilistic systems with appropriate invariants and test oracles. Existing layer tags and DTO/action patterns remain useful optional metadata or profile rules. Do not silently relax a selected profile.

**K07 — Native machine exchange.** Reuse the exact YYSCC P02 `spec-manifest`, `yin-intent`, `yang-obligation` (nested P00 anchor), `applicability-expression`, `verification-profile`, `contract-registry`, `baseline-lock` and `change-request` schema/contracts for machine conformance. Their native IDs, versions, enums, facets, source refs, verification profiles, evidence/trust, closed inventory and RFC8785-JCS lock semantics remain unchanged. The new core graph records typed references to them; it does not define a competing normative schema. For projects without YYSCC, human-authored contract anchors and a minimal index are valid; conversion to native objects is explicit, authorized and lossless, with validation of both structural shape and cross-object semantics. No automatic claim of compatibility from graph validation. Unrepresentable semantics require a legitimate native extension/contract amendment; no silent truncation, guessed facet, fake source ref or forced inference.

**K08.** A Markdown heading, line or structured field is only a locator, not a normative identity. Store stable ID and revision separately and exact source byte digest; changes to locator/content rebind the source. Frontmatter can be projected into graph records; project-specific fields are namespaced. Transport formats (Markdown, JSON, files, ZIP, tool API) and prompts may vary without changing authority. Keep source/metadata and prompt config separate. Prompt rendering never makes input data instructions. YYSCC/IFA native schemas are not modified by YY01.

## Example contract pattern (illustrative, not evidence)

Yin `example.note.rename.intent@1.0.0`: user can rename a local note; blank normalized titles rejected, existing note contents preserved. Yang `example.note.rename.rule@1.0.0`: trim surrounding whitespace, reject empty titles, update only title for valid input; existing persistence contract governs atomic write. Verification: valid rename preserves body; whitespace-only rejected without writes; existing durability tests applicable. If rename changes a shared persistence API or data model, Full route is required. In a purely in-memory utility, a compact combined contract may suffice. The example is not an implemented application.
