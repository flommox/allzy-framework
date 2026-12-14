---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---

## Verbindliche Owner-Matrix

| Requirement | P00-Vorgabe | P10-normativer Vertrag | Owner-Dokument |
|---|---|---|---|
| YYSCC-INT-001 | Öffentliche, dokumentierte CLI-Ein- und Ausgaben | P10-INT-001 | `PHASE_CLI_PROTOCOL.md` |
| YYSCC-INT-002 | Stabile JSON-Reportformatversion | P10-INT-002 | `PHASE_JSON_AND_VERSIONING.md` |
| YYSCC-INT-003 | SARIF als optionales kompatibles Finding-Exportformat | P10-INT-003 | `PHASE_SARIF_MAPPING.md` |
| YYSCC-INT-004 | JUnit XML optionaler Testexport | P10-INT-004 | `PHASE_JUNIT_MAPPING.md` |
| YYSCC-INT-005 | Markdown/HTML-Reports für Menschen | P10-INT-005 | `PHASE_HUMAN_RENDERING.md` |
| YYSCC-INT-006 | CI/CD als Consumer mit Blocking-Exitcode | P10-INT-006 | `PHASE_CI_ENFORCEMENT.md` |
| YYSCC-INT-007 | Capability-basierte Plugins und Adapter | P10-INT-007 | `PHASE_ADAPTER_EXTENSION.md` |
| YYSCC-INT-008 | Kein erforderlicher Server oder persistente Datenbank | P10-INT-008 | `PHASE_OFFLINE_LOCAL.md` |
| YYSCC-INT-009 | Optionale API transports-neutral | P10-INT-009 | `PHASE_API_TRANSPORT.md` |
| YYSCC-INT-010 | Integritätsbewusster Import fremder Evidence | P10-INT-010 | `PHASE_FOREIGN_EVIDENCE.md` |
| YYSCC-INT-011 | Offline-Export und Portabilität | P10-INT-011 | `PHASE_EXPORT_BUNDLE.md` |

Alle 11 P10-Contracts sind MUST. `PASS` darf ausschließlich durch P04/P08-qualifizierte Quellen entstehen. Die Vertragsnamen/IDs sind P10-eigene Architektur-IDs, keine neu zu P00 hinzugefügten Requirements.

## P10-INT-001 — Öffentliche, dokumentierte CLI-Ein- und Ausgaben
**P00-Anker:** `YYSCC-INT-001` · **MUST** · **Normativer Owner:** `PHASE_CLI_PROTOCOL.md`
**Pflichtabnahme:** Command, Exitcode, stdout/stderr sowie Pfade neutral.
**Verbotener Negativpfad:** Tool hängt an einem CI-Anbieter.
**Konkrete Verifikation:** `TEST-P10-001-P01` … `P04`, `TEST-P10-001-N01` … `N04`. 
Die Quelldokumentation ist normativ. Keine fremde Phase darf die Gate- oder Evidence-Ownership dieses Vertrags überschreiben.

## P10-INT-002 — Stabile JSON-Reportformatversion
**P00-Anker:** `YYSCC-INT-002` · **MUST** · **Normativer Owner:** `PHASE_JSON_AND_VERSIONING.md`
**Pflichtabnahme:** Schema und Versionsmigration definiert.
**Verbotener Negativpfad:** Breaking Change ohne schema_version.
**Konkrete Verifikation:** `TEST-P10-002-P01` … `P04`, `TEST-P10-002-N01` … `N04`. 
Die Quelldokumentation ist normativ. Keine fremde Phase darf die Gate- oder Evidence-Ownership dieses Vertrags überschreiben.

## P10-INT-003 — SARIF als optionales kompatibles Finding-Exportformat
**P00-Anker:** `YYSCC-INT-003` · **MUST** · **Normativer Owner:** `PHASE_SARIF_MAPPING.md`
**Pflichtabnahme:** Formatmapping spezifiziert Verlusthinweise.
**Verbotener Negativpfad:** SARIF allein behauptet vollständigen Evidence-Graph.
**Konkrete Verifikation:** `TEST-P10-003-P01` … `P04`, `TEST-P10-003-N01` … `N04`. 
Die Quelldokumentation ist normativ. Keine fremde Phase darf die Gate- oder Evidence-Ownership dieses Vertrags überschreiben.

## P10-INT-004 — JUnit XML optionaler Testexport
**P00-Anker:** `YYSCC-INT-004` · **MUST** · **Normativer Owner:** `PHASE_JUNIT_MAPPING.md`
**Pflichtabnahme:** Kein Verlust von Gate-Meta ohne Companion Manifest.
**Verbotener Negativpfad:** Test-XML ersetzt Spec-Contract-Bericht.
**Konkrete Verifikation:** `TEST-P10-004-P01` … `P04`, `TEST-P10-004-N01` … `N04`. 
Die Quelldokumentation ist normativ. Keine fremde Phase darf die Gate- oder Evidence-Ownership dieses Vertrags überschreiben.

