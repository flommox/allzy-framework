# P05 Acceptance Test Catalogue

**64 spezifizierte Szenarien, kein produktiver Analyzer-Test ausgeführt.** Der Package-Audit prüft dagegen Schema-/Beispielvalidität und Archivintegrität. Diese beiden Kategorien dürfen nicht vermischt werden.

## YYSCC-STA-001 – Portable Analyzer Capability & Handshake

### P05-T-001-S01 / POSITIVE

**Szenario:** AST/type adapter with exact grammar and pinned local capabilities

**Setup:** Pinned synthetic P02/Yang P05-STA-001 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-001-S05 / NEGATIVE

**Szenario:** Unsupported language fails capability handshake

**Setup:** Pinned synthetic P02/Yang P05-STA-001 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-001-S02 / POSITIVE

**Szenario:** Language/compiler dialect capability includes rule revision

**Setup:** Pinned synthetic P02/Yang P05-STA-001 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-001-S06 / NEGATIVE

**Szenario:** Wrong grammar revision cannot be silently accepted

**Setup:** Pinned synthetic P02/Yang P05-STA-001 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-001-S03 / POSITIVE

**Szenario:** Offline mode with explicit trusted local adapter

**Setup:** Pinned synthetic P02/Yang P05-STA-001 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-001-S07 / NEGATIVE

**Szenario:** Network-only provider is not mandatory fallback

**Setup:** Pinned synthetic P02/Yang P05-STA-001 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-001-S04 / POSITIVE

**Szenario:** Capability map and source scope matched before check

**Setup:** Pinned synthetic P02/Yang P05-STA-001 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-001-S08 / NEGATIVE

**Szenario:** Advertised parser claim alone never counts as proof

**Setup:** Pinned synthetic P02/Yang P05-STA-001 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

## YYSCC-STA-002 – Schema and Type Parity

### P05-T-002-S01 / POSITIVE

**Szenario:** Required + nullable fields match bound Yang type

**Setup:** Pinned synthetic P02/Yang P05-STA-002 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-002-S05 / NEGATIVE

**Szenario:** Required implementation field removed but falsely passed

**Setup:** Pinned synthetic P02/Yang P05-STA-002 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-002-S02 / POSITIVE

**Szenario:** Enum/value-range and nested types accurately projected

**Setup:** Pinned synthetic P02/Yang P05-STA-002 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-002-S06 / NEGATIVE

**Szenario:** Optional/null conflated with absent required value

**Setup:** Pinned synthetic P02/Yang P05-STA-002 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-002-S03 / POSITIVE

**Szenario:** Serializer pathway closed for normative schema

**Setup:** Pinned synthetic P02/Yang P05-STA-002 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-002-S07 / NEGATIVE

**Szenario:** Dynamic serializer unresolved yet treated as complete

**Setup:** Pinned synthetic P02/Yang P05-STA-002 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-002-S04 / POSITIVE

**Szenario:** Schema version and default transform are resolved

**Setup:** Pinned synthetic P02/Yang P05-STA-002 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-002-S08 / NEGATIVE

**Szenario:** Old schema version compared without update/lock

**Setup:** Pinned synthetic P02/Yang P05-STA-002 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

## YYSCC-STA-003 – API and IPC Contract Verification

### P05-T-003-S01 / POSITIVE

**Szenario:** HTTP method, route and status codes mapped

**Setup:** Pinned synthetic P02/Yang P05-STA-003 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-003-S05 / NEGATIVE

**Szenario:** Wrong API error code reported PASS

**Setup:** Pinned synthetic P02/Yang P05-STA-003 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-003-S02 / POSITIVE

**Szenario:** RPC/Event operation and request/response schema resolved

**Setup:** Pinned synthetic P02/Yang P05-STA-003 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-003-S06 / NEGATIVE

**Szenario:** Unsupported IPC type projected as full API proof

**Setup:** Pinned synthetic P02/Yang P05-STA-003 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-003-S03 / POSITIVE

**Szenario:** Auth middleware included in closed API route graph

**Setup:** Pinned synthetic P02/Yang P05-STA-003 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-003-S07 / NEGATIVE

**Szenario:** Missing required auth guard ignored

