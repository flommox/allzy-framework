# P02 – Requirements und formale Nachweise

Die elf folgenden Requirements sind unverändert der P00 entnommen und besitzen eine eindeutige normative P02-Fundstelle sowie acht geplante Architekturtestfälle. Die Planfälle wurden **nicht ausgeführt**.

## YYSCC-SPC-001 – Versionierter Spec-Baseline-Lock

**Norm:** `MUST` · **P00-Owner:** `P02` · **Abnahme:** Yin/Yang/Policy/Manifest-Hashes zusammen eingefroren · **Negativfall:** Spec während Lauf geändert ohne Invalidierung

**Normative Orte:** `PHASE_CONTRACTS.md#p02-bc-001`, `PHASE_BASELINE_LOCK_AND_CHANGE.md`, `PHASE_DATA_SCHEMAS/baseline-lock.schema.json`. **Tests:** `P02-T-001-S01`–`P02-T-001-S08`. **Negativ-Fixture:** `EXAMPLES/negative/baseline-wrong-lock-digest.invalid.json`.

## YYSCC-SPC-002 – Stabile eindeutige Contract-IDs

**Norm:** `MUST` · **P00-Owner:** `P02` · **Abnahme:** Doppel-ID abgewiesen und Migration nachvollziehbar · **Negativfall:** Zwei verschiedene Verträge teilen dieselbe ID

**Normative Orte:** `PHASE_CONTRACTS.md#p02-bc-002`, `PHASE_IDENTITY_AND_YIN_YANG_MAPPING.md`, `PHASE_DATA_SCHEMAS/contract-registry.schema.json`. **Tests:** `P02-T-002-S01`–`P02-T-002-S08`. **Negativ-Fixture:** `EXAMPLES/negative/registry-duplicate-contract.invalid.json`.

## YYSCC-SPC-003 – Yin-Intent zu Yang-Normreferenzen

**Norm:** `MUST` · **P00-Owner:** `P02` · **Abnahme:** Jedes normative Intent-Kriterium hat technisches Ziel · **Negativfall:** Yin-Pflicht ohne Yang-Anker

**Normative Orte:** `PHASE_CONTRACTS.md#p02-bc-003`, `PHASE_IDENTITY_AND_YIN_YANG_MAPPING.md`, `PHASE_DATA_SCHEMAS/yin-intent.schema.json`. **Tests:** `P02-T-003-S01`–`P02-T-003-S08`. **Negativ-Fixture:** `EXAMPLES/negative/yin-without-yang.invalid.json`, `EXAMPLES/negative/manifest-no-yang.invalid.json`.

## YYSCC-SPC-004 – Normative Yang-Bereiche vollständig interpretierbar

**Norm:** `MUST` · **P00-Owner:** `P02` · **Abnahme:** Schema/Logic/Error/State/Test/Trace-Gaps erkannt · **Negativfall:** Leere Pflichtfelder und TODO als gültig

**Normative Orte:** `PHASE_CONTRACTS.md#p02-bc-004`, `PHASE_APPLICABILITY_AND_FORMALIZATION.md`, `PHASE_DATA_SCHEMAS/yang-obligation.schema.json`. **Tests:** `P02-T-004-S01`–`P02-T-004-S08`. **Negativ-Fixture:** `EXAMPLES/negative/yang-empty-facets.invalid.json`.

## YYSCC-SPC-005 – Eindeutige Vertrags-Anwendbarkeit

**Norm:** `MUST` · **P00-Owner:** `P02` · **Abnahme:** Requirement enthält MUST, Scope und Applicability · **Negativfall:** Unklar, ob Verpflichtung gilt

**Normative Orte:** `PHASE_CONTRACTS.md#p02-bc-005`, `PHASE_APPLICABILITY_AND_FORMALIZATION.md`, `PHASE_DATA_SCHEMAS/applicability-expression.schema.json`. **Tests:** `P02-T-005-S01`–`P02-T-005-S08`. **Negativ-Fixture:** `EXAMPLES/negative/applicability-executable-code.invalid.json`.

## YYSCC-SPC-006 – Config-State-Input-Result-Schemas wo sinnvoll

