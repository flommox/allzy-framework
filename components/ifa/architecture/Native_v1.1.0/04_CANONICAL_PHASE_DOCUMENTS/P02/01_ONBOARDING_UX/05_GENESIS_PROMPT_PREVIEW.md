---
id: ifa.p02.05
phase: P02
version: 1.0.0
status: P02_DOCUMENTED_ARCHITECTURE
source_authority: P00_AND_P01
p00_zip_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_zip_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
requirement_anchors: [IFA-ONB-005, IFA-ONB-008]
language: de
---

# P02.05 — Genesis-Promptvorschau, Copy- und Exportentscheidung

**Status und Reichweite:** Normativer P02-Bedienvertrag, keine implementierte Oberfläche. Die auf P03–P10 entfallenden technischen Verifikations-, Schema-, Adapter- und Promptformate werden nicht vorweggenommen. Alle Anforderungen gelten für den vollständigen manuellen Ablauf ohne KI-Verbindung.

**P00-Anker:** IFA-ONB-005, IFA-ONB-008. [P00 `02_CONTRACTS/13_UI_UX_ONBOARDING.md`; P01 `01_PRODUCT_MASTER/02_STAKEHOLDERS_AND_JOURNEYS.md`].

## 1. Der einzige aktive Einstieg
Ein gültiges neues Projekt zeigt unmittelbar die Aktion „Genesis-Prompt vorbereiten“, nicht „Genesis erstellen“. Genesis entsteht vollständig extern, einschließlich ggf. separat gewähltem Full-/Compact-Modus. UI kann einen von Quellen gedeckten Umfang empfehlen, aber keinen unbekannten Human Intent ausfüllen.

## 2. Vorschaugliederung
1. Ziel- und Modellkonfiguration mit Profil-/Format-Revisionshinweis.
2. Verwendete Genesis-Template-ID, Sprache, Version und Source-Hash.
3. Explizit eingeschlossene Zielplattformen und vorhandene Benutzerangaben.
4. Vollständig gerenderter kopierbarer Text (inkl. XML-Format, falls als verifiziertes Formatprofil konfiguriert).
5. Erwartetes Rückgabeformat: Genesis-Dokumente/ZIP + Source-/Ergebnismanifest gemäß Handoffvertrag.
6. Fehlende Variablen, Quellen, Kontextbudget- und Privacy-Warnungen.
7. Separate Buttons: „Prompt kopieren“, „Prompt als Datei“, „Handoff als ZIP“, „Vorschau schließen“.

## 3. Kein Shadow-Execution-Verhalten
`Copy` fordert nur Zwischenablage-Berechtigung und zeigt erst nach tatsächlichem Clipboard-Erfolg „Kopiert“; fehlender Clipboard-Zugriff → Datei-Export anbieten. `Export` muss den tatsächlich geschriebenen Inhalt und sicheren lokalen Zielpfad bestätigen; kein „An KI versendet“. `Send with …` gehört als optionaler Adapterweg zu P08 und ist im manuellen Onboarding nicht Voraussetzung. Ein kopierter Prompt ist nicht „von Claude angenommen“, selbst wenn das Claude-Modell konfiguriert wurde.

## 4. Modellspezifische Darstellung ohne fachliche Abweichung
Universal Markdown, XML mit korrekt escaped Daten und später andere ausgewählte Formate können dieselbe Inputrevision darstellen. Quellenreferenzen und Work Contract dürfen durch Formatwechsel nicht still geändert werden. Falls die gewählte Promptvorlage nicht vorhanden ist, kein pseudo-komplettes Beispiel als echtem Prompt verkaufen. Fehlende Kontextgrenzen → Hinweis auf unsichere Schätzung; keine heimliche Source-Kürzung. Die Ausgabe darf im UI anhand von Sektionen gezeigt werden, Export muss jedoch den kompletten Handoffvertrag enthalten.

## 5. Zurück zum Workflow
Nach bestätigtem Export erscheint eine explizite Rückgabeanweisung: „Extern Genesis erstellen; Ergebnis als ZIP/Dateien importieren“. Es kann daneben eine manuelle Checkbox „extern übergeben“ geben; `work_status` wird geändert, nicht `verification_status`. Abbruch des Providers braucht keinen Ersatzprovider und keinen neuen Projektentwurf.

## 6. Fehlerfälle und Accessibility
- Fehlender Source-Hash: `BLOCKED_SOURCE_INCOMPLETE`; Source-ID verlinken, korrigierbaren Pfad nennen.
- Prompt über Größenbudget: Warn-/Blocker mit erlaubter Aufteilungsentscheidung, kein automatisches Löschen.
- Nicht erlaubte vertrauliche Datei: Source-Preview und Exclude-Entscheidung vor Export.
- Code/XML werden als Text kopierbar, mit sichtbaren Escape-Zeichen und ohne unsichere Rich-Text-Ausführung angezeigt.
- Screenreader kann Prompt-Vorschau Abschnitt für Abschnitt navigieren; langer Text lässt sich selektiv kopieren; vollständige Kopie bleibt ein expliziter Button.

## 7. Prüffälle
Nur Copy gewählt → `delivery_status=copied`, keine Agent-Fertigstellung. XML-Profil + `&<` im Projektname → escaped Darstellung ohne Änderung des ursprünglichen Namens. Missing Template → Export gesperrt. Multi-Plattformziel → Prompt nennt genau gewählte Targets.
