---
id: ifa.p05.11
phase: P05
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04
requirement_anchors: IFA-GEN-011, IFA-GEN-012
language: de
---

# P05.11 — Package Planning Handoff

**Normstatus:** Verbindlicher P05-Architekturvertrag; kein implementiertes System und keine autorisierte KI-Ausführung. P00 ist unveränderliche höhere Quelle, P01–P04 sind konsumierte, nicht überschreibbare Vorphasen.


## 1. Von Modulplan zu Package-Plan
Die Package-Planung ist ein **separater KI-Handoff** nach genehmigter Modularisierung. Externer Agent erstellt Vorschläge für Package-Grenzen, Reihenfolge, Primary/Guard/Supporting Scopes, Upstream-Dependencies, handoff outputs und Work-Unit-Kandidaten. Die Application darf **keine fachliche Zerlegung selbst** aus Überschriften/Dateizahlen ableiten.

## 2. Normalisierter Ausgang
`P05_PACKAGE_PLAN` mit `packages[]` und `work_units[]`: jede Package-ID, Name, `module_ids`, `primary_scope_ids`, `supporting_scope_ids`, `guard_scope_ids`, `prerequisite_package_ids`, `work_unit_ids`, `source_refs`, `expected_handoffs`, `acceptance_source_refs`, `scope_decisions`, `risk_flags`. Jede Work Unit besitzt `work_unit_id`, `package_id`, Name, `owned_scope_refs`, `prerequisite_work_unit_ids`, `consumes`, `provides`, `completion_signal_refs`, `required_test_refs` und dokumentiert einen externen **Plan-Kandidaten**. Ein `APPROVED`-Status wird nicht als Quelle vom Agent übernommen, sondern getrennt über die überprüfte P03-Approval-Revision geführt; eine Work Unit ist dadurch nicht erledigt.

Die P05-Planung erzeugt **keine** fertigen Yin/Yang- oder AGENTS/CONTEXT/ACCEPTANCE-Dateien. Die endgültige Implementation-Docs-Paketgrenze wird in P07 verbraucht; P06 erzeugt vorher die vollständigen genehmigten Specifications extern.

## 3. Flexible Scoping-Matrix
Der externe Plan entscheidet je Scope zwischen `FULL_YIN_YANG`, `FULL_YIN_ONLY`, `COMPACT_YIN`, `YIN_YANG_COMPACT`, `DIRECT_SCOPED_PROMPT` anhand dokumentierter Risiko-/Vertragsbasis. **Kein Compact Yang.** Kritische Logik, APIs, Permission, Persistenz, Datenschutz, verteilte Zustände und irreversible Effekte fordern begründete Full-Contracts; unbewiesener Compact-/Direct-Scope erhält `NEEDS_REVIEW_RISK`. P06 besitzt die abschließende Template-/Specification-Entscheidung, P05 hält den freigegebenen Plan nur bereit.

## 4. Eindeutigkeit und Dependencies
Ein Work Unit gehört zu exakt einem Primary Package. Package-Graph und Work-Unit-Prerequisite-Graph sind azyklisch oder mit genehmigtem Lösungsplan zu korrigieren. Supporting-Scopes dürfen nicht heimlich als Primary kopiert werden. Für externe KI-Ziele werden model-neutral kanonische Struktur und modellabhängige Prompt-Ebenen getrennt; mehrere Zielmodelle dürfen kein divergierendes Package-Ownership erzeugen.

## 5. Beispielhafte Exportpakete
`PACKAGING_PLANNING_TASK.zip` (P05 `task_kind=PACKAGE_PLAN`, P03 `handoffs_record.stage=MODULARIZATION_TASK`): Input `approved_genesis`, `approved_segmentation`, `approved_modules`, `source_manifest`, `task/output_contract`, prompt profiles. Rückgabe `package_plan.json` plus menschlich lesbare Begründung. Nach Approval: `SPECIFICATION_PLANNING_HANDOFF` an P06 – dort erst Yin/Yang-Spezifikation. „Package Generator“ bezeichnet hier deterministisches Materialisieren genehmigter Struktur, **nicht** eine eigene kreative Zerlegungs-KI.

## 6. Negativbedingungen
- `Package A` ohne fachlich autorisierten Owner oder SourceRef → `BLOCKED_PACKAGE_AUTHORITY`.
- `Work Unit` wird im Export ohne externe Genehmigung erfunden → `FAILED_UNAUTHORIZED_WORK_UNIT`.
- Externer Plan verschiebt Primary-Ownership gegenüber bereits freigegebenem Modulplan → `NEEDS_HUMAN_REVIEW`.
- Abhängigkeit ist beim Handoff nicht verfügbar → `BLOCKED_UPSTREAM_UNAVAILABLE`.
- Verschiedene Zielmodelle ändern Plan-Inhalte → `FAILED_CANONICAL_DIVERGENCE`.
