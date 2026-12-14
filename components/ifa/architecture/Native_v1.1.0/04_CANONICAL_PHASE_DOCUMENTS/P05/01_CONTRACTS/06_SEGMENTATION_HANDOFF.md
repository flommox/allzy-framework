---
id: ifa.p05.06
phase: P05
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04
requirement_anchors: IFA-GEN-006
language: de
---

# P05.06 — Segmentation Handoff

**Normstatus:** Verbindlicher P05-Architekturvertrag; kein implementiertes System und keine autorisierte KI-Ausführung. P00 ist unveränderliche höhere Quelle, P01–P04 sind konsumierte, nicht überschreibbare Vorphasen.


## 1. Grundsequenz
Nach akzeptierter Genesis erzeugt die Application einen `SEGMENTATION_TASK`-Handoff. Der externe KI-Agent zerlegt den Master in Project Tree, Topic Blocks, Category Blocks und Boundary Notes. Segmentation ist eine Klassifikation/Gliederung des **bestehenden** fachlichen Inhalts, keine finale Modul-/Codearchitektur.

## 2. Inputbundle
Verbindlich: freigegebene Genesis inklusive Originalreferenzen und Human-Decision-Status, aktueller SourceSnapshot, Projektplattformen/Nichtziele, passende reale Framework-Stage-Vorlage, P04 Prompt-Komposition und Zielmodellprofil. Zusätzliche supporting documents nur als explizit markierte Kontextquellen; keine automatische Promotion zu Product Authority.

## 3. Externer Output
`P05_SEGMENTATION_PLAN`: `project_id`, `genesis_snapshot_id`, `revision`, `blocks[]`, `tree_edges[]`, `source_coverage[]`, `open_issues[]`, `unmapped_source_slices[]`. Jeder Block hat `block_id`, `block_type=TOPIC|CATEGORY|CROSS_CUTTING|OTHER`, `name`, `source_slice_ids[]`, `source_status`, `parent_id`, `boundary_notes[]`, `proposal_flags[]`. Keine Blockregel darf stillschweigend `PROPOSAL` zu `CONFIRMED_SOURCE` hochstufen.

## 4. Prüfung und Weitergang
Die App prüft Schema, IDs, Parent-Trees (acyclic), zugeordnete Source-Hashes, Coverage, Doppelerfassungen und offene Quellen. Die semantische Frage, ob Topic-Grenzen fachlich sinnvoll sind, wird durch dokumentierten menschlichen Review beantwortet. `SEGMENTATION_REVIEWED` erlaubt die nächste Stage; ein Parser-PASS allein nicht.

## 5. Invariants
- Jeder blockrelevante akzeptierte Genesis-Slice wird `MAPPED`, `OPEN_DECISION` oder `OUT_OF_SCOPE_APPROVED`, niemals still ausgelassen.
- Gleiches Source Slice darf mehreren **Referenzblöcken** als Consumer vorkommen, aber spätere Ownership wird erst in Modularization festgelegt.
- Parent-Block-Graph enthält keinen Zyklus; referenzielle Kanten zeigen existierende Block-IDs.
- Fiktive Plattformanforderungen und Implementierungsschritte sind unzulässige Zusätze.
- Eine reine Textüberschrift im LLM-Ergebnis ist noch kein bestätigter Block-ID-Knoten.

## 6. Negative Beispiele
Ein leeres Blocks-Array mit vielen relevanten Sources: `BLOCKED_SEGMENTATION_COVERAGE`. Fehlende Block-ID: `FAILED_SCHEMA`. Unbekannter Slice: `BLOCKED_UNKNOWN_SOURCE`. Doppelte Tree-Kante: `FAILED_RELATION`. Suggestion als Decision übernommen: `NEEDS_REVIEW_AUTHORITY`.
