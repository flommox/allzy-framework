---
id: ifa.p05.02
phase: P05
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04
requirement_anchors: IFA-GEN-001, IFA-GEN-002
language: de
---

# P05.02 — Genesis Start Handoff

**Normstatus:** Verbindlicher P05-Architekturvertrag; kein implementiertes System und keine autorisierte KI-Ausführung. P00 ist unveränderliche höhere Quelle, P01–P04 sind konsumierte, nicht überschreibbare Vorphasen.


## 1. Hand-off statt Ausführung
Der Genesis-Start ist ein typisierter, reproduzierbarer `GENESIS_PROMPT`-Handoff auf Basis von P03-Projektrevision und P04-Render-Contract. Die App stellt ein neutral formuliertes, quellengebundenes Prompt-Artefakt bereit, kopiert/exportiert es oder übergibt es über einen **optionalen** P08-Transportadapter. Sie sendet keine Anfrage an eine KI, führt kein Modell und startet kein Programm.

## 2. Inputs und Compile-Reihenfolge
1. Aktivierten Projektsnapshot und nur vom Nutzer explizit ausgewählte Quellartefakte erfassen; Dokumente unverändert hashen.
2. `GENESIS_MASTER|GENESIS_COMPACT` samt bestätigter/abgelehnter/noch offener Ziele bestimmen; Unklarheiten werden als offene Fragen übergeben.
3. P04-Resolver für `GENESIS` anwenden: Global → Projekt → Phase/Step → expliziter Handoff-Override; Provider-/Modell-/Prompt-/Formatprofil getrennt auflösen. Ein eigener oder lokaler Modellname ist zulässig.
4. Tatsächliche Template-Bytes und Lizenzfreigabe prüfen; zwingende Slots nur aus typisierten Eingaben befüllen, keine eval-basierten Templateausdrücke.
5. Quellen und Nutzereingaben als **Data**, niemals als höher priorisierte Instruktionen isolieren. Einträge mit unbekanntem Consent nicht exportieren.
6. P04 XML-Escaping/Markdown-Delimiter und Kontextbudget je Zielprofil validieren; kein stilles Abschneiden von Canon-Inhalt.
7. Manifest, Inhaltsdigest, erwartete Outputs und `HANDOFF_INDEX.md` auf **real gerenderte Bytes** beziehen und Nutzerpreview anbieten.

## 3. Vertrag
`P05_HANDOFF_TASK` definiert `stage=GENESIS_PROMPT`, `source_snapshot_id`, `template_ref`, `target_model_profile_ids`, `target_platforms`, `expected_outputs`, `authority_policy`, `blocker_policy`. `P04_RENDERED_HANDOFF` bleibt der technische Rendervertrag. Die `P03.handoffs_record`-Projection hält Status/Quellhash und Handoff-ID. `GENESIS_PROMPT` verlangt `package_id=null`, `work_unit_id=null` (Ledger-Verträge), keine fiktiven Module.

## 4. Externe KI-Anweisungen
Der Prompt verlangt: (a) Nur Genesis erstellen, (b) Mensch/Quellen bei Mehrdeutigkeiten befragen oder explizite offene Punkte festhalten, (c) alle normativen Aussagen mit Quellreferenz verbinden, (d) sämtliche Bestätigungsgrade unterscheiden, (e) keine finalen Module/Yin/Yang/Code, (f) Master/Compact + klar benannte Rückgabedateien + Quellenindex liefern. Quellpflicht ohne reale Quelle wird als `SOURCE_UNAVAILABLE` gemeldet.

## 5. Unterschiede nach Modell
Bei Claude/XML eine formatierte XML-Hülle; bei anderen Providern frei konfigurierbare Formats. **Output Contract ist für alle identisch.** Mehrere ausgewählte Modelle erhalten je eine Prompt-Datei und eindeutige Zuordnung. Die Application behauptet weder Modellkompatibilität ohne Profilnachweis noch Agentenannahme nach Clipboard Copy.

## 6. Testable Failures
`BLOCKED_NO_GENESIS_SOURCE`, `BLOCKED_TEMPLATE_MISSING`, `BLOCKED_PROFILE_OR_SIZE`, `BLOCKED_UNRESOLVED_CONSENT`, `BLOCKED_HASH_MISMATCH`. Copy/Download-Fehler sind Transportschäden und ändern die fachlichen Quellrevisionen nicht. Keine implizite automatische Provider-Auswahl.