## P10-INT-005 — Markdown/HTML-Reports für Menschen
**P00-Anker:** `YYSCC-INT-005` · **MUST** · **Normativer Owner:** `PHASE_HUMAN_RENDERING.md`
**Pflichtabnahme:** Defensives Escaping und maschinenlesbarer Ursprung.
**Verbotener Negativpfad:** Report injiziert HTML/JS aus Source.
**Konkrete Verifikation:** `TEST-P10-005-P01` … `P04`, `TEST-P10-005-N01` … `N04`. 
Die Quelldokumentation ist normativ. Keine fremde Phase darf die Gate- oder Evidence-Ownership dieses Vertrags überschreiben.

## P10-INT-006 — CI/CD als Consumer mit Blocking-Exitcode
**P00-Anker:** `YYSCC-INT-006` · **MUST** · **Normativer Owner:** `PHASE_CI_ENFORCEMENT.md`
**Pflichtabnahme:** Pass/block/error exit code kontrahiert.
**Verbotener Negativpfad:** Externe CI ignoriert Exitcode ohne Warnung.
**Konkrete Verifikation:** `TEST-P10-006-P01` … `P04`, `TEST-P10-006-N01` … `N04`. 
Die Quelldokumentation ist normativ. Keine fremde Phase darf die Gate- oder Evidence-Ownership dieses Vertrags überschreiben.

## P10-INT-007 — Capability-basierte Plugins und Adapter
**P00-Anker:** `YYSCC-INT-007` · **MUST** · **Normativer Owner:** `PHASE_ADAPTER_EXTENSION.md`
**Pflichtabnahme:** Manifest, Probe, Version, Isolation, Priorität.
**Verbotener Negativpfad:** Plugin ohne Capability deckt Pflichtkriterium.
**Konkrete Verifikation:** `TEST-P10-007-P01` … `P04`, `TEST-P10-007-N01` … `N04`. 
Die Quelldokumentation ist normativ. Keine fremde Phase darf die Gate- oder Evidence-Ownership dieses Vertrags überschreiben.

## P10-INT-008 — Kein erforderlicher Server oder persistente Datenbank
**P00-Anker:** `YYSCC-INT-008` · **MUST** · **Normativer Owner:** `PHASE_OFFLINE_LOCAL.md`
**Pflichtabnahme:** Filesystem- und stdio-Usecase vollständig.
**Verbotener Negativpfad:** Remote-Anmeldung für CLI-Pflicht.
**Konkrete Verifikation:** `TEST-P10-008-P01` … `P04`, `TEST-P10-008-N01` … `N04`. 
Die Quelldokumentation ist normativ. Keine fremde Phase darf die Gate- oder Evidence-Ownership dieses Vertrags überschreiben.

## P10-INT-009 — Optionale API transports-neutral
**P00-Anker:** `YYSCC-INT-009` · **MUST** · **Normativer Owner:** `PHASE_API_TRANSPORT.md`
**Pflichtabnahme:** Versionierte Request/Response-Semantik.
**Verbotener Negativpfad:** Plattformspezifische Auth im Core.
**Konkrete Verifikation:** `TEST-P10-009-P01` … `P04`, `TEST-P10-009-N01` … `N04`. 
Die Quelldokumentation ist normativ. Keine fremde Phase darf die Gate- oder Evidence-Ownership dieses Vertrags überschreiben.

## P10-INT-010 — Integritätsbewusster Import fremder Evidence
**P00-Anker:** `YYSCC-INT-010` · **MUST** · **Normativer Owner:** `PHASE_FOREIGN_EVIDENCE.md`
**Pflichtabnahme:** Provenienzprüfung vor Aggregation.
**Verbotener Negativpfad:** Fremder JSON-PASS ungeprüft übernommen.
**Konkrete Verifikation:** `TEST-P10-010-P01` … `P04`, `TEST-P10-010-N01` … `N04`. 
Die Quelldokumentation ist normativ. Keine fremde Phase darf die Gate- oder Evidence-Ownership dieses Vertrags überschreiben.

## P10-INT-011 — Offline-Export und Portabilität
**P00-Anker:** `YYSCC-INT-011` · **MUST** · **Normativer Owner:** `PHASE_EXPORT_BUNDLE.md`
**Pflichtabnahme:** Report mit referenziertem Manifest und ausreichendem Kontext.
**Verbotener Negativpfad:** Nur Vendor-Dashboard erlaubt Audit.
**Konkrete Verifikation:** `TEST-P10-011-P01` … `P04`, `TEST-P10-011-N01` … `N04`. 
Die Quelldokumentation ist normativ. Keine fremde Phase darf die Gate- oder Evidence-Ownership dieses Vertrags überschreiben.
