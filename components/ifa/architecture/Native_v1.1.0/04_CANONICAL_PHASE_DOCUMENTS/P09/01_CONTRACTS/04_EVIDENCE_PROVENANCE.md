---
id: ifa.p09.04
phase: P09
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07_P08
requirement_anchors: [IFA-COD-002, IFA-COD-005, IFA-COD-006]
language: de
---

# P09.04 — Externe Tests, Beweisklassen & Vertrauensgrenzen

**Normstatus:** Dies ist ein normativer P09-Architekturvertrag. Keine IFA-Implementierung, KI-Inferenz, Build-, Test- oder Fremdcodeausführung ist nachgewiesen. P00 bleibt höchste Baseline, P01–P08 bleiben unveränderte fachliche Owner. Unbelegte semantische Aussagen sind nicht automatisch verifizierbar; fehlende Pflichtbelege blockieren einen positiven Gate-C-Befund.

## Pflichtfelder pro Test-Evidence
Jeder spezifisch behauptete externe Lauf muss `evidence_id`, `test_ref`, `work_unit_id`, `run_id`, `producer_kind`, `tool_name`, `invocation_summary`, `environment_ref`, `source_revision`, `source_snapshot_id`, `started_at`, `finished_at`, `exit_code` soweit tatsächlich geliefert, `result`, `artifact_refs[]`, `artifact_digests[]`, `provenance_class`, `authenticity_status`, `verification_scope` und `reported_by_actor` dokumentieren. Bei nicht nachweisbarer Umgebung, fehlenden Dateien oder unauflösbaren CI-Verweisen wird die jeweilige Evidenz nicht als echte ausgeführte Pflichtprüfung gewertet.

## Klassen (P00 unverändert)
`VERIFIED_BY_DETERMINISTIC_CHECK` = App hat eine sichere, definierte Datei-/Schema-/Hash-/Relationprüfung selbst durchgeführt; dies sagt **nichts** über Code-Ausführung. `PROVIDED_BY_EXTERNAL_TOOL` = externer Lauf, dessen Umfang, Herkunft, zeitlicher und Source-Bezug soweit erforderlich durch Zugriff auf überprüfbare Primärartefakte belegt wurden. `REVIEWED_BY_HUMAN` = dokumentierte fachliche Bewertung mit Scope und Begründung; kann semantische Fragen beantworten, nicht fehlende technische Testergebnisse simulieren. `UNVERIFIED_ASSERTION` = Agenten-/Nutzertext ohne ausreichend belastbare Primärevidenz. `NOT_CHECKED` = nicht ausgeführt bzw. nicht verfügbar.

## Evidenzsicherheit
Ein importiertes JSON mit `result=PASS` ist nicht zwangsläufig gültig: Testberichtbytes und Versionsanker müssen überprüft werden, `result` muss mit tatsächlichen Exit-/Assertion-Werten konsistent sein, verifizierte Artefakt-Hashes vorhanden sein. Ein vom Agenten frei erfundener CI-Link oder Logdigest zählt nicht. Eine Unterschrift/Attestation ist optional starkes Provenienzinstrument, aber keine Pflicht für alle lokalen Tests; fehlende attestierte Identity verlangt eine ehrliche niedrigere Vertrauensklasse.

## Gate-C-Grenze
Pflicht-Testbeleg ohne verifizierbare Primärquelle → `EVIDENCE_MISSING`/`NEEDS_REVIEW` und niemals `VERIFIED_RUNTIME_PASS`. `NOT_RUN`, `TEST_NOT_RUN`, `UNVERIFIED_ASSERTION`, `SOURCE_STALE`, `UNREACHABLE_REPO` und offene Sicherheitsprobleme verhindern positiven Gate C. Ältere Laufbelege dürfen nur dann auf dieselbe Source-Revision angerechnet werden, wenn Environment und Scope noch gelten und der normative Contract die Wiederverwendung erlaubt. Zeitstempel allein sind kein Authentizitätsbeleg.

## Review und Rechte
Eine Menschentscheidung kann unklare semantische Abdeckung bewerten, ist aber keine stillschweigende Test-Ausnahme. Externe Testlogs können Secrets/PII enthalten; Import/Anzeige minimieren, Zugriff kontrollieren, nicht ohne Ziel-Consent exportieren. Die Application startet weder die dokumentierten Testkommandos noch ein CI- oder Containerprogramm.
