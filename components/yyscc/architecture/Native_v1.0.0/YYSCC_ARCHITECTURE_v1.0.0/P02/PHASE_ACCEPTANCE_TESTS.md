---
phase: P02
status: ARCHITECTURE_TEST_PLAN_ONLY
---
# P02 – Detaillierter Acceptance- und Negativtestkatalog

88 phasenspezifische Sollszenarien: 44 positive + 44 negative; **nicht** als Runtime-Tests ausgeführt. Jeder Fall verlangt später ein reproduzierbares Prüfergebnis mit Source-/Policy-/Code-Revisionsnachweis.

## YYSCC-SPC-001 – Versionierter Spec-Baseline-Lock

**P00-Akzeptanzziel:** Yin/Yang/Policy/Manifest-Hashes zusammen eingefroren
**P00-Negativziel:** Spec während Lauf geändert ohne Invalidierung

### P02-T-001-S01 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Manifest includes pinned Yin/Yang/Policy/Scope digests; generated lock verifies SHA256(JCS(payload))
**Erwartung:** Lock is immutable and all normative components are fingerprinted
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-001-S02 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Recomputed lock over same byte-identical components
**Erwartung:** Identity is stable within same serialization profile
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-001-S03 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Manifest and policy revisions are changed together via authorized owner release
**Erwartung:** New lock ID and digest are emitted, old lock preserved
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-001-S04 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** No Git metadata available; all source bytes local
**Erwartung:** The independently portable BaselineLock is still well-defined
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-001-S05 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Yin source modified after lock while stored digest unchanged
**Erwartung:** SOURCE_DRIFT blocks, no old PASS carryover
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-001-S06 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Policy updated without recomputing lock
**Erwartung:** LOCK_MISMATCH blocks
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-001-S07 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Manifest omits one normative Yang source
**Erwartung:** INVENTORY_GAP prevents preflight approval
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-001-S08 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** lock_digest modified with no payload change
**Erwartung:** Digest verification fails
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

## YYSCC-SPC-002 – Stabile eindeutige Contract-IDs

**P00-Akzeptanzziel:** Doppel-ID abgewiesen und Migration nachvollziehbar
**P00-Negativziel:** Zwei verschiedene Verträge teilen dieselbe ID

### P02-T-002-S01 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Stable contract ID used in consecutive approved revisions
**Erwartung:** Semantic revision separate from identity
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-002-S02 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Two distinct contracts with distinct IDs
**Erwartung:** Inventory accepts both
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-002-S03 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Legacy version-suffixed ID replaced by explicit supersedes mapping
**Erwartung:** Migration is traceable without implicit stripping
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-002-S04 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Same contract referenced by multiple Yin intents
**Erwartung:** No duplicate contract object created
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-002-S05 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Same ID appears twice with different normative text in active registry
**Erwartung:** SPEC_CONFLICT even if version string coincides
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-002-S06 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Same ID has two active revisions in one lock
**Erwartung:** Ambiguous active identity blocks
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-002-S07 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Case-normalized IDs collide after silent canonicalization
**Erwartung:** Parser must not merge without policy
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-002-S08 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Agent guesses ID equivalence from matching title
**Erwartung:** No authorized alias => missing mapping
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

## YYSCC-SPC-003 – Yin-Intent zu Yang-Normreferenzen

**P00-Akzeptanzziel:** Jedes normative Intent-Kriterium hat technisches Ziel
**P00-Negativziel:** Yin-Pflicht ohne Yang-Anker

### P02-T-003-S01 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Normative Yin intent references existing active Yang contract
**Erwartung:** Typed yin_to_yang edge accepted
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-003-S02 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** One Yin requirement maps to two Yang obligations
**Erwartung:** Explicit many-to-many model preserved
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-003-S03 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Two Yin intents map to same authorized technical norm
**Erwartung:** Shared Yang reference does not double count
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-003-S04 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Independent authorized security Yang norm has no Yin intent
**Erwartung:** Norm remains valid with independent authority
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-003-S05 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Active mandatory Yin has empty Yang mapping
**Erwartung:** SPEC_GAP
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-003-S06 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Yin maps to deprecated or excluded Yang contract
**Erwartung:** Reference unresolved in active scope
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-003-S07 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Agent proposes relationship based on text similarity
**Erwartung:** Unapproved edge cannot satisfy mandatory trace
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-003-S08 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Yang obligation is removed while Yin mapping remains
**Erwartung:** Broken reference blocks
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

## YYSCC-SPC-004 – Normative Yang-Bereiche vollständig interpretierbar

**P00-Akzeptanzziel:** Schema/Logic/Error/State/Test/Trace-Gaps erkannt
**P00-Negativziel:** Leere Pflichtfelder und TODO als gültig

