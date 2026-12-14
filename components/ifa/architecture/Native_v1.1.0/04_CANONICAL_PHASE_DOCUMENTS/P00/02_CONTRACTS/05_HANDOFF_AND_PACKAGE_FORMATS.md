---
id: ifa.p00.05_handoff_and_package_formats
title: "P00.05 — Handoff-, ZIP-, Copy-Block- und Rückimportvertrag"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.05 — Handoff-, ZIP-, Copy-Block- und Rückimportvertrag

## Grundsatz

Ein Handoff ist **ein transportierbarer, prüfbarer Arbeitsauftrag**, nicht die Ausführung. Inhalt kann aus Prompt-Text, ZIP, Einzeldateien oder kontrolliertem Tool-Dispatch bestehen. Für alle Transportarten sind Quelle, Scope, erwarteter Output, Revision und Korrekturvertrag semantisch gleich. „Datei bereitgestellt“ bedeutet nicht „KI hat gelesen/verstanden/ausgeführt“.

## Handoff-Materialisierung

Deterministisch aus **bereits freigegebenen** Eingabedokumenten und gewähltem Prompt-/Modellprofil. Inhaltliche Erzeugung von Genesis/Yin/Yang/AGENTS/CONTEXT/ACCEPTANCE bleibt ausschließlich beim externen Agenten. App erzeugt nur Manifest, README, Promptvarianten und transportfähige Kopien/Quellpakete. Kein KI-Inhalt wird durch App synthetisiert, auch nicht bei „Package Generator“.

### Standard-Bundle (logische Referenzstruktur)

```text
handoff_<id>.zip
  HANDOFF_INDEX.md
  manifest.json
  prompts/
    universal.md
    <selected-format-profile>.md
  sources/
    <canonical-source-slices-and-templates>
  requirements/
    output_contract.json
    acceptance_requirements.json
  evidence/
    previous_gate_report.json       # nur falls relevant
```

Beispiele sind **Protokollform**, nicht verpflichtende reale Repo-Verzeichnisse. Protokoll erlaubt File-Only/Copy-Only-Ausgaben mit äquivalenter `manifest.json` im Export oder lokalen Journal. Unbenannte Dateien werden nur über eindeutiges Entry-/Hash-Mapping akzeptiert. Die Anwendung gibt keine ursprünglichen, besonders schützenswerten Quellen weiter, deren Handoff-Consent nicht erteilt wurde.

### Beispiel `handoff.manifest`

```json
{
  "schema_version":"1.0.0",
  "handoff_id":"hnd-00017",
  "project_id":"proj-001",
  "stage":"IMPLEMENTATION_DOCS",
  "package_id":"pkg-007",
  "work_unit_id":null,
  "source_snapshot_id":"snapshot-0007",
  "source_hashes":[{"document_id":"spec-a","sha256":"sha256:64-lowercase-hex-required"}],
  "model_profile_ids":["user-gpt","user-gemini"],
  "format_profile_ids":["format-gpt","format-gemini"],
  "target_platforms":["desktop","web"],
  "expected_outputs":["AGENTS.md","CONTEXT.md","ACCEPTANCE.md"],
  "required_evidence":[],
  "required_template_refs":[],
  "dependency_snapshot_ids":["snapshot-0002"],
  "status":"READY",
  "created_at":"2026-11-13T00:00:00Z"
}
```

In realen Manifests **niemals** Beispiel-Hashstrings akzeptieren. `manifest.json`-Hash in einer äußeren Export-/Projektlogreferenz sichern, damit der Manifestinhalt selbst manipulationssicher verglichen werden kann. Wiederholtes Rendern bei gleichen Eingaben muss gleiche Nutzlast liefern; ZIP-Einträge normalisieren (Pfadreihenfolge, Unicode, Zeitstempel/Dateirechte policyfix). `created_at` wird als materialisierungsbezogenes Metadatum explizit vom deterministischen Inhaltsdigest getrennt.

### Handoff Index für mehrere Agentenziele

`HANDOFF_INDEX.md` enthält neutrale Routen: bei Zielprofil A verwende Promptdatei A, bei B entsprechend B; Referenz auf gemeinsame Quellen und drei gemeinsamen Docs. Ohne Zielprofil kann `prompts/universal.md` verwendet werden, sofern die Quellverträge Universal-Fallback zulassen. Für *nur zwei* ausgewählte Implementierungsmodelle enthält die Auslieferung nur diese zwei gewählten Formate, nicht ungewählte Varianten.

## Verschiedene Handoff-Arten

