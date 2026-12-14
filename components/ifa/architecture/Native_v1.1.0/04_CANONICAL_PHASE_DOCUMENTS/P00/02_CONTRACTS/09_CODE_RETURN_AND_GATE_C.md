---
id: ifa.p00.09_code_return_and_gate_c
title: "P00.09 — Execution-/Work-Unit-Handoffs, Back-to-Code und Gate C"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.09 — Execution-/Work-Unit-Handoffs, Back-to-Code und Gate C

## 1. Externes Coding, interne Kontrolle

Die App versendet/erzeugt für jede ausdrücklich ausgewählte Work Unit einen Agent-Handoff mit freigegebenen `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md`, zutreffenden Yin/Yang-Slices, Quellmanifest, Source-/Repo-Baseline, erlaubtem Code-Scope, Prerequisite-Handoff und erwarteten Test-/Evidence-Slots. **Die App führt keine Builds, Tests, Skripte, KI-Modelle oder untrusted Code aus**. Der Agent bzw. Nutzer implementiert in einer separaten Umgebung; Rücklauf als Dateien/ZIP/Repository-Revision mit real zugänglichen Bytes, Diff, Testergebnis und Änderungsbeschreibung.

## 2. Anforderungen an externe Rückgabe

Pflicht/Bedarf je Unit:

- `handoff_id`, `package_id`, `work_unit_id`, `source_snapshot_id`, `implementation_revision`.
- `changed_files` mit Pfad/Content-Hash und Änderungsart (created/modified/deleted), Baseline/Commit optional.
- `implementation_summary`, `fulfilled_acceptance_ids`, `known_deviations`, `unresolved_questions`.
- Extern erzeugte `test_evidence` mit Testname, Kommando/Tool (nur aufgezeichnet, **nicht** durch App gestartet), Scope, Zeitpunkt, Environment, Version, Exit Code, Logdigest, Ergebnis, ggf. Screenshot/Report/CI-Link mit tatsächlichem Zugriff.
- Nachweis keine out-of-scope Files verändert oder begründeter und freigegebener Scope-Change-Antrag.
- `evidence_provenance` (woher stammt Resultat), keine unbelegte Selbstbeschreibung als Runtime-Test.

Eine Rückgabe ohne Testnachweis kann importiert und statisch geprüft werden, aber niemals einen „alle Tests bestanden“-Gate-Status bekommen. Bereits existierende, durch externe Tools gelieferte maschinenlesbare Testreports sind Daten und dürfen syntaktisch validiert und mit Quelle verglichen werden. Codeausführung bleibt extern.

## 3. Gate C — Prüfungsgruppen

C1 Hash/Revision/Provenienz; C2 zulässige Datei-/Package-/Work-Unit-Grenzen; C3 statische Artefakt-/Schema-/Signatur-/Routing-/Contract-Map; C4 Traceability `Yang → code file → test evidence`; C5 Acceptance- und Completion-Signal-Coverage; C6 externe Test-Evidence auf Echtheit und Aktualität der angegebenen Umgebung soweit verifizierbar; C7 Invarianten, autorisierungsrelevante Auswirkungen, idempotency, Side-Effect-Boundary; C8 Integrations-/Cross-Package-Handovers; C9 offengelegte Fehlstellen/Abweichungen; C10 mänschlich/evidenzbasiert verantwortete fachliche Freigabe. C3/C7 können statisch **nur teilweise** entscheidbar sein; offene Punkte bleiben `NEEDS_REVIEW`.

Wichtig: Keine KI-Selbstbestätigung und kein Lintergebnis allein ersetzt Integration/Runtime/Sicherheit. `STATIC_CONFORMANCE_PASS` ≠ `VERIFIED_RUNTIME_PASS` ≠ `PACKAGE_ACCEPTED` ≠ `RELEASE_ACCEPTED`. Keine versteckte Vollfreigabe bei `TEST_NOT_RUN`, `EVIDENCE_MISSING`, `UNREACHABLE_REPO`, `SOURCE_STALE`, `UNRESOLVED_SECURITY_CASE` oder `CONTRACT_DRIFT`.

## 4. Work-Unit- und Package-Abschluss

Work Unit darf angenommen werden, wenn Prerequisites und genau ihre spezifizierten Completion Signals belegt sind, Pflicht-Tests/Evidence für genau diese Unit vorhanden, Scope unverändert oder human-approved change, und Gate C bestanden/authoritativ vollständig reviewed. Parallel Unit-Bearbeitung ist erlaubt, wenn vereinbarte Dependencies erfüllt und kein konkurrierender Source-Commit ungeklärt ist.

Package darf `PACKAGE_ACCEPTED` erhalten, wenn **alle** zugeordneten Units akzeptiert sind, Package-Level-Invarianten und Handovers bestanden, keine Blocker/Stale-Revisionen mehr vorhanden. Es darf keine neuen Package-Verpflichtungen erfinden, nur aus genehmigter Package-Planung aggregieren.

Projektabschluss erfordert zusätzlich Cross-Package-/Cross-Platform-Integrations-, Build-, Datenschutz-, Sicherheits- und Release-Evidenz gemäß den genehmigten Projektanforderungen. Fehlt der Gesamtintegrationsnachweis, lautet der Status `PACKAGE_COMPLETE_PROJECT_OPEN`, nie `FULL_PRODUCT_RELEASED`.

## 5. Korrektur-Loop

Fehlergruppen: `SOURCE/REVISION`, `MISSING_ARTIFACT`, `WRONG_SCOPE`, `CONTRACT_DRIFT`, `TEST_EVIDENCE`, `INTEGRATION`, `SECURITY`, `UNRESOLVED`. Handoff enthält nur betroffene Unit, relevanten Bericht und nötige Contract Slices; keine pauschale Neuschreibung bereits bestandener Units. Modellwechsel zur Reparatur erlaubt. Vorherige Revisionen bleiben nachvollziehbar und nicht automatisch überschrieben. Scope-Erweiterung verlangt Änderungsantrag zurück an menschliche Spezifikationshoheit und ggf. Gate A/B Wiederholung.

## 6. Grenzen der „automatischen Konformität“

Vollständige semantische Prüfung von beliebigem Quellcode ist durch reine Datei-/Metadatenanalyse nicht garantierbar. P00 normiert ehrliche Evidenzklassen und Check-Ergebnisse: `VERIFIED_BY_DETERMINISTIC_CHECK`, `PROVIDED_BY_EXTERNAL_TOOL`, `REVIEWED_BY_HUMAN`, `UNVERIFIED_ASSERTION`, `NOT_CHECKED`. Nur die beiden ersten mit gültiger Provenienz können spezifische maschinelle Assertions stützen; semantische Fachregeln benötigen zusätzliche legitime Reviewer. Der App-Status darf nur den nachweisbaren Umfang behaupten.
