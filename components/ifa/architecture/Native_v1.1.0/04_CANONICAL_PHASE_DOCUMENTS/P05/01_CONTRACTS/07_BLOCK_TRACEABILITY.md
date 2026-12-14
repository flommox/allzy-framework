---
id: ifa.p05.07
phase: P05
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04
requirement_anchors: IFA-GEN-007
language: de
---

# P05.07 — Block Traceability

**Normstatus:** Verbindlicher P05-Architekturvertrag; kein implementiertes System und keine autorisierte KI-Ausführung. P00 ist unveränderliche höhere Quelle, P01–P04 sind konsumierte, nicht überschreibbare Vorphasen.


## 1. Durchgängige Provenienz
Pflichtstrecke in P05: `genesis_source_slice → segmentation_block → module/submodule → package_plan`. Ab P06: `→ Yin → Yang` (oder dokumentierte erlaubte Compact-/Direct-Variante); ab P07/P09: `→ Work Unit → Code/Evidence`. P05 darf keine späteren ID- oder Dateiobjekte vorwegnehmen, wohl aber reservierte planbasierte Referenzen tragen.

## 2. Kantenvertrag
`P05_TRACE_EDGE` enthält `edge_id`, `relation`, `from_ref`, `to_ref`, `source_snapshot_id`, `review_state`, `origin_ref`, `revision`. Erlaubte P05-Relationen: `segmented_from`, `classified_under`, `parent_of`, `modularizes`, `owned_by`, `consumed_by`, `planned_into`, `depends_on`, `excludes_with_reason`, `unresolved_as`. P03 bleibt Owner des Ledger-Graphens; P05-Projections dürfen nicht daneben einen selbständigen konkurrierenden State entwickeln.

## 3. Coverage-Ledger
Für jede Genesis-Anforderung gehört genau eine `coverage_resolution`: `MAPPED_TO_BLOCK`, `OPEN_DECISION`, `OUT_OF_SCOPE_APPROVED`. Nach Modularization: `OWNED_BY_MODULE`, `OPEN_DECISION`, `OUT_OF_SCOPE_APPROVED`. Nach Package-Plan: `PLANNED_PACKAGE`, `OPEN_DECISION`, `OUT_OF_SCOPE_APPROVED`. Ein fachlich akzeptiertes Requirement ohne erklärten Path ist `BLOCKED_UNMAPPED_REQUIREMENT`.

## 4. Split/Merge-Regeln
Ein Slice darf in mehrere Blöcke aufgeteilt werden, sofern alle Sub-Slices auf das gleiche Original zurückführbar sind; kein unidentifizierter paraphrasierter Rest. Mehrere Blöcke dürfen in einem Modul zusammengeführt werden, wenn Ownership/Excludes explizit sind. Wenn dieselbe Anforderung für zwei Module relevant ist, genau **ein Primary Owner** und beliebig viele bezeichnete Consumer; ein Cross-Cutting-Block ist kein Freibrief für doppelte normative Ownership.

## 5. Folgen einer Revision
Ändert sich der Genesis-Hash, werden Kanten auf alte SourceRevision nicht nachträglich umgehängt; neuer Graph-/SourceSnapshot. Unveränderte Slices können mit belegtem Same-Byte-/Same-Contract-Nachweis weiterverwendet werden. Bei nicht auflösbaren Ankern: `NEEDS_REVIEW_TRACE_STALE`.

## 6. Verifizierungsbeispiele
A: `req-1 -> block-1 -> mod-1 -> pkg-1` vollständig. B: `req-2 -> block-2`, aber Modul fehlt → Gate blockiert. C: ein Block mit zwei Konsumenten, Primary Owner eindeutig → zulässig. D: `req-4` nur behauptet, aber nicht im Master → `BLOCKED_SOURCE_UNKNOWN`.
