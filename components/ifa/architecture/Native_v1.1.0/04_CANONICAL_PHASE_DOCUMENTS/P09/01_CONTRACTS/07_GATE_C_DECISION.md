---
id: ifa.p09.07
phase: P09
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07_P08
requirement_anchors: [IFA-COD-004, IFA-COD-005, IFA-COD-006, IFA-COD-008]
language: de
---

# P09.07 — Gate C – Checks, Decision, Report, Human Approval

**Normstatus:** Dies ist ein normativer P09-Architekturvertrag. Keine IFA-Implementierung, KI-Inferenz, Build-, Test- oder Fremdcodeausführung ist nachgewiesen. P00 bleibt höchste Baseline, P01–P08 bleiben unveränderte fachliche Owner. Unbelegte semantische Aussagen sind nicht automatisch verifizierbar; fehlende Pflichtbelege blockieren einen positiven Gate-C-Befund.

## Verbindliche Checkliste
| Check | Bedeutung | Scheitern / offen |
|---|---|---|
| C01 | Source und Freigaberevision aktuell | BLOCKED/STALE |
| C02 | Return-Ingest, Attribution, Files vollständig & sicher | BLOCKED |
| C03 | Code-Write-Scope und Eigentümer unverändert | FAILED |
| C04 | statische Yang-/API-/Datenschnittstellenprüfung soweit entscheidbar | FAILED/NEEDS_REVIEW |
| C05 | Yin/Yang/Docs/Code/Test-Traceability vollständig | FAILED |
| C06 | externe Pflicht-Testberichte gültig, aktuell und glaubwürdig | BLOCKED/NEEDS_REVIEW/FAILED |
| C07 | Security-/Side-Effect-/Failure-Invarianten nachgewiesen | FAILED/NEEDS_REVIEW |
| C08 | Upstream-/Downstream-Handovers prüfbar | FAILED/NEEDS_REVIEW |
| C09 | Abweichungen und offenen Fragen dokumentiert, keine Blocker | FAILED/NEEDS_REVIEW |
| C10 | autorisierte semantische Prüfung und Freigabe gegen konkreten Report | PENDING/REJECTED |

## Stufen und Aggregation
Jeder Check hat `check_id`, `result=PASSED|FAILED|BLOCKED|NEEDS_REVIEW|NOT_RUN`, `algorithm_version`, `evidence_refs[]`, `source_digest`, `finding_ids[]`; bei Reviews `actor_ref` und `reason` optional/verpflichtend nach Check-Typ. **Keine Mittelung/Mehrheitswahl.** Mindestens ein FAILED → Gate `FAILED`; fehlen Pflichtquellen oder Trust-Bindungen → `BLOCKED`; offene fachliche Aussage → `NEEDS_REVIEW`; nicht ausgeführte Pflichttests → `NOT_RUN`/`BLOCKED`. `PASSED` ist nur zulässig bei allen Pflichtchecks PASSED, aktueller Revision, gültiger extern nachgewiesener Pflicht-Testabdeckung und ohne offene Blocker. Menschliche Unit-Annahme folgt separat.

## Gate-C-Report
`P09_GATE_C_REPORT`: `report_id`, `project_id`, `package_id`, `work_unit_id`, `attempt_id`, `source_snapshot_id`, `implementation_revision`, `approved_spec_digest`, `approved_docset_digest`, `code_manifest_digest`, `check_results[]`, `test_evidence_ids[]`, `traceability_map_digest`, `findings[]`, `static_result`, `runtime_evidence_status`, `status`, `freshness`, `checked_at`, `algorithm_version`, `report_sha256`. Digest ist SHA-256 der kanonisch serialisierten Reportbytes **ohne** `report_sha256` mit domain separation `IFA-P09-GATE-C-REPORT-v1
`; Key-Sort UTF-8/keine Floats, Arrays in normierter Reihenfolge. Exakte Hash-Prüfung wird als Referenzvalidator geliefert.

## Semantik und Review
Die IFA entscheidet nicht beliebige Semantik automatisch. Bei unentscheidbaren Abschnitten `NEEDS_REVIEW` und source-bound fachliche Reviewer-Evidence; eine Checkbox darf nur `work_status` aktualisieren. Autorisierung des Reviewers folgt P03, nicht beliebigen eingehenden Claims. `Gate_C.status=PASSED` bedeutet nachgewiesene definierte Gate-C-Prüfbedingungen, **nicht** einen allgemeinen Produktionsrelease.

## Negative Assertions
Abzulehnen: `PASSED` mit Pflicht-`NOT_RUN`, nur Agent-Text „all tests pass“, fehlender Runtime-Beleg, geänderter Yang-Digest, ungeprüfter Remote-Link, falsche Work-Unit-ID, ungeklärter Scope-Change, offene Security Findings, nicht belegter Parent Commit und Report-Hash ohne passende Bytes.
