---
id: ifa.p09.11
phase: P09
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07_P08
requirement_anchors: [IFA-COD-007, IFA-COD-011, IFA-COD-012]
language: de
---

# P09.11 — Korrektur, Scope-Change, Impact & Wiederaufnahme

**Normstatus:** Dies ist ein normativer P09-Architekturvertrag. Keine IFA-Implementierung, KI-Inferenz, Build-, Test- oder Fremdcodeausführung ist nachgewiesen. P00 bleibt höchste Baseline, P01–P08 bleiben unveränderte fachliche Owner. Unbelegte semantische Aussagen sind nicht automatisch verifizierbar; fehlende Pflichtbelege blockieren einen positiven Gate-C-Befund.

## Repair ohne Architekturerfindung
Bei Nicht-PASS wird aus konkreten `finding_ids[]`/Check-Codes ein `P09_REPAIR_HANDOFF` mit `project_id`, `package_id`, genau einer `work_unit_id`, `original_attempt_id`, `failed_report_id`, `source_snapshot_id`, `code_revision`, `allowed_change_scope[]`, `immutable_spec_docs_refs[]`, `failed_checks[]`, `required_evidence_refs[]`, `target_model_profile_ref`, `new_attempt_required=true` vorbereitet. Der Anwender kopiert/exportiert den Auftrag und lässt extern korrigieren. Kein eigener AI-Call, kein Toolskript-Run und keine Änderung kanonischer Specs.

## Change-Request statt heimlichem Fix
Wenn die Umsetzung nur durch neue fachliche Anforderungen, neue Owner, geänderte Yang-/Acceptance-Verträge oder unerlaubte Pfadänderungen möglich erscheint, ist das **kein Repair**, sondern `P09_CHANGE_REQUEST` an die zuständige fachliche Autorität. Die betroffene Unit erhält Blockstatus, bis ein Mensch neue Genesis-/P05-/P06-/P07-Versionen autorisiert und die nötigen früheren Gates erneut positiv durchlaufen wurden. Ein Agentenkommentar „required change“ ist nur Vorschlag, kein Änderungsbeschluss.

## Impact Graph
Source-/Plan-/Gate-A-/Gate-B-/Code-/Evidence-Veränderungen invalidieren selektiv die betroffenen Gate-C-Reports, Unit-Approvals, downstream Package-Closures und projektweite Integrationsnachweise. Reine Änderung eines Prompt-Renderings für zukünftige Attempts darf bereits genehmigte kanonische Dokumente nicht ohne Sourceänderung invalidieren. Retry-Metadaten, Quellbezüge und alte Reports bleiben vollständig erhalten.

## Kollisionsfälle
Unterschiedliche Codevarianten aus parallelen Modellen: getrennte Attempts/Branches; nicht automatisch zusammenfügen. Derselbe `handoff_id` mit widersprechendem `source_snapshot_id` wird als Konflikt abgewiesen. Ein Korrekturreturn darf nur die im Ursprung genehmigte Unit ändern; neue Unit als neue explizite Autoritätsentscheidung. Recovery nach Neustart setzt aus lokalem Journaleintrag fort und darf weder fehlende Evidence fingieren noch Gate C ohne vollständige Inputs fortsetzen.
