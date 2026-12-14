---
id: ifa.p06.02
phase: P06
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05
requirement_anchors: [IFA-YYA-002, IFA-YYA-003, IFA-YYA-012]
language: de
---

# P06.02 — INPUT_SNAPSHOT_AND_TEMPLATE_GATES

**Normstatus:** Verbindlicher P06-Architekturvertrag. Keine Softwareimplementierung und kein erfolgreicher Laufzeit- oder KI-Test wird behauptet. Normative Vorphasen bleiben byteunverändert; diese Phase besitzt ausschließlich die Yin/Yang-Auftragserstellung, Eingangsprüfung, Gate-A-Abnahme, Reparatur und Übergabe an P07.

## Snapshot-Voraussetzungen und atomare Gültigkeit
`GENESIS_SOURCE_VERIFIED`, `SEGMENTATION_REVIEWED`, `MODULE_PLAN_APPROVED`, `PACKAGE_PLAN_APPROVED` sind als **separate P05-Approval-Records** für denselben `project_id` und die betreffenden SourceRevisionen vorhanden. Ein vorhandener JSON-String `APPROVED` aus dem Agentenoutput zählt nicht. Zu jedem Eingangsobjekt werden `source_id`, `sha256(original_bytes)`, `revision`, `source_snapshot_id`, `approval_ref` und `owner` gebunden. Konsumierte Primär- und Supporting-Slices müssen tatsächlich verfügbar sein; unbekannte Scope-ID, fehlende Bytequelle, falscher Digest oder `STALE` erzwingen `SPEC_BLOCKED` und kein READY.

## Vorlage ist Pflichtinhalt
Verfügbare historische Yin/Yang-Referenzdateien: `02_yin_template.md`, `02_yin_template_compact.md`, `03_yang_template.md`, `04_yin_yang_template.md`, `04_yin_yang_template_compact.md`. Diese fünf **realen Dokumentbytes** müssen vor Materialisierung überprüfbar verfügbar sein (lokale Framework-Library, genehmigter Import, oder mit validierten Nutzungsrechten eingebettete Vorlage). Ein toter Link, eine bloße Dateiliste, nachgemachte KI-Template-Fassung oder nur der Titel erfüllt den Pflichtinput nicht. Verzeichnisnamen und vorhandene ältere Quell-IDs dürfen für die portable neutrale Runtime normalisiert werden, aber die originalen Bytes/Herkunftsmetadaten bleiben prüfbar.

## Rechte / Veröffentlichung
Die historischen Templatequellen aus dem älteren Framework-Archiv sind in P04 als verifizierte Belege vorhanden. Ihre reale Byteverfügbarkeit für **Auditzwecke** ist durch eingeschlossene, per Hash verifizierte Quellen belegt. Ob diese in ein öffentlich verteiltes Framework oder Drittanbieter-Handoff exportiert werden dürfen, verlangt einen gesonderten `EXPORT_RIGHTS_VERIFIED`-Nachweis. Unbekannte Lizenz → `BLOCKED_EXPORT_RIGHTS`, statt stiller Veröffentlichung oder Weglassen der zwingenden Bytes. Für eine spätere Open-Source-Runtime dürfen rechtmäßig bereitgestellte, canonical kompatible Templates genutzt werden; deren Autorität, Version und Kompatibilität sind zu dokumentieren, nicht automatisch gleichzusetzen.

## Stale-Folgen und Angriffsoberfläche
Erneuter Genesis-Import, Modul-Ownership-Änderung, Template-Revision, Requirement-Slice-Änderung, neue Plattformfreigabe oder Änderung eines abhängigen Yang-Vertrags invalidiert **betroffene** Gate-A-Projektionen anhand des P03-Impact-Graphen. Ein bereits signierter historischer Report bleibt unveränderbar, sein Current-Pointer wird stale. ZIP-Einträge dürfen keine `../`, absolute Pfade, Symlinks oder Unicode-/Case-Kollisionen enthalten; der eigentliche strikte Parser wird in P10 gehärtet.

## Fehlerpriorität
`BLOCKED_MISSING_APPROVED_PLAN` vor Rendering; `BLOCKED_TEMPLATE_MISSING`/`BLOCKED_HASH_MISMATCH` vor Prompt-Budget; `BLOCKED_EXPORT_RIGHTS` vor Weitergabe; `BLOCKED_STALE_SOURCE` vor jeder fachlichen Abnahme. Nichts automatisch auffüllen.
