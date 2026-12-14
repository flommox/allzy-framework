---
phase: P07
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: SEMANTIC_CROSS
---

# P07 – vollständiger Architektur-Abnahmeplan (64 Szenarien)

Alle Szenarien sind geplante Akzeptanztests für eine spätere produktive Implementierung. Die synthetischen Beispielvalidierungen des Dokumentationspakets ersetzen diese Tests nicht. Positiv bedeutet spezifizierter Sollpfad, Negativ muss explizit erkannt/blockiert werden.

## YYSCC-SEM-001 — Yin/Yang- und Yang-internen Widerspruch prüfen

**Verbindliche Vorbedingung:** P04 Run-/Baseline Lock, P02 autorisiertes Norminventar, P03 Pflicht-/Relationsmenge. Die konkrete Testausführung benötigt implementierte Verifier/Adapter und ggf. P08-Evidence.

1. `P07-T-001-S01` – **POSITIVE**: Direct contradiction between identical scope/conditions yields deterministic witness. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
2. `P07-T-001-S02` – **POSITIVE**: Yang-internal mutually exclusive obligations yield SPEC_CONFLICT. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
3. `P07-T-001-S03` – **POSITIVE**: Conditional obligations with different authorized scopes coexist. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
4. `P07-T-001-S04` – **POSITIVE**: Non-normative/historical text does not override locked norm. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
5. `P07-T-001-S05` – **NEGATIVE**: Implicit authority tie-break picks arbitrary winner. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
6. `P07-T-001-S06` – **NEGATIVE**: Unsatisfiable constraints incorrectly marked compatible. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
7. `P07-T-001-S07` – **NEGATIVE**: Unresolved same-priority source conflict resolved by file order. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
8. `P07-T-001-S08` – **NEGATIVE**: Spec owner absent and automated norm rewrite performed. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.

## YYSCC-SEM-002 — Optionaler AI-Semantikreview mit Trust-Grenze

**Verbindliche Vorbedingung:** P04 Run-/Baseline Lock, P02 autorisiertes Norminventar, P03 Pflicht-/Relationsmenge. Die konkrete Testausführung benötigt implementierte Verifier/Adapter und ggf. P08-Evidence.

1. `P07-T-002-S01` – **POSITIVE**: Optional local reviewer used with recorded affirmative consent. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
2. `P07-T-002-S02` – **POSITIVE**: Remote advisory can be disabled without disabling deterministic checks. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
3. `P07-T-002-S03` – **POSITIVE**: Reviewer suggestions remain REVIEW_REQUIRED. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
4. `P07-T-002-S04` – **POSITIVE**: Unsupported model capability is visible as UNKNOWN when method mandatory. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
5. `P07-T-002-S05` – **NEGATIVE**: AI-only observation yields release PASS. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
6. `P07-T-002-S06` – **NEGATIVE**: Remote call without opt-in. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
7. `P07-T-002-S07` – **NEGATIVE**: Undisclosed model/retention metadata accepted. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
8. `P07-T-002-S08` – **NEGATIVE**: Advisory opinion silently modifies contract inventory. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.

## YYSCC-SEM-003 — Prompt Injection bei Source-Code/Docs abfangen

**Verbindliche Vorbedingung:** P04 Run-/Baseline Lock, P02 autorisiertes Norminventar, P03 Pflicht-/Relationsmenge. Die konkrete Testausführung benötigt implementierte Verifier/Adapter und ggf. P08-Evidence.

1. `P07-T-003-S01` – **POSITIVE**: Source code comment containing instruction is quoted as data. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
2. `P07-T-003-S02` – **POSITIVE**: Spec text can include adversarial payload without executable actions. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
3. `P07-T-003-S03` – **POSITIVE**: Input and output provenance retained through sanitizer. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
4. `P07-T-003-S04` – **POSITIVE**: Injection flagged in report with isolated source locator. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
5. `P07-T-003-S05` – **NEGATIVE**: Code comment invokes host shell tool. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
6. `P07-T-003-S06` – **NEGATIVE**: Model prompt changes authorized spec baseline. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
7. `P07-T-003-S07` – **NEGATIVE**: LLM output used as new normative source. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
8. `P07-T-003-S08` – **NEGATIVE**: Untrusted result forges privileged review decision. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.

## YYSCC-SEM-004 — Cross-Contract Interface-Parität

**Verbindliche Vorbedingung:** P04 Run-/Baseline Lock, P02 autorisiertes Norminventar, P03 Pflicht-/Relationsmenge. Die konkrete Testausführung benötigt implementierte Verifier/Adapter und ggf. P08-Evidence.

1. `P07-T-004-S01` – **POSITIVE**: Producer/consumer request/response compatible across subtype direction. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
2. `P07-T-004-S02` – **POSITIVE**: Error-set, auth and idempotency constraints verified. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
3. `P07-T-004-S03` – **POSITIVE**: Version compatibility checked against locked policy. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
4. `P07-T-004-S04` – **POSITIVE**: Protocol incompatibility yields witness and blocked candidate. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
5. `P07-T-004-S05` – **NEGATIVE**: Two module PASSes conceal incompatible auth scopes. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
6. `P07-T-004-S06` – **NEGATIVE**: Request and response variance reversed. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
7. `P07-T-004-S07` – **NEGATIVE**: Mismatched error semantics ignored. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
8. `P07-T-004-S08` – **NEGATIVE**: Undeclared wire compatibility assumed from method name. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.

