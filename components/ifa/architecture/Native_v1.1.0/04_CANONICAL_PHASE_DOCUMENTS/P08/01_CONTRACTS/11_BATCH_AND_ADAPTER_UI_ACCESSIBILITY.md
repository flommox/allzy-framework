---
id: ifa.p08.11
phase: P08
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07
requirement_anchors: [IFA-EXT-006, IFA-EXT-009, IFA-HOF-010]
language: de
---

# P08.11 — UX, Batchkontrolle und Bedienfreiheit

**Geltung:** Normativer P08-Architekturvertrag, keine tatsächliche IFA-Implementation und keine KI-/Codeausführung. Vorphasen bleiben byteunverändert. Bei Konflikt hat P00 bzw. der fachliche Vorgänger-Owner Vorrang; Fehlstellen werden als `UNRESOLVED` dokumentiert, nicht kreativ ergänzt.


## Kernansichten
1. `Handoff Details`: Aufgabe/Source-Authority, Stage, aktuelle Revision, gewähltes Zielmodell, Source-Liste und erwartete Rückgabe.
2. `Transport Selection`: Copy/ZIP/Dateien als gleichberechtigte Hauptaktionen; Direct Tool als zusätzliche Option mit Capability- und Consentvorschau.
3. `Batch Board`: mehrere selektierte Packages/Fragmente, pro Item Ziel, Budget/Freshness, zu erwartende Rückgaben, Status; kein verstecktes Zusammenführen.
4. `Return Inbox`: Quarantäne/Parsing, eindeutige Zuordnung oder Auswahl aus Kandidaten mit ID/Hash/Snapshot, Duplicate/Stale/Partial-Badges, kein Quick-Approve.
5. `Repair Panel`: geprüfte Defekte + reproduzierbarer Fehler-Handoff, Schritt-für-Schritt-Manuell.

## Arbeitsablauf
Projekt → aktuelles freigegebenes SourceSnapshot → Format-/Modellprofil → gerenderte Variante → Scope-/Rechteprüfung → Copy/Export → manueller Agentenprozess → Rückimport → transportseitige Prüfung → zuständiges fachliches Gate. Jeder Schritt ist unabhängig navigierbar; Vorschau darf nicht in `DISPATCHED` übergehen.

## Batch-UX
Jedes Item zeigt seinen eigenen Status, aktuellen Snapshot, Quellgrößen, profilgebundene Grenzen und Ergebnisse. Gruppierung ist optisch, nicht Autorität. Ein Batch mit einem fehlenden Pflichtartefakt erhält `PARTIAL`/`BLOCKED` und keine Gesamtabnahme. User kann einzelne Items erneut übergeben, ohne fremde Items zu ändern.

## Barrierefreiheit / Fehlerverständlichkeit
Tastatur- und Screenreader-Bedienung, klare Fokusführung, differenzierte Zustände nicht nur über Farbe, kein ungefragtes Clipboardlesen, zugängliche Exportfehler und Status-Tabellen. Große Fragmente erhalten paginierte Ansichten, Hashes/IDs kopierbar. Geheime Token dürfen nie in Default-Clipboard-Prompts oder offenen UI-Konsolen ausgegeben werden.

## Datenminimierung
OS-Benachrichtigungen zeigen höchstens Status+Projektalias, keine Inhalts-/PII-Payload. Benutzer kann lokal gespeicherte Quarantäne- und Transportdiagnoseobjekte nach Retention-Policy entfernen; irreversible History-Löschung geschieht nur nach expliziter Governance-Regel und ohne Ledger-Beweisbehauptungen zu fälschen.