### P02-T-004-S01 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** State-machine Yang record provides typed state, transition, error, tests
**Erwartung:** All applicable facets declarative and verifiable
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-004-S02 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Pure structural obligation marks irrelevant configuration facet not_applicable with reason
**Erwartung:** Semantically justifiable omission accepted
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-004-S03 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Required schema_ref exists and its bytehash is locked
**Erwartung:** Deterministic schema target
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-004-S04 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Valid P00 Contract Anchor nested unmodified in P02 obligation
**Erwartung:** Schema compatibility demonstrated
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-004-S05 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Mandatory transition facet has TODO as description
**Erwartung:** SPEC_GAP
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-004-S06 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** API contract marks input and result not_applicable without justification
**Erwartung:** Semantic completeness failure
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-004-S07 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Critical facet absent from Yang list
**Erwartung:** Schema or semantic inventory validation fails
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-004-S08 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Yang contract kind silently extends closed P00 enum
**Erwartung:** Incompatible schema rejected
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

## YYSCC-SPC-005 – Eindeutige Vertrags-Anwendbarkeit

**P00-Akzeptanzziel:** Requirement enthält MUST, Scope und Applicability
**P00-Negativziel:** Unklar, ob Verpflichtung gilt

### P02-T-005-S01 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Literal true, authorized owner and declared scope
**Erwartung:** IN_SCOPE can be decided
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-005-S02 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Predicate on typed known variable resolves true
**Erwartung:** IN_SCOPE under authorized context
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-005-S03 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Predicate resolves false with trusted complete context
**Erwartung:** OUT_OF_SCOPE may be justified
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-005-S04 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Three-valued and/or/not expression preserves unknown where required
**Erwartung:** Unknown never silently becomes false
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-005-S05 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Context variable is missing
**Erwartung:** UNRESOLVED blocks
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-005-S06 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Predicate requests executable JavaScript, shell or network call
**Erwartung:** Unsupported operator rejected
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-005-S07 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Untrusted context claims false and is used to skip MUST
**Erwartung:** NOT_APPLICABLE refused
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-005-S08 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** No scope or ownerRef for mandatory requirement
**Erwartung:** Preflight incomplete
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

## YYSCC-SPC-006 – Config-State-Input-Result-Schemas wo sinnvoll

**P00-Akzeptanzziel:** Verpflichtende Schnittstellen parametrisiert und vollständig
**P00-Negativziel:** Undefined Payload akzeptiert

### P02-T-006-S01 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Typed input and result payloads constrain required fields
**Erwartung:** Schema property/required enforcement available
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-006-S02 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** State enum and error code boundaries are explicit
**Erwartung:** Validator can define accept/reject oracle
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-006-S03 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Applicable config section is versioned with schema_ref
**Erwartung:** No implicit type guessing
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-006-S04 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Non-JSON target format binds declared adapter capability and schema revision
**Erwartung:** Framework remains target-language neutral
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-006-S05 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Required input is modeled as free any without accepted schema
**Erwartung:** SPEC_GAP
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-006-S06 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Undeclared null accepted for mandatory field
**Erwartung:** Negative schema assertion rejects
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-006-S07 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Incompatible schema version silently accepted
**Erwartung:** SCHEMA_INCOMPATIBLE
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-006-S08 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Schema source is missing or digest drifted
**Erwartung:** No normative payload validation can pass
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

## YYSCC-SPC-007 – Schema- und Contract-Version unabhängig

**P00-Akzeptanzziel:** Versionsänderungen im Snapshot explizit
**P00-Negativziel:** Alter Evidence-PASS für neue Contractrevision

### P02-T-007-S01 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Schema patch changes nonnormative presentation only
**Erwartung:** Schema revision may change while contract semantics remain pinned
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-007-S02 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Contract semantic revision changes with stable contract_id
**Erwartung:** New verification target recorded
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-007-S03 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Manifest revision changes without rewriting all contract identities
**Erwartung:** Separate version spaces maintained
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-007-S04 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Policy revision hardens SHOULD explicitly with owner approval
**Erwartung:** New baseline reflects explicit policy change
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-007-S05 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Old evidence PASS reused after contract_revision changes
**Erwartung:** Evidence revision mismatch blocks
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-007-S06 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Breaking schema major release parsed as compatible silently
**Erwartung:** Migration required
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-007-S07 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** New policy applied with old lock_digest
**Erwartung:** Baseline invalid
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-007-S08 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Contract revision derived from schema_version automatically
**Erwartung:** Version-class confusion rejected
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

## YYSCC-SPC-008 – Signierte oder verifizierbare Baseline-Provenienz

**P00-Akzeptanzziel:** Hash- und Trust-Kontext deklariert
**P00-Negativziel:** Hash ohne Provenienz als Besitzerbeweis

