---
id: ifa.p09.08
phase: P09
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07_P08
requirement_anchors: [IFA-COD-003, IFA-COD-008]
language: de
---

# P09.08 — Work-Unit-Abnahme, Dependency Safety & Zero-Unit

**Normstatus:** Dies ist ein normativer P09-Architekturvertrag. Keine IFA-Implementierung, KI-Inferenz, Build-, Test- oder Fremdcodeausführung ist nachgewiesen. P00 bleibt höchste Baseline, P01–P08 bleiben unveränderte fachliche Owner. Unbelegte semantische Aussagen sind nicht automatisch verifizierbar; fehlende Pflichtbelege blockieren einen positiven Gate-C-Befund.

## Bedingungen
`P09_WORK_UNIT_APPROVAL` ist ein **eigenes Ledger-Ereignis** und darf erst nach aktuellem positivem Gate-C-Report, aktuellen P05/P06/P07 Approval-/Source-Ankern, allen Pflicht Completion Signals, verifizierter Pflicht-Evidence, gültigen prerequisites und ausdrücklicher Entscheidung eines berechtigten Actors entstehen. Der Approver bindet `report_id`, `report_sha256`, `code_manifest_digest`, `implementation_revision`, `work_unit_id`, `package_id`, `source_snapshot_id`, `actor_id`, `approved_at`, `approval_status` und konkrete Scope-/Evidence-Refs.

## Parallelität
Unabhängige Units dürfen separat bearbeitet werden, sofern P05-Graph, Basisrevision und Write-Scope-Kollisionen dies erlauben. Gleichzeitige Ergebnisse für dieselben Dateien ohne geprüfte Merge-Basis dürfen nicht beide als CURRENT akzeptiert werden. Optimistic Concurrency beim P03-Commit; bei Race neu lesen/revalidieren. Ein Unit-PASS in Revision A ist nicht für Revision B gültig.

## Units ohne Codeänderung
Eine echte, im P05-Plan spezifizierte Unit kann auf dokumentarische Outputs oder bereits erfüllte Konformität ohne Codeänderung zielen. Nur wenn deren Acceptance-/Completion-Vertrag dies ausdrücklich zulässt, darf ein passender Nachweis ohne Changed File entstehen. **Ein Package mit genau null Work Units** ist von der Regel zu trennen: kein synthetischer Coding-Handoff, kein Fake-Test, kein künstlicher Unit Approval. Governance-Package schließt ausschließlich nach seinen im genehmigten P05/P07-Plan vorgesehenen Package-Level-Obligationen.

## Revoke
Ändern sich Yang, Docs, Plan, Source, Scope, Code-Revision oder zwingende Test-/Evidence-Refs, wird die genehmigte Unit anhand des P03-Impact-Graphen mindestens `STALE` und darf nicht mehr als aktuelle Voraussetzung für Downstream-Units dienen. Historische Freigaben bleiben auditierbar.