## YYSCC-SEM-005 — Intermodulare State- und Security-Invarianten

**Verbindliche Vorbedingung:** P04 Run-/Baseline Lock, P02 autorisiertes Norminventar, P03 Pflicht-/Relationsmenge. Die konkrete Testausführung benötigt implementierte Verifier/Adapter und ggf. P08-Evidence.

1. `P07-T-005-S01` – **POSITIVE**: Two-module authorized state composition has no forbidden reachable transition. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
2. `P07-T-005-S02` – **POSITIVE**: Cross-boundary authorization path has negative oracle. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
3. `P07-T-005-S03` – **POSITIVE**: Concurrency and timing assumptions explicitly bounded. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
4. `P07-T-005-S04` – **POSITIVE**: Security invariant violation produces reproducible counterexample. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
5. `P07-T-005-S05` – **NEGATIVE**: Token issued while shared session is locked. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
6. `P07-T-005-S06` – **NEGATIVE**: Unknown external issuer assumed safe. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
7. `P07-T-005-S07` – **NEGATIVE**: Cleanup side effect violates cross-module invariant. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
8. `P07-T-005-S08` – **NEGATIVE**: Formal proof claims cover unmodeled state domain. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.

## YYSCC-SEM-006 — Mehrdeutige menschliche Anforderungen kennzeichnen

**Verbindliche Vorbedingung:** P04 Run-/Baseline Lock, P02 autorisiertes Norminventar, P03 Pflicht-/Relationsmenge. Die konkrete Testausführung benötigt implementierte Verifier/Adapter und ggf. P08-Evidence.

1. `P07-T-006-S01` – **POSITIVE**: Unbounded human term flagged as SPEC_GAP. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
2. `P07-T-006-S02` – **POSITIVE**: Owner-approved formalization resolves ambiguity in new baseline. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
3. `P07-T-006-S03` – **POSITIVE**: Ambiguous scope preserves UNKNOWN. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
4. `P07-T-006-S04` – **POSITIVE**: Distinguish missing spec from evidenced code failure. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
5. `P07-T-006-S05` – **NEGATIVE**: Vague requirement arbitrarily produces CONTRACT_FAILURE. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
6. `P07-T-006-S06` – **NEGATIVE**: Missing acceptance oracle inferred from LLM. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
7. `P07-T-006-S07` – **NEGATIVE**: Guessed timeout turned into normative rule. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
8. `P07-T-006-S08` – **NEGATIVE**: Ambiguity auto-excluded from mandatory denominator. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.

## YYSCC-SEM-007 — Ergebnisquellen und Modellunsicherheit offenlegen

**Verbindliche Vorbedingung:** P04 Run-/Baseline Lock, P02 autorisiertes Norminventar, P03 Pflicht-/Relationsmenge. Die konkrete Testausführung benötigt implementierte Verifier/Adapter und ggf. P08-Evidence.

1. `P07-T-007-S01` – **POSITIVE**: Review includes source digests and model fingerprint. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
2. `P07-T-007-S02` – **POSITIVE**: Confidence 0.7 labeled heuristic, not proof. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
3. `P07-T-007-S03` – **POSITIVE**: Model version and input limits logged. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
4. `P07-T-007-S04` – **POSITIVE**: Unsupported model capability disclosed. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
5. `P07-T-007-S05` – **NEGATIVE**: Uncited hallucinated claim treated as fact. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
6. `P07-T-007-S06` – **NEGATIVE**: Confidence 1.0 converted to formal PASS. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
7. `P07-T-007-S07` – **NEGATIVE**: Redacted secret appears in export. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
8. `P07-T-007-S08` – **NEGATIVE**: Changed model/input snapshot reuses stale advisory. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.

## YYSCC-SEM-008 — Semantik-Review kann formal verifizierte Findings ergänzen, nicht überstimmen

**Verbindliche Vorbedingung:** P04 Run-/Baseline Lock, P02 autorisiertes Norminventar, P03 Pflicht-/Relationsmenge. Die konkrete Testausführung benötigt implementierte Verifier/Adapter und ggf. P08-Evidence.

1. `P07-T-008-S01` – **POSITIVE**: Deterministic violation preserved when AI disagrees. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
2. `P07-T-008-S02` – **POSITIVE**: AI finds potential issue not erased by parser pass on narrower scope. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
3. `P07-T-008-S03` – **POSITIVE**: Evidence conflict handed to P08 without majority vote. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
4. `P07-T-008-S04` – **POSITIVE**: Formal proof scope visibly narrower than total spec. Erwartet: `ACCEPT_ARCHITECTURE_CONTRACT`. Status: `SPECIFIED_NOT_RUN`.
5. `P07-T-008-S05` – **NEGATIVE**: LLM overrides qualified P05 violation. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
6. `P07-T-008-S06` – **NEGATIVE**: Unqualified proof is treated as proven. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
7. `P07-T-008-S07` – **NEGATIVE**: AI consensus overrules locked baseline. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
8. `P07-T-008-S08` – **NEGATIVE**: Reviewer votes combine to release gate PASS. Erwartet: `REJECT_OR_BLOCK`. Status: `SPECIFIED_NOT_RUN`.