### P02-T-008-S01 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Digest correct and provenance method local_owner explicitly selected
**Erwartung:** Byte integrity known; trust still policy-dependent
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-008-S02 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Signature attestation has verified issuer and pinned key under policy
**Erwartung:** Authority claim eligible for trust decision
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-008-S03 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Offline owner approved local release using previously configured trust profile
**Erwartung:** No mandated remote authority
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-008-S04 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Publisher claim, source hash and authority decision are separate fields
**Erwartung:** No conflation of integrity and authority
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-008-S05 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Unsigned hash presented as cryptographic proof of author identity
**Erwartung:** TRUST_UNVERIFIED
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-008-S06 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** signature_present but verification not performed
**Erwartung:** TRUST_UNVERIFIED
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-008-S07 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Publisher identifier does not match authorized owner
**Erwartung:** Authority conflict blocks
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-008-S08 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Source blob matches declared hash but authorization policy missing
**Erwartung:** No strict PASS authorization
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

## YYSCC-SPC-009 – Docs-first Änderung bei Vertragskorrektur

**P00-Akzeptanzziel:** Spec-Konflikte an Owner statt Code-Fix
**P00-Negativziel:** Checker passt Spec stillschweigend dem Code an

### P02-T-009-S01 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Spec bug identified; change request sent to Contract Owner
**Erwartung:** Read-only checker preserves old baseline
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-009-S02 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Approved contract revision produces new BaselineLock
**Erwartung:** Docs-first audit trail preserved
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-009-S03 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Rejected change leaves active baseline unchanged
**Erwartung:** No implicit change
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-009-S04 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Contract identity split uses explicit supersedes with impact and owner decision
**Erwartung:** Migration traceable
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-009-S05 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Coding agent edits Yang source to satisfy its implementation
**Erwartung:** Unauthorized Norm-Drift blocks
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-009-S06 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Change request marked published without owner decision
**Erwartung:** Schema/authority rejects
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-009-S07 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Submitted request treated as active normative update
**Erwartung:** Only PUBLISHED with verified decision counts
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-009-S08 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Checker silently rewrites missing acceptance criteria
**Erwartung:** Spec modification forbidden
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

## YYSCC-SPC-010 – Maschinenlesbare Invarianten und Fehlercodes

**P00-Akzeptanzziel:** Validierung prüft Felder, Code/IDs und Definitionsbereich
**P00-Negativziel:** Freitext-Regel als bewiesener Vertrag

### P02-T-010-S01 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Formal invariant with schema/predicate reference and expected/forbidden behavior
**Erwartung:** Machine-checkable test oracle declared
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-010-S02 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Stable error_code lists trigger, result and recovery path
**Erwartung:** Structured error model valid
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-010-S03 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Security negative assertions identify prohibited state transition
**Erwartung:** Explicit reject-side oracle
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-010-S04 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Verification profile identifies exact method, capability and Evidence type
**Erwartung:** Requirement can be scheduled for later verifier
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-010-S05 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Only prose says secure with no objective oracle
**Erwartung:** Cannot produce proven compliance
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-010-S06 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Error-code duplicated for divergent error conditions
**Erwartung:** Norm identity conflict
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-010-S07 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Verification profile specifies undefined method
**Erwartung:** Schema rejects unknown method
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-010-S08 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Requirement asserts passed based only on contract annotation
**Erwartung:** No verified runtime Evidence
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

## YYSCC-SPC-011 – Geltende Pattern-Entscheidungen normativ referenzieren

**P00-Akzeptanzziel:** Nur im Yang als Pflicht markierte Regeln prüfbar
**P00-Negativziel:** LLM wählt anderes Pattern während Prüfung

### P02-T-011-S01 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Yang explicitly requires architecture invariant for chosen Pattern
**Erwartung:** Pattern constraints can be verified
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-011-S02 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Yang has no normative pattern: valid different architecture
**Erwartung:** No new hard gate
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-011-S03 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Authorized Yang revision changes required pattern and baseline digest
**Erwartung:** New contract checks only revised requirements
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-011-S04 · POSITIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Structure smallest-safe choice is within declared semantic spec
**Erwartung:** No forced layering
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-011-S05 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** LLM suggests generic preferred pattern at check time
**Erwartung:** Cannot create normative requirement
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-011-S06 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Legacy example treated as universal mandatory architecture
**Erwartung:** No global pattern law
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-011-S07 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Pattern substituted without owner change while verifying existing code
**Erwartung:** SPEC_CONFLICT/BASELINE_DRIFT
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

### P02-T-011-S08 · NEGATIVE
**Setup:** P00/P01 bytevalidiert; normativer Spec-Kontext und Trust-/Scopeprofile vorhanden.
**Stimulus:** Static analyzer flags a stylistic preference as strict hard FAIL
**Erwartung:** Unspecified style cannot be a code defect
**Abnahmebeleg (später):** Eingangs-Snapshot, exakte Test-Assertion, Schema-/Owner-/Preflight-Log mit passender Revision; keine automatische Übernahme fiktiver Fixtures als Runtime-Evidence.

