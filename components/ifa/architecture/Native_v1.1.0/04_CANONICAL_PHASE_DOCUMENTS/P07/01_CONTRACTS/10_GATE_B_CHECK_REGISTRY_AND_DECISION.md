---
id: ifa.p07.10
phase: P07
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06
requirement_anchors: [IFA-DOC-005, IFA-DOC-006, IFA-DOC-007, IFA-DOC-009, IFA-DOC-011]
language: de
---

# P07.10 — GATE_B_CHECK_REGISTRY_AND_DECISION

**Geltungsbereich:** Verbindlicher Architektur- und Übergabevertrag. Keine tatsächliche IFA-Implementierung, KI-Inferenz, Codeausführung oder erfolgreiche produktive Dokumentenabnahme wird behauptet. Bei Widerspruch haben P00 und die jeweils zuständigen P01–P06-Verträge Vorrang; eine neue normative Produktentscheidung darf P07 nicht stillschweigend setzen.

## Gate-B-Checkphasen
| Check | Class | Erfolgsbedingung | Fehlerstatus |
|---|---|---|---|
| B-01 | Input | P05-Plan und P06-Gate-A-Approval CURRENT und konsistent | BLOCKED |
| B-02 | Transport | sichere, vollständige, eindeutig zugeordnete 3er-Rückgabe | FAILED/BLOCKED |
| B-03 | Identity | Package, Doc-IDs, Counts und Work Units exakt P05 | FAILED |
| B-04 | AGENTS | Frozen Scopes, Prerequisites, Unit Manifest, 1-Unit-Aufruf, Guards | FAILED / NEEDS_REVIEW |
| B-05 | CONTEXT | minimal vollständige Yin/Yang-Slices, Ownership, Quellenmanifest, resolving refs | FAILED / BLOCKED |
| B-06 | ACCEPTANCE | alle Signals, Tests, Must-Not-Change, source-backed Criteria | FAILED / NEEDS_REVIEW |
| B-07 | Cross Docs | drei Doc-Inhalte sind untereinander identitäts-/aufgaben-/abnahme-konsistent | FAILED |
| B-08 | Model Independence | dieselben kanonischen Docs für alle Zielmodelle, nur Prompt-Overlays | FAILED |
| B-09 | Semantic | Autorisierter Review zu unklarer Semantik, fehlender oder neuer Produktbedeutung | NEEDS_REVIEW |
| B-10 | Freshness | aktuelle Source-Refs/Hashes, positive P03 Transaction/Journal Guards | BLOCKED/STALE |
| B-11 | Evidence | Report pro Pflichtprüfung mit tatsächlichem Status; kein falsches PASSED | NEEDS_REVIEW/FAILED |
| B-12 | Approval | nach erfolgreicher Prüfung ausdrückliche autorisierte Freigabe auf Report+Bytes | PENDING/REJECTED |

## Aggregationsregeln
Ein Gate-B-Report hat für jeden Pflichtcheck `PASSED`, `FAILED`, `BLOCKED`, `NEEDS_REVIEW` oder `NOT_RUN`, mit Check-Version, Source-/Document-Refs und ggf. `finding_ids`. `NOT_RUN` ist niemals PASS. `FAILED` hat Vorrang vor `NEEDS_REVIEW`, `BLOCKED` bei fehlenden Pflichtinputs, `STALE` kennzeichnet nicht mehr aktuelle Kandidaten. Ein structural PASS kann als Zwischenzustand angezeigt werden, darf aber nicht `DOCS_APPROVED` auslösen. `DOCS_APPROVED` benötigt ein aktuelles, alle Pflichtchecks belegendes positives Reportobjekt und einen zuständigen Human-Approval-Ledger-Eintrag.

## Semantische Verifikation und Grenzen
Ohne eigene KI-Analyse kann die IFA strukturelle/evidenzgebundene Regeln deterministisch prüfen: Pflichtsektionen, IDs, Mengen, Coverage-Matrix, Hashes, vorliegende Pflichttexte, Quellpfade, Quellrevisionen, Referenzen, Tests und Work-Unit-Graph. Rein semantische Äquivalenz zwischen freier Prosa und Genesis/Yin/Yang ist **nicht** deterministisch garantiert. Deshalb: bei zweifelhafter Bedeutungsabdeckung → `NEEDS_REVIEW`; ein Nutzer kann eine begründete Review dokumentieren und die tatsächliche prüfbare Pflichtabdeckung bestätigen, aber ein Review kann fehlende Pflichtbytes oder veraltete Source-Hashes nicht übersteuern.

## Report- und Auditbindung
Report hängt an `project_id`, `package_id`, `attempt_id`, `source_snapshot_id`, `p05_package_plan_revision`, `p06_gate_a_report_id`, `p06_approval_id`, `docs_digest`, `mandatory_check_results[]`, `semantic_review_refs[]`, `open_finding_ids[]`, `algorithm_version` und dem **Digest des kanonisch serialisierten Reportkörpers ohne Digestfeld**. Das Prüfprotokoll wird transaktional an P03 Journal gebunden; historische Reports bleiben sichtbar.

## Zusätzliche Negativprüfungen
Mindestens: fehlendes `ACCEPTANCE.md`; doppelte Work Unit; extra Scope; erdachte Testpflicht; unauflösbarer Supporting Slice; P06 stale; P05 Planrevision geändert; anderer Provider schreibt neue kanonische Regeln; `manual_checked=true` mit `verification=PASSED`; „Tests bestanden“ ohne Evidence; doc-spezifische Release-Freigabe. Alle diese Fälle dürfen nicht genehmigt werden.
