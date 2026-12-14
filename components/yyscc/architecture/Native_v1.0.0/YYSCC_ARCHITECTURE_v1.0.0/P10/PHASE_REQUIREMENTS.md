---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---

# P10 – Pflichtanforderungen aus unveränderter P00
Alle Anforderungen sind `MUST`, Status `ARCHITECTURE_SPECIFIED_NOT_IMPLEMENTED`. Jede akzeptierte Norm wird durch eines der elf P10-Owner-Dokumente ausgearbeitet.

## YYSCC-INT-001 – Öffentliche, dokumentierte CLI-Ein- und Ausgaben
- Source: `P00/registries/requirements.json` · Vertrags-ID `P10-INT-001`.
- Acceptance: Command, Exitcode, stdout/stderr sowie Pfade neutral.
- Negative test: Tool hängt an einem CI-Anbieter.
- Owner: `PHASE_CLI_PROTOCOL.md`; Tests: `TEST-P10-001-P01..P04`, `TEST-P10-001-N01..N04`.

## YYSCC-INT-002 – Stabile JSON-Reportformatversion
- Source: `P00/registries/requirements.json` · Vertrags-ID `P10-INT-002`.
- Acceptance: Schema und Versionsmigration definiert.
- Negative test: Breaking Change ohne schema_version.
- Owner: `PHASE_JSON_AND_VERSIONING.md`; Tests: `TEST-P10-002-P01..P04`, `TEST-P10-002-N01..N04`.

## YYSCC-INT-003 – SARIF als optionales kompatibles Finding-Exportformat
- Source: `P00/registries/requirements.json` · Vertrags-ID `P10-INT-003`.
- Acceptance: Formatmapping spezifiziert Verlusthinweise.
- Negative test: SARIF allein behauptet vollständigen Evidence-Graph.
- Owner: `PHASE_SARIF_MAPPING.md`; Tests: `TEST-P10-003-P01..P04`, `TEST-P10-003-N01..N04`.

## YYSCC-INT-004 – JUnit XML optionaler Testexport
- Source: `P00/registries/requirements.json` · Vertrags-ID `P10-INT-004`.
- Acceptance: Kein Verlust von Gate-Meta ohne Companion Manifest.
- Negative test: Test-XML ersetzt Spec-Contract-Bericht.
- Owner: `PHASE_JUNIT_MAPPING.md`; Tests: `TEST-P10-004-P01..P04`, `TEST-P10-004-N01..N04`.

## YYSCC-INT-005 – Markdown/HTML-Reports für Menschen
- Source: `P00/registries/requirements.json` · Vertrags-ID `P10-INT-005`.
- Acceptance: Defensives Escaping und maschinenlesbarer Ursprung.
- Negative test: Report injiziert HTML/JS aus Source.
- Owner: `PHASE_HUMAN_RENDERING.md`; Tests: `TEST-P10-005-P01..P04`, `TEST-P10-005-N01..N04`.

## YYSCC-INT-006 – CI/CD als Consumer mit Blocking-Exitcode
- Source: `P00/registries/requirements.json` · Vertrags-ID `P10-INT-006`.
- Acceptance: Pass/block/error exit code kontrahiert.
- Negative test: Externe CI ignoriert Exitcode ohne Warnung.
- Owner: `PHASE_CI_ENFORCEMENT.md`; Tests: `TEST-P10-006-P01..P04`, `TEST-P10-006-N01..N04`.

## YYSCC-INT-007 – Capability-basierte Plugins und Adapter
- Source: `P00/registries/requirements.json` · Vertrags-ID `P10-INT-007`.
- Acceptance: Manifest, Probe, Version, Isolation, Priorität.
- Negative test: Plugin ohne Capability deckt Pflichtkriterium.
- Owner: `PHASE_ADAPTER_EXTENSION.md`; Tests: `TEST-P10-007-P01..P04`, `TEST-P10-007-N01..N04`.

## YYSCC-INT-008 – Kein erforderlicher Server oder persistente Datenbank
- Source: `P00/registries/requirements.json` · Vertrags-ID `P10-INT-008`.
- Acceptance: Filesystem- und stdio-Usecase vollständig.
- Negative test: Remote-Anmeldung für CLI-Pflicht.
- Owner: `PHASE_OFFLINE_LOCAL.md`; Tests: `TEST-P10-008-P01..P04`, `TEST-P10-008-N01..N04`.

## YYSCC-INT-009 – Optionale API transports-neutral
- Source: `P00/registries/requirements.json` · Vertrags-ID `P10-INT-009`.
- Acceptance: Versionierte Request/Response-Semantik.
- Negative test: Plattformspezifische Auth im Core.
- Owner: `PHASE_API_TRANSPORT.md`; Tests: `TEST-P10-009-P01..P04`, `TEST-P10-009-N01..N04`.

## YYSCC-INT-010 – Integritätsbewusster Import fremder Evidence
- Source: `P00/registries/requirements.json` · Vertrags-ID `P10-INT-010`.
- Acceptance: Provenienzprüfung vor Aggregation.
- Negative test: Fremder JSON-PASS ungeprüft übernommen.
- Owner: `PHASE_FOREIGN_EVIDENCE.md`; Tests: `TEST-P10-010-P01..P04`, `TEST-P10-010-N01..N04`.

## YYSCC-INT-011 – Offline-Export und Portabilität
- Source: `P00/registries/requirements.json` · Vertrags-ID `P10-INT-011`.
- Acceptance: Report mit referenziertem Manifest und ausreichendem Kontext.
- Negative test: Nur Vendor-Dashboard erlaubt Audit.
- Owner: `PHASE_EXPORT_BUNDLE.md`; Tests: `TEST-P10-011-P01..P04`, `TEST-P10-011-N01..N04`.
