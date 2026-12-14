---
id: ifa.p06.11
phase: P06
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05
requirement_anchors: [IFA-YYA-008, IFA-YYA-011, IFA-YYA-012]
language: de
---

# P06.11 — GATE_A_REPORT_AND_EVIDENCE

**Normstatus:** Verbindlicher P06-Architekturvertrag. Keine Softwareimplementierung und kein erfolgreicher Laufzeit- oder KI-Test wird behauptet. Normative Vorphasen bleiben byteunverändert; diese Phase besitzt ausschließlich die Yin/Yang-Auftragserstellung, Eingangsprüfung, Gate-A-Abnahme, Reparatur und Übergabe an P07.

## Report als unveränderliches Prüfergebnis
`P06_GATE_A_REPORT`: `project_id`, `source_snapshot_id`, `plan_revision`, `attempt_id`, `checked_spec_ids[]`, `reviewed_yin_hashes[]`, `reviewed_yang_hashes[]`, `check_results[]`, `coverage_map_ref`, `open_questions[]`, `semantic_review_refs[]`, `status`, `human_approval_ref`, `algorithm_version`, `report_sha256`. Ein Report muss unabhängig von frei formulierter KI-Antwort entstehen und die tatsächlichen geprüften Quellbytes binden.

## Check-Status gegen Ergebnisstatus
Einzelcheck `PASS|FAIL|BLOCKED|NEEDS_REVIEW|NOT_RUN|NOT_APPLICABLE` (für N/A ist ein autoritativ gebundener Begründungsref erforderlich). Aggregation: fehlende/falsche Pflichtquelle → BLOCKED; prüfbarer Pflichtfehler → FAILED; semantisch notwendiger, unklarer Inhalt → NEEDS_REVIEW; nur mechanische Checks bestanden → `SPEC_STRUCTURAL_PASS` (noch keine Genehmigung); `SPEC_APPROVED` ausschließlich nach vollständigen Pflichtprüfungen, frischem Snapshot und menschlicher Approval. Die Anwendung darf weder eine `PASS`-Stringbehauptung aus Agentenoutput übernehmen noch einen späteren Code-Release behaupten.

## Evidence-Familien
`STRUCTURAL` Hash/Parser/Schema/IDs, `STATIC_CONTRACT` verifizierte deklarative Graph-/Traceregeln, `EXTERNAL_SEMANTIC_REVIEW` mit Prüfer/Quellgegenstand/Methode/Limit, `MANUAL_PROGRESS` ausdrücklich nur UI-Fortschritt. Externe Build-/Testlogs gehören erst zu P09. Semantische Review-Nachweise müssen `reviewer_actor_id`, `authority`, `snapshot_id`, `review_scope`, `evidence_ids`, Ergebnis und timestamp tragen. Die IFA akzeptiert ein frei generiertes Modell-Selbstattest nicht als Human Review.

## Report Digest
Kanonische JSON-Serialisierung der inhaltlichen Reportpayload (ohne das eigene Digest-Feld): UTF-8, Keys lexikographisch sortiert, keine NaNs/Floats, Listen in spezifizierter normativer Reihenfolge. `report_sha256 = "sha256:" + sha256( UTF8("IFA-P06-GATE-A-REPORT-v1\n") + canonical_json_without_report_digest )`. Diese Regel ist ausschließlich P06-Reportinhalt; P03 Ledger-Commit und P04 Exportcontent verwenden weiterhin **ihre** jeweiligen, unveränderten Domains/Digests. Dateisystem/ZIP-Zeitstempel werden nicht gehasht.

## Reproduzierbarkeit
Identische Inputbytes, RegistryVersion, AlgorithmusVersion und Reviewrefs müssen denselben Report-Digest ergeben. Ein neuer Versuch erzeugt einen neuen Report; alte Reports bleiben nachvollziehbar. Bei Replay mit abweichendem Hash oder stale Snapshot verhindern Gate-Regeln eine falsche Current-Genehmigung.
