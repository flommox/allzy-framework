---
id: ifa.p08.06
phase: P08
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07
requirement_anchors: [IFA-EXT-006, IFA-EXT-007, IFA-HOF-012]
language: de
---

# P08.06 — Batching, Splitting, Reihenfolge, Ressourcen

**Geltung:** Normativer P08-Architekturvertrag, keine tatsächliche IFA-Implementation und keine KI-/Codeausführung. Vorphasen bleiben byteunverändert. Bei Konflikt hat P00 bzw. der fachliche Vorgänger-Owner Vorrang; Fehlstellen werden als `UNRESOLVED` dokumentiert, nicht kreativ ergänzt.


## Batch-Container
`P08_BATCH_PLAN` hat stabile `batch_id`, Projekt, geplante Transportart, exakt referenzierte `handoff_ids[]`, je Handoff zugeordnete `fragment_set_ids[]`, Quell-Snapshots, `approved_dependency_edges[]`, budgetierte Byte-/Itemlimits und `batch_revision`. Batch ist lediglich ein Transport-/Tracking-Aggregat: Er darf bestehende Packages nicht verschmelzen und keine neuen Work Units/Modulowner erzeugen.

## Partitionierung
- Parallelisierung nur, wenn der P05-Abhängigkeitsgraph und die konkret ausgewählte Taskphase sie erlauben. Eine Coding-Work-Unit kann nur einzeln autorisiert werden; ein Batch mit mehreren Handoffs bedeutet mehrere explizite Work-Unit-Aufträge und niemals einen verdeckten Multi-Unit-Ausführungsauftrag.
- Größe/Kontextlimits werden **pro Zielprofil** aus P04 aufgelöst. Profile mit unsicherem Kontextlimit bekommen `SIZE_UNVERIFIED`; Überschreitungen führen zu Split-Vorschlag nach quellengebundenen Fragmentgrenzen, nie zu stiller Kürzung.
- Ein Fragment enthält `fragment_id`, `parent_handoff_id`, `part_index`, `part_count`, exakten Content-Hash, Byteanzahl und `source_slice_refs[]`. `part_index` ist 1-basiert; gleiche `(parent, attempt, part_index)` darf keine verschiedenen Bytes akzeptieren.
- Ein Batch dokumentiert jeden expliziten Zieladapter oder manuellen Export **pro Item**, statt ein pauschales erfolgreiches Gesamtdelivery zu behaupten.

## Split-Voraussetzungen
Vor einem Split muss der Owner erlauben, dass die Eingabe in einzeln auswertbare Teilpakete zerlegt wird. Gemeinsame Pflichtquellen/Guard-Kontrakte werden referenziert oder als korrekt verschlüsselte/verifizierte Anhänge dupliziert; ein Fragment ohne benötigte Quelle darf nicht als vollständige Aufgabe gekennzeichnet werden. `fragment_count`, geordnete `part_index`-Sequenz und erwartete Rückgabe je Fragment müssen im Manifest stehen.

## Merge-Verbot
Transportreassembly darf identische fragmentierte Bytefolgen korrekt rekonstruieren, aber nicht fachliche Unterschiede zwischen zwei agentischen Outputs „zusammenmischen“ oder Spezifikationen neu interpretieren. Für semantisches Merge verlangt die zuständige Phasenlogik expliziten Review/Korrektur. `PARTIAL` bleibt `PARTIAL`, bis alle verpflichtenden Indizes/Hashes vollständig sind und die nachgelagerte Gateprüfung abgeschlossen ist.
