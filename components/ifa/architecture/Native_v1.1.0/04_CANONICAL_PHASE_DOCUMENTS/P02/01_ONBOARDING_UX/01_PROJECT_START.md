---
id: ifa.p02.01
phase: P02
version: 1.0.0
status: P02_DOCUMENTED_ARCHITECTURE
source_authority: P00_AND_P01
p00_zip_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_zip_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
requirement_anchors: [IFA-ONB-001, IFA-ONB-008]
language: de
---

# P02.01 — Projektstart, lokale Projektidentität und geführter Einstieg

**Status und Reichweite:** Normativer P02-Bedienvertrag, keine implementierte Oberfläche. Die auf P03–P10 entfallenden technischen Verifikations-, Schema-, Adapter- und Promptformate werden nicht vorweggenommen. Alle Anforderungen gelten für den vollständigen manuellen Ablauf ohne KI-Verbindung.

**P00-Anker:** IFA-ONB-001, IFA-ONB-008. [P00 `02_CONTRACTS/13_UI_UX_ONBOARDING.md`; P01 `01_PRODUCT_MASTER/02_STAKEHOLDERS_AND_JOURNEYS.md`].

## 1. Ziel und Startvarianten
Ein neues Projekt erhält einen frei gewählten, sichtbaren Namen und einen **lokalen** Projektbereich. Daneben existiert „Bestehendes Projekt öffnen/wiederherstellen“, das nur über Nutzeraktion geladen wird. Es gibt keine Registrierung, Provider-Anmeldung oder Cloudpflicht. Der Name ist Präsentationsmetadatum; eine später durch P03 zu definierende stabile `project_id` ist davon unabhängig. Umbenennen verändert keine Quellen-IDs. Bestehende Genesis-Dateien können bereits beim Einstieg angegeben werden, müssen aber denselben Quarantäne-/Reviewpfad wie spätere Imports durchlaufen.

## 2. Onboarding-Flow mit schrittweiser Datenerfassung
| Schritt | Pflicht? | Eingaben | Aktion | Ergebnis |
|---|---|---|---|---|
| O1 Projekt | Name ja | Name, optional Kurzbeschreibung, lokaler Ablageort | „Weiter“ validiert Name/Schreibbarkeit; kein Netzwerk | lokaler Entwurf |
| O2 Ziele | Auswahl der Zielplattformen oder explizit „noch offen“ | Multi-Select, optionale Detailfilter | Unabhängigkeit von Modellwahl erläutern | Zielprofil-Entwurf |
| O3 KI-Präferenzen | Nur soweit zur sofortigen Übergabe benötigt | Genesis-Zielmodell, weitere phasenbezogene Defaults, mögliche Coding-Modelle | Profil erstellen oder vorhandenes übernehmen | phasenabhängiger Entwurf |
| O4 Promptquelle | valide Vorlage für Export nötig | Standard, eigene Vorlage, Import aus Library | Quellen-/Versionsvorschau | auflösbarer Prompt-Entwurf |
| O5 Genesis-Handoff | expliziter Export | vollständig gerenderter Text, Quellen, Modellformat | Kopieren/Datei/ZIP | Handoff-Snapshot und erwarteter Rücklauf |
| O6 Rückkehr | keine sofortige Rückgabe nötig | Genesis-ZIP/Dateien | sicherer Import und Quellenreview | nächster Workflow-Schritt |

**Kein großer Fragebogen:** Der Nutzer kann optionale Einstellungen später vornehmen. Die UI zeigt Pflichtfelder nur für den aktuellen Schritt; ergänzende Profile sind in „Erweitert“ zugänglich. Das einzige unbedingte Projektfeld ist ein benannter Projektkontext. Fehlende Pflichtquellen blockieren erst den betroffenen Export, nicht die Anlage des lokalen Entwurfs.

## 3. Feldverträge und Interaktion
- `project_name`: Unicode, führende/trailing Leerzeichen für die Identitätsanzeige kontrolliert behandeln; leer/Whitespace blockiert „Projekt anlegen“. Kein unbelegtes, fest verdrahtetes Maximallimit; lokal notwendige Pfadgrenzen werden gesondert als technische Validation angezeigt. Der Anzeigename wird **nie** ungefiltert zum Dateipfad.
- `project_description`: optionaler menschenlesbarer Text, keine Quelle für implizites Human Intent.
- `workspace_location`: vorgewählte lokale sichere Lage oder Nutzerauswahl. Validierung auf Pfad, Schreibrechte und Quellkonflikte; keine automatisierte Verzeichnissuche in privaten Bereichen.
- `target_platforms`: gesonderte Auswahl, auch „unbestimmt“ möglich; keine automatische Mobilaktivierung.
- `preferred_models`: pro Phase editierbare Vorschlagswerte, keine erzwungenen Provider-/Keyfelder.
- `prompt_selection`: referenziert später auflösbare Vorlage/Version; keine Prompt-Synthese im Dialog.
- Benutzer kann „Zurück“ ohne semantischen Datenverlust nutzen; beim Abbrechen bleiben nur ausdrücklich gespeicherte lokale Entwürfe. Unfertige Projekte erscheinen als „Einrichtung offen“, nicht „Genesis in Bearbeitung“.

## 4. Screen O1 / Projektstart
**Layout:** Titel und ein verständlicher Ein-Satz-Zweck, Name im ersten Fokusfeld, Projektordner-Auswahl darunter, ein einzelner Primär-CTA „Projekt erstellen & fortfahren“, Sekundäraktion „Bestehendes Projekt öffnen“. Zusätzliche Erläuterungen nicht als überlagernder Modalzwang. Ordnerkonflikt zeigt exakten Zielordner und Option „Anderen Speicherort wählen“ oder „Bestehendes öffnen“, niemals Überschreiben als Default.

**Abbruchfälle:** Schreibrecht fehlt → `BLOCKED_STORAGE_PERMISSION`, Name leer → Feldvalidierung, Dateninkonsistenz bei Wiederherstellung → read-only Review/Restore, fehlende Vorlage → Projekt darf existieren, Export blockiert und Quelle genannt. Erstellung erst nach Commit mit lokaler Revisionsreferenz als erfolgreich melden (P03 implementiert Atomik).

## 5. Wechsel vom Onboarding zum Board
Nach vollständigem Export wird die aktuelle Aufgabe angezeigt: „Genesis extern erstellen und Ergebnis importieren“. Export zeigt weder „KI arbeitet“ noch eine errechnete Fertigstellungszeit. Falls nur ein Prompt kopiert wurde, lautet die Transportanzeige „In Zwischenablage kopiert“; eine erfolgreiche KI-Annahme ist unbekannt. Eine neue Session öffnet dieselbe Stelle über gespeicherte lokale Metadaten, niemals über angenommene Provider-API-Verfügbarkeit.

## 6. Accessibility und Prüfbarkeit
- Screenreader liest Pflicht/optional, Fehler im Feldkontext; Fokus folgt dem Schritt, nicht neu gestarteten Animationen.
- Vor einem destruktiven „Projekt löschen“ steht eine eindeutige Bestätigung mit Betroffenen-Anzeige; eigentliche Delete-/Restore-Persistenz P03/P10.
- Autosave/Entwurf, falls umgesetzt, benötigt sichtbare Bestätigung und darf kein Approval auslösen.
- Akzeptanz: leeres Projekt manuell anlegen, Provider/Key fehlen, lokaler Speicher vorhanden → Projektentwurf erfolgreich; der Genesis-Export wird erst bei validem Template freigegeben.
