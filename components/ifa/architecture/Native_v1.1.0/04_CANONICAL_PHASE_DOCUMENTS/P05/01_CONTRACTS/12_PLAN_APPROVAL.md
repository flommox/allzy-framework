---
id: ifa.p05.12
phase: P05
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04
requirement_anchors: IFA-GEN-009, IFA-GEN-010, IFA-GEN-011, IFA-GEN-012
language: de
---

# P05.12 — Plan Approval

**Normstatus:** Verbindlicher P05-Architekturvertrag; kein implementiertes System und keine autorisierte KI-Ausführung. P00 ist unveränderliche höhere Quelle, P01–P04 sind konsumierte, nicht überschreibbare Vorphasen.


## 1. Vier voneinander getrennte Freigabeobjekte
1. `GENESIS_SOURCE_VERIFIED`: Genesis Master vorhanden, Source-Status/Hash/Review erfolgreich.
2. `SEGMENTATION_REVIEWED`: Blockplan enthält prüfbare Genesis-Abdeckung, Tree- und Source-IDs.
3. `MODULE_PLAN_APPROVED`: Owner-/Submodul-/Dependency-Plan geprüft und fachlich genehmigt.
4. `PACKAGE_PLAN_APPROVED`: Package-/Work-Unit-Plan aus externer Quelle, referenziert genehmigte Module, Risikoentscheidungen und Abhängigkeiten.

Diese Status sind fachliche Stage-Akzeptanzen, keine neuen P03-Statusachsen. Technisch werden sie als `approval_record` mit `scope`, `gate`, `review_report_ref`, `source_snapshot`, `actor`/`timestamp`, `status`, unveränderlichem Digest und Journal event abgebildet. Die P03-Enums bleiben unverändert. Ein `PASSED` aus Schema-Validierung ohne menschlichen Approval reicht nicht.

## 2. Prüfgate vor der Spezifikation
`P05_REVIEW_REPORT`: `checked_inputs`, `schema_findings`, `coverage_findings`, `dependency_findings`, `ownership_findings`, `authority_findings`, `unresolved_issues`, `technical_status=PASSED|FAILED|BLOCKED|NEEDS_REVIEW`, `approval_status=...`, `stage`. `PACKAGE_PLAN_APPROVED` kann erst `SPECIFICATION_TASK` (P06) freischalten. In P03 wird ein Planungs-Handoff mit `stage=MODULARIZATION_TASK` und P05 `task_kind=PACKAGE_PLAN` abgelegt; die P03-Handoff-Enum darf nicht erweitert werden. P05-Reviews verwenden einen P03-scoped `PROJECT`-Report/Approval, dessen `scope_ref` zwingend die konkrete P05-Stufe/Revision benennt; er bedeutet **keine finale Project/Release-Abnahme**. Ein verlorener Scope oder fehlender source hash bleibt blockiert.

## 3. Toleranz und Waiver
Nicht blockierende offene Fragen sind nur zulässig, wenn sie als `OPEN_QUESTION` mit Owner und Impact dokumentiert sind und keine zwingenden Sicherheits-/Funktionsannahmen verdecken. Ein Waiver muss Regel-ID, Begründung, verantwortlichen menschlichen Actor, Geltungsbereich, Revision und Ablauf/Stale-Bedingung enthalten. Waiver kann weder fehlende Originalbytes ersetzen noch einen Source-Hash-Mismatch zulässig machen.

## 4. Negative Transitions
Keine direkte Abkürzung `GENESIS_SOURCE_VERIFIED → SPEC_APPROVED` und kein `SEGMENTATION_REVIEWED → IMPLEMENTATION_DOCS_APPROVED`. Kein `PLAN_APPROVED` bei `FAILED`/`BLOCKED`, alter SourceRevision, ungeklärten primären Owners, fehlenden Prerequisites, offenem Zyklus oder ungeprüftem Projektplattform-Widerspruch. Manuelle Checkliste ist ausschließlich Work-Progress.

## 5. Korrekturschleife
Findings als unveränderbarer Report; App erstellt Korrektur-Handoff mit SourceRef/ExpectedOutcome/Constraint `do not modify unrelated approved scopes`. Externes Modell korrigiert, neue CandidateRevision, erneute Review. Ein neues Ergebnis überschreibt alte freigegebene Originalbytes niemals.

## 6. Übergabevertrag an P06
`approved_genesis_snapshot_id`, `approved_segmentation_revision`, `approved_modularization_revision`, `approved_package_plan_revision`, Coverage-/Owner-/Dependency-Graph, Risiko-/Template-Plan, blocking/waived issues und konkrete source/evidence refs. Sind Template-Binärquellen (Yin/Yang) nicht vorhanden, darf P06 nicht starten. Kein Yin/Yang wird hier bereits als erstellt oder geprüft ausgegeben.

## 7. Nichtbehauptungen
P05 enthält die vollständige Designbeschreibung und Testbeispiele, aber **keine implementierte UI**, keine Laufzeit-Importmaschine, keine automatisch ausgeführte LLM-Aufgabe und keine produktiv ausgeführte semantische Abnahme.
