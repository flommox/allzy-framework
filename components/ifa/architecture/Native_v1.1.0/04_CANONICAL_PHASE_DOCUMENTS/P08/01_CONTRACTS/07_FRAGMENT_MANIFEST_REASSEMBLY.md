---
id: ifa.p08.07
phase: P08
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07
requirement_anchors: [IFA-EXT-007, IFA-EXT-008, IFA-HOF-010]
language: de
---

# P08.07 — Fragmentindex, Zuordnung und Reassembly

**Geltung:** Normativer P08-Architekturvertrag, keine tatsächliche IFA-Implementation und keine KI-/Codeausführung. Vorphasen bleiben byteunverändert. Bei Konflikt hat P00 bzw. der fachliche Vorgänger-Owner Vorrang; Fehlstellen werden als `UNRESOLVED` dokumentiert, nicht kreativ ergänzt.


## Fragmentset
`P08_FRAGMENT_SET` besitzt `fragment_set_id`, `parent_handoff_id`, `attempt_id`, `source_snapshot_id`, `expected_part_count`, `fragments[]`, `expected_aggregate_sha256` (nur für byteidentische Rekonstruktion), `assembly_order`, `state`. Der `part_index` ist eindeutiger positiver Integer; für ein abgeschlossenes Set müssen die Indizes genau `1..expected_part_count` ergeben. Order wird nicht aus Dateinamen geraten.

## Atomare Aufnahme
Alle fremden Fragmente werden als immutable Rohbytes in Quarantäne aufgenommen. Eine erneute Einspeisung mit identischer `(fragment_id, parent, attempt, hash)` darf idempotent sein; gleiches ID-Paar mit abweichenden Bytes ist `CONFLICT`, kein Overwrite. Sind noch Pflichtteile offen, ist das Set `PARTIAL`. Ein Teil aus fremdem Handoff/Snapshot/Attempt darf niemals ein anderes Set komplettieren.

## Reassembly
Für ausdrücklich bytepartitionierte Inputs wird `SHA256(concat(original_bytes_in_index_order))` gegen `expected_aggregate_sha256` geprüft. Anders bei logisch unabhängigen Dokumentfragmenten: Es gibt **keine** implizite Konkatenation; hier wird lediglich eine vollständige Itemmenge gegen das freigegebene Expected-Output-Set geprüft. Der Set-Vertrag muss die Reassembly-Methode `CONCAT_BYTES` oder `LOGICAL_ITEMS` deklarieren.

## Kontext-/Budgetsplits
Profile-spezifische Teilprompts dürfen die fachliche Authority nicht verändern. Wiederholte gemeinsame Kontextdokumente erhalten dieselbe Source-ID und unveränderte Bytes/Hash. Ein Wechsel des Agenten nach einem Teiltransport erzeugt einen separaten Attempt, außer der Stage-Contract erlaubt ausdrücklich die Fortsetzung.

## Abschluss
`ASSEMBLED` bedeutet lediglich Transportvollständigkeit. Erst `Gate A`, `Gate B` oder später `Gate C` erteilt die inhaltliche Freigabe nach eigener Evidence. Bei irreparabler Inkonsistenz `BLOCKED` mit konkreter Fehlstelle, niemals stillschweigende Neunummerierung oder Umzuordnung.
