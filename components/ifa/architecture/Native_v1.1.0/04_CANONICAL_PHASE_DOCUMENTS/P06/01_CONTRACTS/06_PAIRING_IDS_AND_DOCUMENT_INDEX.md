---
id: ifa.p06.06
phase: P06
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05
requirement_anchors: [IFA-YYA-005, IFA-YYA-007]
language: de
---

# P06.06 — PAIRING_IDS_AND_DOCUMENT_INDEX

**Normstatus:** Verbindlicher P06-Architekturvertrag. Keine Softwareimplementierung und kein erfolgreicher Laufzeit- oder KI-Test wird behauptet. Normative Vorphasen bleiben byteunverändert; diese Phase besitzt ausschließlich die Yin/Yang-Auftragserstellung, Eingangsprüfung, Gate-A-Abnahme, Reparatur und Übergabe an P07.

## Identität des Rückgabesatzes
Ein Specification Return besitzt `project_id`, `handoff_id`, `attempt_id`, `source_snapshot_id`, `package_plan_revision`, eindeutige `spec_id` je kanonischem Dokument, Dokument-Hash und zugehörige Modul-/Scope-IDs. Das Importmanifest wird *aus tatsächlich gelieferten Bytes* rekonstruiert; fremde Manifestbehauptungen werden gegen Hashes geprüft. Kein `spec_id` doppelt innerhalb des Projekts/Revision, kein Wechsel der Primary Owner oder der Planrevision beim Import.

## Paarmodell
Bei `FULL_YIN_YANG`: genau ein gültiger Yin-zu-Yang-Link für den relevanten Scope nach bindender Templateversion; `paired_yin`/`paired_yang` müssen in beiden Richtungen auf existierende, projektrichtige, revisionsrichtige Dokumente zeigen. Multi-Scope-Dokumente oder geteilte Yang-Slices sind nur zulässig, wenn Originalframework und Genehmigung die entsprechende explizite Trace-/Boundarystruktur erlauben. Normalfall: exakt zuordenbare Owner+Scope Beziehungen ohne fremde Paarpartner. `FULL_YIN_ONLY` hat keine behauptete Yang-Paarung; `COMPACT_YIN` ebenso; ein Combined-Dokument hat in sich beide logisch markierten Sektionen.

## Source- und Planreferenz
`generated_from` referenziert genehmigte Genesis-/Block-/Module-IDs, nicht eine vom Agent erfundene Freitextquelle. `module_id`, `submodule_id` und `scope_id` müssen im gleichen freigegebenen P05-Snapshot vorkommen; Supporting Scopes dürfen nur als Consumer markiert sein. Unbekannte oder doppelte SourceIDs führen zu `FAILED_SOURCE_BINDING` bzw. `BLOCKED_UNAVAILABLE_SOURCE`.

## P06-index statt erzwungener Template-Umbau
Die maschinenlesbare `P06_SPEC_DOCUMENT_INDEX` speichert verlässliche Parsing-/Trace-Projektionen der angehängten Markdown-Dokumente. Sie *ersetzt nicht* deren von Framework-Norm vorgeschriebene YAML-Frontmatter und führt keine zweite abweichende Dokument-Authority ein. Ein Import darf nach einem ursprünglichen Template-Abweichungsbefund nicht nur durch Normalisierung des Index „repariert“ werden.

## Atomic Import
Alle geprüften Dokumente werden staged; ein teilweise falscher Return wird nicht als vollständiger Approval-Snapshot committed. Wiederholte Byte-identische Imports sind idempotent. Ein Duplicate mit anderer Bytefolge auf derselben behaupteten Revision muss als Konflikt sichtbar werden. Partial-Batch-Returns können versioniert aufgenommen werden, aber Gate-A-Aggregation bleibt `BLOCKED/NEEDS_REVIEW`, bis alle Pflichtartefakte vorliegen.
