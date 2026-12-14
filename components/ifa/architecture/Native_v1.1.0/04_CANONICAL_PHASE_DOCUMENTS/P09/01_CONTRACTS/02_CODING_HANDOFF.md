---
id: ifa.p09.02
phase: P09
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07_P08
requirement_anchors: [IFA-COD-001, IFA-COD-003, IFA-COD-011]
language: de
---

# P09.02 — Externer Work-Unit-Auftrag & Modelle

**Normstatus:** Dies ist ein normativer P09-Architekturvertrag. Keine IFA-Implementierung, KI-Inferenz, Build-, Test- oder Fremdcodeausführung ist nachgewiesen. P00 bleibt höchste Baseline, P01–P08 bleiben unveränderte fachliche Owner. Unbelegte semantische Aussagen sind nicht automatisch verifizierbar; fehlende Pflichtbelege blockieren einen positiven Gate-C-Befund.

## Preflight
1. `P07_CODING_HANDOFF_INDEX` muss als reales, genehmigtes Artefakt vorliegen. `freshness=CURRENT`, `approved_docset_digest`, `approved_spec_digest`, `p05_package_plan_revision`, `gate_b_approval_id` und alle betroffenen P03-Quellanker müssen zur aktuellen Ledger-Revision passen.
2. Die selektierte Unit existiert eindeutig im genehmigten P05-Plan; null Work Units sind ein zulässiges Governance-Package, **nicht** ein ausführbarer Coding-Handoff. Required Upstream Units dürfen nur aus dem P05-Graphen stammen und müssen auf der erforderlichen Revision akzeptiert sein.
3. Der Handoff wird mit P04-Profilvorgaben und P08-Transportstand zusammengeführt. Modellspezifische Prompts dürfen Format- und IO-Hinweise ergänzen, niemals fachliche, vertragliche oder sicherheitsrelevante Inhalte ändern.
4. Erwartete Ausgaben müssen die im Unit-Vertrag geforderte Code-/Dokumenten-/Test-Evidence berücksichtigen. Kein erdachtes Repository, Buildsystem, Kommando, Framework oder API.

## Handoff-Container
`P09_CODING_WORK_ORDER`: `schema_version`, `project_id`, `package_id`, `work_unit_id`, `handoff_id`, `source_snapshot_id`, `approved_docs_digest`, `approved_spec_digest`, `p05_package_plan_revision`, `gate_b_approval_id`, `required_prerequisite_unit_ids[]`, `required_test_refs[]`, `allowed_paths[]`, `must_not_change_refs[]`, `source_manifest_digest`, `target_model_profile_ref`, `rendered_prompt_sha256`, `result_contract_ref`, `freshness`. `allowed_paths[]` darf nur Grenzen aus dem genehmigten Contract darstellen, niemals implizite Vollzugriffsrechte.

## Externe Bearbeitung und Auswahl
Der Benutzer kann den Auftrag kopieren, Dateien/ZIP exportieren oder nach ausdrücklichem Consent über einen neutralen P08-Adapter an ein externes Tool übergeben. Der externe Coding-Agent ist frei wählbar, auch zwischen Korrekturdurchläufen. Weder Auswahl noch Export implizieren den Start oder Erfolg des Agents; Modellnamen sind nicht Teil der Normautorität. Jede neue Rückgabe wird als eigener Attempt erfasst. Mehrere Attempts dürfen nicht ohne neue vollständige Revalidierung zu einem angeblich genehmigten Ergebnis verschmolzen werden.

## Ablehnung
Kein Gate B, stale-Spezifikation, fehlende Quellbytes, ungelöster Prerequisite-Graph, illegales Pathscope, nicht freigegebene Lizenzweitergabe oder Widerspruch zu Modulownership → Handoff **nicht** als autorisierte Coding-Aufgabe exportieren. Diagnose mit überprüfbaren IDs, statt Sicherheitsausnahmen zu erfinden.
