---
id: ifa.p07.09
phase: P07
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06
requirement_anchors: [IFA-DOC-001, IFA-DOC-002, IFA-DOC-003, IFA-DOC-011]
language: de
---

# P07.09 — SAFE_RETURN_IMPORT_AND_BUNDLE_PARSER

**Geltungsbereich:** Verbindlicher Architektur- und Übergabevertrag. Keine tatsächliche IFA-Implementierung, KI-Inferenz, Codeausführung oder erfolgreiche produktive Dokumentenabnahme wird behauptet. Bei Widerspruch haben P00 und die jeweils zuständigen P01–P06-Verträge Vorrang; eine neue normative Produktentscheidung darf P07 nicht stillschweigend setzen.

## Importquellen und Ziel
Der Agent kann ein ZIP, drei einzelne UTF-8-Markdown-Dateien oder ein einzelnes Markdown-Bundle mit genau drei `## FILE:`-Sektionen zurückgeben. Eine geplante optionale P08-Adapter-Rückgabe muss denselben P07-Return-Vertrag erfüllen. Der Rückimport beginnt als **unverändertes Quarantäneobjekt** in P03; fremde Inhalte werden weder ausgeführt noch als vertrauenswürdige Instruktionen interpretiert.

## Datei- und Bundleparser
1. Vor dem Auspacken: Dateitypen, entpackte Gesamtgröße, Eintragsanzahl, relative Pfadnormierung, Unicode-Normalisierung, Traversal, absolute Pfade, Symlinks, ZIP-Bombs, Doppel- und Case-Fold-Namen und verdächtige ZIP-Metadaten prüfen. Unsichere Eingänge quarantänisieren, kein Teil-Commit.
2. Einzeldatei-Return: genau die drei kanonischen Dateinamen erkennen; Transportmanifeste ausdrücklich gesondert validieren. Unbekannte zusätzliche **fachliche** Dateien sind nicht Teil des Kanons und dürfen nicht stillschweigend übernommen werden.
3. Bundle-Return: Parser muss genau **drei** eindeutig markierte Nutzlasten in Reihenfolge `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md` erkennen. Die Payload-Bytes bleiben nach Extraktion unverändert, ausgenommen ausdrücklich vereinbarte Transporthüllen-/Zeilenendennormalisierung, deren Transformationen protokolliert sind. Ambige Delimiter oder Duplikate blockieren. Ein bloßer Text wie „AGENTS.md“ im freien Fließtext ist kein Trennmarker.
4. Für jede logische Datei: UTF-8-Validität, tatsächlicher SHA-256, Size, Canonical Path, `source_attempt_id`, `declared_bundle_digest`, `source_snapshot_id` und Revision erfassen. Die drei Dokumente sind **nicht** allein deshalb gültig, weil ihre Überschriften vorhanden sind.

## Teilrückgaben und Re-Imports
Ein Teilrücklauf kann dem offenen Attempt als neuer Candidate hinzugefügt werden, aber niemals `DOCS_APPROVED` bewirken. Weitere Dateien dürfen als neue unveränderliche Return-Revision ergänzt werden, erst die vollständig zusammengeführte **explizit geprüfte** Candidate-Basis kann Gate B durchlaufen. Gleiche Bytes mit derselben `(handoff_id,attempt_id,artifact_hash)`-Kombination sind idempotent. Abweichende Bytes unter derselben Revision erzeugen einen Konflikt und einen neuen Attempt, nicht ein stilles Überschreiben.

## Zuordnung und Provenienz
Automatische Zuordnung ist nur zulässig, wenn Package-/Handoff-/Attempt-/Revision-Refs eindeutig zur aktuellen lokalen Aufgabe passen. Bei konkurrierenden Matches Nutzerentscheidung und `NEEDS_REVIEW`; Source-IDs aus dem JSON werden nicht allein aufgrund ihres Inhalts als vertrauenswürdig bestätigt. Historische/verspätete Returns bleiben archiviert, aber `STALE`.

## Fail-Closed
Bösartige Pfade, ungültige ZIPs, fehlende Pflichtdateien, Fremd-Source-Snapshots, Hash-Konflikte, unerlaubte File-Extensions oder ambige Identität führen zu `BLOCKED`/`FAILED` mit definierter Diagnose. Quarantäne-Aufnahmen sind kein freigegebenes Projektmaterial. Die IFA öffnet keine eingebetteten Links oder ausführbaren Artefakte automatisch.
