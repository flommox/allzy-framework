---
id: ifa.p06.12
phase: P06
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05
requirement_anchors: [IFA-YYA-001, IFA-YYA-003, IFA-YYA-011, IFA-YYA-012]
language: de
---

# P06.12 — REPAIR_APPROVAL_FREEZE_AND_P07_HANDOFF

**Normstatus:** Verbindlicher P06-Architekturvertrag. Keine Softwareimplementierung und kein erfolgreicher Laufzeit- oder KI-Test wird behauptet. Normative Vorphasen bleiben byteunverändert; diese Phase besitzt ausschließlich die Yin/Yang-Auftragserstellung, Eingangsprüfung, Gate-A-Abnahme, Reparatur und Übergabe an P07.

## Korrekturschleife
Ein fehlgeschlagener oder ungeklärter Check erzeugt eine deterministic `P06_REPAIR_REQUEST` mit `original_attempt_id`, `finding_ids[]`, `source_snapshot_id`, `fixed_scope_ids[]`, `allowed_change_boundary`, `required_inputs[]`, `expected_outputs[]`, `target_profile_ref` und `repair_prompt_ref`. Die App führt keine fachliche Korrektur aus; der Nutzer übergibt das ZIP/den Prompt extern, importiert das Ergebnis mit **neuer Attempt-ID** und vergleicht beide Versionsstände. Unveränderte bereits genehmigte Scopeanteile bleiben erhalten, soweit kein neuer Dependency-Impact entsteht.

## Review und menschliche Entscheidung
Eine Reviewoberfläche zeigt prüfbare Änderungen, fehlende Evidenz, unveränderliche Quellbezüge, Unklarheiten und explizite `APPROVE / REJECT / REQUEST_REPAIR`-Aktionen. Freigabe setzt `verification_status=PASSED`, `approval_status=PENDING`, `freshness_status=CURRENT`, alle P05-Plan-Approvals aktuell, rechtmäßige Template-Bytes verfügbar und alle verpflichtenden P06-Checks einschließlich autorisiertem semantischen Review abgeschlossen voraus. `APPROVE` schreibt autorisierten P03-Approval-/Journal-Eintrag und friert die **aktuelle Referenz**; historische Revisionen werden nicht modifiziert.

## Revisionswirkung
Nach Gate A erzeugt jede normative Genesis-/Plan-/Yin/Yang-Änderung eine neue CandidateRevision; betroffene Gate-A-Approvals werden nach P03-Impact-Graph stale/revoked, abhängige P07-/P09-Gates verlieren ihre Current-Freigabeberechtigung. Korrektur eines einzelnen Dokuments darf keine globale Projektfreigabe behaupten. Ein Modellwechsel ohne veränderten kanonischen Vertrag allein invalidiert Approved Specs nicht; eine neue Response muss separat geprüft werden.

## Übergabe an P07
Erst `SPEC_APPROVED` erlaubt **deterministischen** `APPROVED_SPECIFICATION_SNAPSHOT`/SpecIndex mit exakt den genehmigten Yin/Yang-Bytes, freigegebenem Plan-/WorkUnit-Referenzsatz, Source-/Template-/Review-/Approval-Hashes, Trace-/Owner-Graph und `current_freshness`. P07 darf nur die Implementation-Docs-Aufträge (`AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md`) daraus materialisieren lassen, niemals die Dateien durch IFA schreiben oder neue Work Units hinzufügen. Die Modellprofile sind separate Overlay-/Promptvarianten.

## Freigabesicherungen
- `SPEC_STRUCTURAL_PASS` niemals Gate-B-Start ohne semantische und menschliche Approval.
- Ein Repair-Waiver darf fehlende Pflichtbytes, fremde SourceIDs, ungültige Template-Rechte oder unzureichende Security-Absicherung nicht überstimmen.
- `manual_checked=true` zählt lediglich Arbeitsfortschritt.
- P06-Approval ist **Spezifikationsfreigabe**, weder Codefreigabe noch Release-Approval.