**Setup:** Pinned synthetic P02/Yang P05-STA-003 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-003-S04 / POSITIVE

**Szenario:** Versioned route aliases bound to declared operation

**Setup:** Pinned synthetic P02/Yang P05-STA-003 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-003-S08 / NEGATIVE

**Szenario:** Dynamic alias silently assumed to resolve

**Setup:** Pinned synthetic P02/Yang P05-STA-003 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

## YYSCC-STA-004 – State and Error Code Parity

### P05-T-004-S01 / POSITIVE

**Szenario:** Complete CFG proves allowed terminal transition

**Setup:** Pinned synthetic P02/Yang P05-STA-004 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-004-S05 / NEGATIVE

**Szenario:** Missing terminal/fail-closed transition accepted

**Setup:** Pinned synthetic P02/Yang P05-STA-004 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-004-S02 / POSITIVE

**Szenario:** Error mapping and severity prove contract parity

**Setup:** Pinned synthetic P02/Yang P05-STA-004 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-004-S06 / NEGATIVE

**Szenario:** Wrong error mapping accepted

**Setup:** Pinned synthetic P02/Yang P05-STA-004 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-004-S03 / POSITIVE

**Szenario:** Bounded concrete witness proves forbidden transition reachable

**Setup:** Pinned synthetic P02/Yang P05-STA-004 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-004-S07 / NEGATIVE

**Szenario:** Counterexample without witness treated as verified

**Setup:** Pinned synthetic P02/Yang P05-STA-004 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-004-S04 / POSITIVE

**Szenario:** Callback/async branches included in closed model

**Setup:** Pinned synthetic P02/Yang P05-STA-004 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-004-S08 / NEGATIVE

**Szenario:** Unresolved dynamic edge claimed complete

**Setup:** Pinned synthetic P02/Yang P05-STA-004 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

## YYSCC-STA-005 – Invariants, Boundaries and Prohibited Paths

### P05-T-005-S01 / POSITIVE

**Szenario:** Sound dataflow check proves explicit boundary guard

**Setup:** Pinned synthetic P02/Yang P05-STA-005 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-005-S05 / NEGATIVE

**Szenario:** Missing grep keyword treated as no violation proof

**Setup:** Pinned synthetic P02/Yang P05-STA-005 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-005-S02 / POSITIVE

**Szenario:** Closed import graph enforces declared forbidden dep

**Setup:** Pinned synthetic P02/Yang P05-STA-005 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-005-S06 / NEGATIVE

**Szenario:** External dynamic import ignored in absence proof

**Setup:** Pinned synthetic P02/Yang P05-STA-005 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-005-S03 / POSITIVE

**Szenario:** Concrete violating path yields recorded witness

**Setup:** Pinned synthetic P02/Yang P05-STA-005 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-005-S07 / NEGATIVE

**Szenario:** Unrelated finding elevated to contract FAIL

**Setup:** Pinned synthetic P02/Yang P05-STA-005 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-005-S04 / POSITIVE

**Szenario:** MUST_NOT proof scope and assumptions documented

**Setup:** Pinned synthetic P02/Yang P05-STA-005 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-005-S08 / NEGATIVE

**Szenario:** Undeclared global architecture rule enforced

**Setup:** Pinned synthetic P02/Yang P05-STA-005 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

## YYSCC-STA-006 – Normative Pattern Selection Only

### P05-T-006-S01 / POSITIVE

**Szenario:** Unbound advisory pattern is skipped transparently

**Setup:** Pinned synthetic P02/Yang P05-STA-006 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-006-S05 / NEGATIVE

**Szenario:** Advisory FC/IS converted into global MUST

**Setup:** Pinned synthetic P02/Yang P05-STA-006 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-006-S02 / POSITIVE

**Szenario:** Explicit normative dependency pattern verified

**Setup:** Pinned synthetic P02/Yang P05-STA-006 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-006-S06 / NEGATIVE

**Szenario:** Owner pattern authorization absent

**Setup:** Pinned synthetic P02/Yang P05-STA-006 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-006-S03 / POSITIVE

**Szenario:** Alternative design satisfying invariant passes

