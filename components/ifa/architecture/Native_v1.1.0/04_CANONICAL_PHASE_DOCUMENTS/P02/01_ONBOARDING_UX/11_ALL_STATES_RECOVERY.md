---
id: ifa.p02.11
phase: P02
version: 1.0.0
status: P02_DOCUMENTED_ARCHITECTURE
source_authority: P00_AND_P01
p00_zip_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_zip_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
requirement_anchors: [IFA-ONB-008, IFA-ONB-009, IFA-ONB-010]
language: de
---

# P02.11 — Empty, Loading, Fehler, Recovery, Offline und Datenkonflikte

**Status und Reichweite:** Normativer P02-Bedienvertrag, keine implementierte Oberfläche. Die auf P03–P10 entfallenden technischen Verifikations-, Schema-, Adapter- und Promptformate werden nicht vorweggenommen. Alle Anforderungen gelten für den vollständigen manuellen Ablauf ohne KI-Verbindung.

**P00-Anker:** IFA-ONB-008, IFA-ONB-009, IFA-ONB-010. [P00 `02_CONTRACTS/13_UI_UX_ONBOARDING.md`; P01 `01_PRODUCT_MASTER/02_STAKEHOLDERS_AND_JOURNEYS.md`].

## 1. Universelle Statuskomponente
Jede Oberfläche unterscheidet mindestens `EMPTY`, `LOADING`, `READY`, `AWAITING_EXTERNAL`, `PARTIAL`, `BLOCKED`, `FAILED`, `NEEDS_REVIEW`, `STALE`, `OFFLINE`, `ADAPTER_UNAVAILABLE`, `RESTORE_CONFLICT`, `SUCCESS_VERIFIED`. Die Statuskomponente enthält **Titel, Ursache, konkreten Scope, prüfbaren Nachweis soweit vorhanden und nächste mögliche Aktion**. „Erfolg“ ohne tatsächlich abgeschlossenen lokalen Vorgang oder belegte Prüfung ist nicht zulässig.

## 2. Screen-State-Matrix
| Ansicht | Empty | Lade-/Fehlerfall | Next action |
|---|---|---|---|
| Projekte | Keine lokalen Projekte | Speicherort nicht lesbar | Projekt anlegen / Lokalen Ort wählen |
| Onboarding | Keine Vorlage/Provider konfiguriert | Verweis fehlt | Profil/Vorlage importieren; Projekt als Entwurf speichern |
| Genesis | Noch kein Rücklauf | Template/Export blockiert | Prompt exportieren / Eingänge prüfen |
| Import | Keine Dateien ausgewählt | ZIP gefährlich, unvollständig, Konflikt | Bericht anzeigen, korrigierte Datei wählen |
| Seg/Mod | Keine genehmigten Blocks/Module | Source fehlt, unzugeordnet | externen Handoff erstellen / Review |
| Specs | Keine Yin/Yang-Paare | Gate A needs review | Quellen/Report anschauen, Repair |
| Packages | Keine genehmigten Packages | Dependency blockiert | Modulplanung bearbeiten lassen |
| Handoff | Keine zielgültige Work Unit | Modell/Format/Size blockiert | Auswahl ändern / zulässigen Fallback bestätigen |
| Returns | Noch kein Ergebnis | Partial/falsche Parent-ID | Import / Link-Review |
| Validation | Noch keine Reports | `STALE`, Evidence fehlt | Gate vorbereiten / Belege ansehen |
| Settings | keine eigenen Profile | Adapter fehlt/offline | Profil erstellen / manuell weiterarbeiten |

## 3. Fehlerkommunikationsschema
Jeder Blocker präsentiert maschinenlesbare Rule/Issue-ID in Details, aber der Haupttext ist klare Handlung: „Yin-Dokument X fehlt (Quelle: Package 07, Snapshot S12). Lade den fehlenden Rücklauf hoch oder bereite einen Korrekturauftrag vor.“ Nicht zulässig sind generische „Etwas ist schiefgelaufen“, automatische Lösungserfindung oder verdeckte Sprünge.

## 4. Recovery und Abbruch
Ein langer ZIP-Import hat progress/cancel. Abbruch hinterlässt keine halb genehmigten Kandidaten. Wiederaufnahme nach Crash öffnet den zuletzt vollständig committed Stand und kennzeichnet unvollendete Imports, sofern nach P03 sicher wiederherstellbar. Ein bereits extern begonnener Agentenjob wird nicht behauptet; Nutzer kann Handoff erneut exportieren. Offline ist Normalbetrieb für lokale Funktionen; bei fehlendem optionalem Adapter erscheint ein manueller Pfad, keine Blockade.

## 5. Stale, Versionskonflikte und Multiwriter
Warnung enthält alte und neue Source-Hashes, betroffene Handoffs/Approvals und explizit offene Scope-Analyse. Wenn Auswirkung nicht bestimmbar, `NEEDS_REVIEW_SCOPE_UNKNOWN`; kein blindes Universal-Reset und kein stilles „unabhängig“. Gleichzeitige Änderungen an demselben Candidate führen zu Konfliktdialog (Vergleich, eine Version explizit wählen oder getrennt aufbewahren), keine Last-Write-Wins ohne Hinweis.

## 6. Aufbewahrung und sicherer Export
History zeigt Download-/Copy-Provenienz ohne Nutzungstelemetrie zu erfinden; sensitive Inhalte sind standardmäßig nicht in Vorschau oder Logs ausgeschrieben. Lokale Lösch-/Restore- und Migrationstechnik wird von P03/P10 definiert; UI stellt Risiko, Anzahl betroffener Dateien und Rückkehrmöglichkeit dar.

## 7. Negativtests
- Externer Agent nicht erreichbar: keine Endlosschleife, Copy/ZIP weiter verfügbar.
- 1000 Dateien, Import abgebrochen: kein neues `APPROVED`-Artefakt.
- Zwei Handoffs über denselben Source-Hash importiert: eindeutige Zuordnung, keine Doppelzählung.
- Prüfung `STALE` plus manuell erledigt: Board bleibt stale.
- Schmaler Viewport/Zoom: Fehlertext und Aktionsbutton ohne horizontales Abschneiden erreichbar.