**Norm:** `MUST` · **P00-Owner:** `P02` · **Abnahme:** Verpflichtende Schnittstellen parametrisiert und vollständig · **Negativfall:** Undefined Payload akzeptiert

**Normative Orte:** `PHASE_CONTRACTS.md#p02-bc-006`, `PHASE_APPLICABILITY_AND_FORMALIZATION.md`, `PHASE_DATA_SCHEMAS/yang-obligation.schema.json`. **Tests:** `P02-T-006-S01`–`P02-T-006-S08`. **Negativ-Fixture:** `EXAMPLES/negative/yang-empty-facets.invalid.json`.

## YYSCC-SPC-007 – Schema- und Contract-Version unabhängig

**Norm:** `MUST` · **P00-Owner:** `P02` · **Abnahme:** Versionsänderungen im Snapshot explizit · **Negativfall:** Alter Evidence-PASS für neue Contractrevision

**Normative Orte:** `PHASE_CONTRACTS.md#p02-bc-007`, `PHASE_BASELINE_LOCK_AND_CHANGE.md`, `PHASE_DATA_SCHEMAS/spec-manifest.schema.json`. **Tests:** `P02-T-007-S01`–`P02-T-007-S08`. **Negativ-Fixture:** `EXAMPLES/negative/baseline-wrong-lock-digest.invalid.json`.

## YYSCC-SPC-008 – Signierte oder verifizierbare Baseline-Provenienz

**Norm:** `MUST` · **P00-Owner:** `P02` · **Abnahme:** Hash- und Trust-Kontext deklariert · **Negativfall:** Hash ohne Provenienz als Besitzerbeweis

**Normative Orte:** `PHASE_CONTRACTS.md#p02-bc-008`, `PHASE_BASELINE_LOCK_AND_CHANGE.md`, `PHASE_DATA_SCHEMAS/baseline-lock.schema.json`. **Tests:** `P02-T-008-S01`–`P02-T-008-S08`. **Negativ-Fixture:** `EXAMPLES/negative/baseline-wrong-lock-digest.invalid.json`.

## YYSCC-SPC-009 – Docs-first Änderung bei Vertragskorrektur

**Norm:** `MUST` · **P00-Owner:** `P02` · **Abnahme:** Spec-Konflikte an Owner statt Code-Fix · **Negativfall:** Checker passt Spec stillschweigend dem Code an

**Normative Orte:** `PHASE_CONTRACTS.md#p02-bc-009`, `PHASE_BASELINE_LOCK_AND_CHANGE.md`, `PHASE_DATA_SCHEMAS/change-request.schema.json`. **Tests:** `P02-T-009-S01`–`P02-T-009-S08`. **Negativ-Fixture:** `EXAMPLES/negative/change-published-no-decision.invalid.json`.

## YYSCC-SPC-010 – Maschinenlesbare Invarianten und Fehlercodes

**Norm:** `MUST` · **P00-Owner:** `P02` · **Abnahme:** Validierung prüft Felder, Code/IDs und Definitionsbereich · **Negativfall:** Freitext-Regel als bewiesener Vertrag

**Normative Orte:** `PHASE_CONTRACTS.md#p02-bc-010`, `PHASE_APPLICABILITY_AND_FORMALIZATION.md`, `PHASE_DATA_SCHEMAS/verification-profile.schema.json`. **Tests:** `P02-T-010-S01`–`P02-T-010-S08`. **Negativ-Fixture:** `EXAMPLES/negative/verification-unknown-method.invalid.json`.

## YYSCC-SPC-011 – Geltende Pattern-Entscheidungen normativ referenzieren

**Norm:** `MUST` · **P00-Owner:** `P02` · **Abnahme:** Nur im Yang als Pflicht markierte Regeln prüfbar · **Negativfall:** LLM wählt anderes Pattern während Prüfung

**Normative Orte:** `PHASE_CONTRACTS.md#p02-bc-011`, `PHASE_IDENTITY_AND_YIN_YANG_MAPPING.md`, `PHASE_DATA_SCHEMAS/yang-obligation.schema.json`. **Tests:** `P02-T-011-S01`–`P02-T-011-S08`. **Negativ-Fixture:** `EXAMPLES/negative/yang-empty-facets.invalid.json`.