**Setup:** Pinned synthetic P02/Yang P05-STA-006 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-006-S07 / NEGATIVE

**Szenario:** Syntactic file layout mismatch leads false FAIL

**Setup:** Pinned synthetic P02/Yang P05-STA-006 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-006-S04 / POSITIVE

**Szenario:** Pattern conflicts delegated to spec owner

**Setup:** Pinned synthetic P02/Yang P05-STA-006 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-006-S08 / NEGATIVE

**Szenario:** Checker rewrites Yang rule to code shape

**Setup:** Pinned synthetic P02/Yang P05-STA-006 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

## YYSCC-STA-007 – Text Search Is Not Proof

### P05-T-007-S01 / POSITIVE

**Szenario:** Sound type assertion with closed universe and witness

**Setup:** Pinned synthetic P02/Yang P05-STA-007 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-007-S05 / NEGATIVE

**Szenario:** Grep match accepted as structural guarantee

**Setup:** Pinned synthetic P02/Yang P05-STA-007 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-007-S02 / POSITIVE

**Szenario:** Concrete witness contradicts normative claim

**Setup:** Pinned synthetic P02/Yang P05-STA-007 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-007-S06 / NEGATIVE

**Szenario:** Probabilistic model inference reported as verified

**Setup:** Pinned synthetic P02/Yang P05-STA-007 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-007-S03 / POSITIVE

**Szenario:** Unsupported parser becomes UNKNOWN blocker

**Setup:** Pinned synthetic P02/Yang P05-STA-007 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-007-S07 / NEGATIVE

**Szenario:** Unsupported capability produces PASS

**Setup:** Pinned synthetic P02/Yang P05-STA-007 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-007-S04 / POSITIVE

**Szenario:** Analyzer crash results ERROR not code FAIL

**Setup:** Pinned synthetic P02/Yang P05-STA-007 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-007-S08 / NEGATIVE

**Szenario:** Invalid parser output causes normative implementation failure

**Setup:** Pinned synthetic P02/Yang P05-STA-007 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

## YYSCC-STA-008 – Source Location and Revision Accuracy

### P05-T-008-S01 / POSITIVE

**Szenario:** Source location matches exact blob and line range

**Setup:** Pinned synthetic P02/Yang P05-STA-008 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-008-S05 / NEGATIVE

**Szenario:** Fabricated line beyond file bounds accepted

**Setup:** Pinned synthetic P02/Yang P05-STA-008 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-008-S02 / POSITIVE

**Szenario:** Versioned generated-code source map valid

**Setup:** Pinned synthetic P02/Yang P05-STA-008 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-008-S06 / NEGATIVE

**Szenario:** Stale source map projected as original path

**Setup:** Pinned synthetic P02/Yang P05-STA-008 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-008-S03 / POSITIVE

**Szenario:** Symbol index ties finding to current snapshot

**Setup:** Pinned synthetic P02/Yang P05-STA-008 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-008-S07 / NEGATIVE

**Szenario:** Old file digest accepted for new revision

**Setup:** Pinned synthetic P02/Yang P05-STA-008 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-008-S04 / POSITIVE

**Szenario:** Unresolved location is transparently unverified

**Setup:** Pinned synthetic P02/Yang P05-STA-008 obligation, P03 applicable required static method, P04 locked run; declared supporting capability and valid proof assumptions

**Prüfung:** Evaluate verified static method and its exact scope

**Erwartet:** Statically qualified candidate or appropriately explicit INCONCLUSIVE/SKIPPED_NON_NORMATIVE; never release authorization

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.

### P05-T-008-S08 / NEGATIVE

**Szenario:** Unknown position displayed as exact file and line

**Setup:** Pinned synthetic P02/Yang P05-STA-008 obligation, P03 applicable required static method, P04 locked run; malformed capability, ambiguous source, or deliberate forged proof as described in title

**Prüfung:** Attempt to treat the described defect as valid or successful

**Erwartet:** Reject forged proof/claim and produce correct status, owner and block reason; no unconditional PASS

**Belegpflicht:** Pinned input snapshots, analyzer version, capability map, assertion/diagnostic, source references, P08 qualification placeholder

**Status:** `PLANNED_NOT_RUN`.
