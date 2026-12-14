---
phase: P07
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: SEMANTIC_CROSS
---

# P07 Requirement Coverage – Autoritative P00 Ownership

## YYSCC-SEM-001

- P00 Requirement: Yin/Yang- und Yang-internen Widerspruch prüfen
- Abnahme: Konfliktbericht mit beiden Quellen und Blocker
- Negativfall: Widerspruch durch implizite Prioritätsvermutung gelöst
- Modalität: `MUST`; Source: `USER_AND_P00`; Owner: `P07`.
- Eigener Normvertrag: `PHASE_CONTRACTS.md#p07-sem-001`; Fachmodul: `PHASE_SPEC_CONFLICTS.md`; Schema: `PHASE_DATA_SCHEMAS/conflict-finding.schema.json`.
- Testgruppen: `P07-T-001-S01..S04` POSITIV / `P07-T-001-S05..S08` NEGATIV (jeweils **spezifiziert, nicht produktiv ausgeführt**).

## YYSCC-SEM-002

- P00 Requirement: Optionaler AI-Semantikreview mit Trust-Grenze
- Abnahme: Providerfrei und klar als advisory/evidence_candidate
- Negativfall: AI-Ausgabe allein belegt vollständige Konformität
- Modalität: `MUST`; Source: `USER_AND_P00`; Owner: `P07`.
- Eigener Normvertrag: `PHASE_CONTRACTS.md#p07-sem-002`; Fachmodul: `PHASE_ADVISORY_AND_PRIVACY.md`; Schema: `PHASE_DATA_SCHEMAS/semantic-adapter.schema.json`.
- Testgruppen: `P07-T-002-S01..S04` POSITIV / `P07-T-002-S05..S08` NEGATIV (jeweils **spezifiziert, nicht produktiv ausgeführt**).

## YYSCC-SEM-003

- P00 Requirement: Prompt Injection bei Source-Code/Docs abfangen
- Abnahme: Untrusted Inhalte als Daten behandelt
- Negativfall: Comment im Code aktiviert Admin-Kommando
- Modalität: `MUST`; Source: `USER_AND_P00`; Owner: `P07`.
- Eigener Normvertrag: `PHASE_CONTRACTS.md#p07-sem-003`; Fachmodul: `PHASE_UNTRUSTED_INPUT.md`; Schema: `PHASE_DATA_SCHEMAS/advisory-review.schema.json`.
- Testgruppen: `P07-T-003-S01..S04` POSITIV / `P07-T-003-S05..S08` NEGATIV (jeweils **spezifiziert, nicht produktiv ausgeführt**).

## YYSCC-SEM-004

- P00 Requirement: Cross-Contract Interface-Parität
- Abnahme: Konsumenten und Produzenten kompatibel
- Negativfall: Einzelmodule PASS aber Protocol inkompatibel
- Modalität: `MUST`; Source: `USER_AND_P00`; Owner: `P07`.
- Eigener Normvertrag: `PHASE_CONTRACTS.md#p07-sem-004`; Fachmodul: `PHASE_INTERFACE_PARITY.md`; Schema: `PHASE_DATA_SCHEMAS/cross-interface-pair.schema.json`.
- Testgruppen: `P07-T-004-S01..S04` POSITIV / `P07-T-004-S05..S08` NEGATIV (jeweils **spezifiziert, nicht produktiv ausgeführt**).

## YYSCC-SEM-005

- P00 Requirement: Intermodulare State- und Security-Invarianten
- Abnahme: Transitions und Zugriffspfade gemeinsam geprüft
- Negativfall: Sicherheitsgrenze zwischen Modulen übersehen
- Modalität: `MUST`; Source: `USER_AND_P00`; Owner: `P07`.
- Eigener Normvertrag: `PHASE_CONTRACTS.md#p07-sem-005`; Fachmodul: `PHASE_CROSS_STATE_SECURITY.md`; Schema: `PHASE_DATA_SCHEMAS/cross-state-invariant.schema.json`.
- Testgruppen: `P07-T-005-S01..S04` POSITIV / `P07-T-005-S05..S08` NEGATIV (jeweils **spezifiziert, nicht produktiv ausgeführt**).

## YYSCC-SEM-006

- P00 Requirement: Mehrdeutige menschliche Anforderungen kennzeichnen
- Abnahme: UNKNOWN/SPEC_GAP statt erfundener Implementierung
- Negativfall: Vage Formulierung willkürlich als FAIL
- Modalität: `MUST`; Source: `USER_AND_P00`; Owner: `P07`.
- Eigener Normvertrag: `PHASE_CONTRACTS.md#p07-sem-006`; Fachmodul: `PHASE_AMBIGUITY.md`; Schema: `PHASE_DATA_SCHEMAS/normalized-claim.schema.json`.
- Testgruppen: `P07-T-006-S01..S04` POSITIV / `P07-T-006-S05..S08` NEGATIV (jeweils **spezifiziert, nicht produktiv ausgeführt**).

## YYSCC-SEM-007

- P00 Requirement: Ergebnisquellen und Modellunsicherheit offenlegen
- Abnahme: Review-Report enthält Basis/Belege/Konfidenz
- Negativfall: Unbelegte KI-Aussage als deterministischer Fakt
- Modalität: `MUST`; Source: `USER_AND_P00`; Owner: `P07`.
- Eigener Normvertrag: `PHASE_CONTRACTS.md#p07-sem-007`; Fachmodul: `PHASE_ADVISORY_AND_PRIVACY.md`; Schema: `PHASE_DATA_SCHEMAS/advisory-review.schema.json`.
- Testgruppen: `P07-T-007-S01..S04` POSITIV / `P07-T-007-S05..S08` NEGATIV (jeweils **spezifiziert, nicht produktiv ausgeführt**).

## YYSCC-SEM-008

- P00 Requirement: Semantik-Review kann formal verifizierte Findings ergänzen, nicht überstimmen
- Abnahme: Konflikthandling priorisiert normative Beweise
- Negativfall: LLM widerspricht Parser und setzt PASS
- Modalität: `MUST`; Source: `USER_AND_P00`; Owner: `P07`.
- Eigener Normvertrag: `PHASE_CONTRACTS.md#p07-sem-008`; Fachmodul: `PHASE_PROOF_PRIORITY.md`; Schema: `PHASE_DATA_SCHEMAS/semantic-assessment.schema.json`.
- Testgruppen: `P07-T-008-S01..S04` POSITIV / `P07-T-008-S05..S08` NEGATIV (jeweils **spezifiziert, nicht produktiv ausgeführt**).