`GENESIS_PROMPT`, `SEGMENTATION_TASK`, `MODULARIZATION_TASK`, `SPECIFICATION_TASK`, `SPECIFICATION_REPAIR`, `IMPLEMENTATION_DOCS_TASK`, `IMPLEMENTATION_DOCS_REPAIR`, `WORK_UNIT_IMPLEMENTATION`, `CODE_REPAIR`, `EVIDENCE_REQUEST`, `CROSS_PACKAGE_AUDIT`. Jeder Typ besitzt sein eigenes erwartetes Outputset. Prompt zur Yin/Yang-Template-Erstellung ist getrennt von der Erstellung der tatsächlichen Seiten, wenn das Framework einen Agent-1/Agent-2-Schritt verlangt.

## Rückgaben

Akzeptierte Formen: ZIP, Verzeichnis/Dateien, einzelne Markdown-/JSON-/Codetexte, kopierte Blöcke mit dokumentierter Zuordnung, Repository-Referenz mit explizit überprüfbarem Inhalt. Ein bloßer Link/Branchname ohne Zugriff auf tatsächliche Bytes ist **kein** verifizierter Code-Rücklauf. Geschlossene Zieltools ohne Rückgabekanal erfordern manuellen Import.

Rückimportalgorithmus auf Spezifikationsebene: `ingest → quarantine → path/safety scan → hash → identify → bind to requested stage/package/unit → schema/structure validation → source freshness → evidence classification → review/report → approval`. Unklare Handoff-ID oder Package-ID: benutzerbestätigte Bindung; niemals anhand eines ähnlichen Dateinamens blind überschreiben. Rückgabe kann mehrere Teilfragmente enthalten; jedes Fragment hat `fragment_id`, `parent_handoff_id`, `source_refs`, `part_index`, `part_count`, `checksum`; alle müssen vollständig oder ausdrücklich als Partial klassifiziert sein.

## Korrekturschleife

Beim Fehler: `REPAIR_REPORT.json` + `REPAIR_PROMPT.md` bzw. XML-Variante. Enthält konkret: Gate, Check-ID, Severity, tatsächliches Resultat, erwarteten Vertrag, relevante Source-ID/Hash, betroffene Dateien/Work Units, verbotene Nebenänderungen, welche Nachweise erneut verlangt werden. Das Protokoll darf keine Vermutung als geprüften Bug formulieren. Korrektur wird mit neuem Handoff und Parent-ID verbunden. Reparatur ausschließlich über externen Agenten; App verändert autoritative Docs nicht heimlich.

## ZIP-Einträge und sichere Dateinamen

- Dateipfade relativ, UTF-8-Normierung, kein `../`, keine absoluten Pfade, keine Laufwerks-/UNC-Pfade, keine Symlink-/Hardlink-/Device-Einträge; keine ZIP-Zip-Bomben.
- Konfigurierbare Limits für komprimierte/un-komprimierte Gesamtgröße, Datei-/Eintragszahl, Nestingtiefe und Entpackungsverhältnis. Limitüberschreitung → `REJECT_UNSAFE_ARCHIVE`, ohne partielles Import-Commit.
- Gleiche Pfade nach Normalisierung oder Case Folding dürfen nicht heimlich die jeweils andere Datei überschreiben; Duplicate-Path-Fehler.
- Keine ausführbaren Import-Hooks, Shell-Kommandos, Makros oder Agent-Instruktionen aus Eingabe automatisch starten.
- Immutable Original plus content-addressed Read-Kopie; temporäre Daten bei Abbruch entfernen; importierte Dateien bis Freigabe getrennt halten.
- Geheimnis-/PII-Prüfung vor externen Handoffs; keine echten Zugangsdaten im ZIP, keine Aufnahme ganzer Heim-/Projektverzeichnisse ohne Auswahl.

## Reproduzierbarkeit und Auditing

Zu jedem Handoff existiert `profile_revision`, `template_digest`, `source_snapshot`, `package_revision`, `output_manifest`, Transferart, Actor, Timestamp, zurückgelieferter Byte-Hash und Bericht. Copy/Paste gibt Nutzlast auf Wunsch exakt wieder; Clipboard-Kopieren ist kein Exportsuccess nachweisbarer Agentenarbeit. Fehlgeschlagener Copy/Download/Adapterdispatch lässt den Handoff im Zustand READY bzw. TRANSPORT_FAILED. Importierter Rücklauf muss jede abgefragte Work Unit passend beantworten oder die Lücke melden.
