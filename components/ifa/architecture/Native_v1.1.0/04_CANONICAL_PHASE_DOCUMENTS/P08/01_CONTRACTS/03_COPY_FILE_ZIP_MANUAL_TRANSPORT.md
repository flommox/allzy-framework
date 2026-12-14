---
id: ifa.p08.03
phase: P08
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07
requirement_anchors: [IFA-HOF-001, IFA-HOF-002, IFA-HOF-003, IFA-HOF-007]
language: de
---

# P08.03 — Copy/Paste, Einzeldatei, ZIP und Offline

**Geltung:** Normativer P08-Architekturvertrag, keine tatsächliche IFA-Implementation und keine KI-/Codeausführung. Vorphasen bleiben byteunverändert. Bei Konflikt hat P00 bzw. der fachliche Vorgänger-Owner Vorrang; Fehlstellen werden als `UNRESOLVED` dokumentiert, nicht kreativ ergänzt.


## Manueller Transport ist first-class
1. **Copy Prompt:** P04-gerenderte UTF-8-Promptbytes in Zwischenablage kopieren; falls Clipboard-Zugriff verweigert wird, Text als Datei exportieren. Bei erforderlichen Anhängen zeigt `HANDOFF_INDEX.md` explizit die Attachmentliste; Copy allein behauptet keine Vollständigkeit. Clipboard-Längen- oder Unicode-Grenzen werden angezeigt.
2. **Dateien:** gesamte `prompts/`, `sources/` und `manifest/`-Struktur als sichere Dateien anbieten; kein Source-Bytewechsel, keine Pfadkollisionen, keine automatische Textnormalisierung.
3. **ZIP:** UTF-8-Dateinamen, relative normalisierte Pfade, feste Reihenfolge, fachliche `HANDOFF_INDEX.md`, `P08_HANDOFF_ENVELOPE.json`, `P08_TRANSPORT_MANIFEST.json`, `CHECKSUMS.sha256`, exakt die freigegebenen Quelldateien. Kompression nur Container, nie semantische Transformation. Unbekannte Dateiattribute/Symlinks werden vor Export blockiert.
4. **Offline:** Alle Kernoperationen – Paket vorbereiten, kopieren, exportieren, importieren, prüfen, Status pflegen – funktionieren ohne Netzwerk und ohne installierten Tooladapter. Die eigentliche externe KI-Nutzung darf anderswo online stattfinden.

## Nutzersicht
Eine Aufgabe bietet `Prompt kopieren`, `ZIP exportieren`, `Dateien exportieren`, `Ergebnis importieren`, `Prüfbericht`, optional `An Tool übergeben`. Kopieren/Download erzeugt ein Delivery-Journalereignis, niemals einen `AGENT_RUNNING`-Status. Beim Import wird die Handoff-ID nach Möglichkeit aus dem Envelope vorbefüllt; unklare Zuordnung erfordert bestätigten Nutzerentscheid.

## Reproduzierbarer Export
Für dieselbe Menge von Eingangsbytes, Rendererversion, ZIP-Exportformatrevision, Profil-Snapshot und Auftragsvertrag entstehen identische logische Dateien und derselbe Transport-Root-Digest. Die physischen ZIP-Bytes dürfen bei anderer Kompression/Zeitstempel variieren, sofern Inhalt und transportierter ZIP-SHA explizit erfasst werden. Die App darf fehlende Quellen nicht aus einem externen Link nachladen, nur um einen Export als fertig zu markieren.

## Fehlermeldungen
`SOURCE_UNAVAILABLE`, `SOURCE_HASH_MISMATCH`, `EXPORT_RIGHTS_BLOCKED`, `BUDGET_EXCEEDED`, `CLIPBOARD_FAILED`, `UNSAFE_EXPORT_PATH`, `ZIP_CREATION_FAILED`, `EXPORT_INCOMPLETE` erhalten konkrete betroffene Pfade/Refs, aber keine Secrets im UI-Log. Eine fehlerhafte ZIP darf nie als `EXPORTED_COMPLETE` markiert sein.
