---
id: ifa.p01.03
document_type: product_architecture
phase: P01
status: P01_DOCUMENTED_ARCHITECTURE
version: 1.0.0
p00_baseline_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
source_authority: P00_ARCHITECTURE_BASELINE_FROZEN
language: de
---

# P01.03 — Vollständiges Funktionsregister und Produktfähigkeit

## Capability-Begriff

Eine **Capability** ist eine vom Nutzer beobachtbare Fähigkeit oder prüfbare Systemfunktion; sie ist **keine** Pflicht zur Implementierung als separater Service. Die im Register `03_REGISTERS/P01_FEATURE_MATRIX.json` erfassten 12 Domänen mit atomaren Funktionen sind obligatorischer Produktumfang, soweit in P00 als MUST gesetzt. `OPTIONAL_INTEGRATION` bezeichnet nur konkrete Direktadapter/Transportkomfort, nicht die generische Adapterfähigkeit als solche. Genauer Daten-/UI-/Validatorvertrag gehört zu P02–P10.

| Domäne | Verbindliche Nutzerfähigkeit | Qualitätsgrenze | Detaileigentümer |
|---|---|---|---|
| F01 Projekt-Onboarding | Projektname, Zielplattform-Mehrfachauswahl, Modellsollprofile und Start-Handoff | Keine Zwangs-Cloud/-Credentials, kein Mobilerzwingung | P02/P03 |
| F02 Profil- und Promptverwaltung | Beliebige Provider/Modelle, lokale Modelle, Defaults/Overrides, neutrale Template-Library | Modellprofil ist Konfiguration, kein Modellexistenznachweis | P04 |
| F03 Genesis Eingang/Ausgang | Genesis-Prompt extern nutzbar; ZIP sicher importiert und quellengebunden | IFA ist nicht Genesis-Autor | P05 |
| F04 Segmentierung/Modularisierung | Externe Block-/Modulplanung mit getrennten Reviewgates | IFA erfindet keine Module/Work Units | P05 |
| F05 Yin/Yang | Quell-/templategebundene Handoffs und Gate-A-Rückprüfung | fehlender Templateinhalt `BLOCKED`, Semantik `NEEDS_REVIEW` | P06 |
| F06 Docs-Package | Yin/Yang → extern erzeugte drei kanonische Dokumente; Gate B | keine modellabhängige zweite fachliche Wahrheit | P07 |
| F07 Code/Work Units | Work-Unit-Handoff, Rückgabe und Gate C | IFA startet niemals Code/Builds/Tests | P09 |
| F08 Handoff-Transporte | Copy, einzelne Dateien, ZIP, Manifest, Repair-Handoff | kein Versand-/Ausführungserfolg vorgetäuscht | P08 |
| F09 Batch/Fragment | stabile IDs, Gruppen/Teilrückläufe, Routing, Dedupe, stale | keine semantische Zusammenführung neuer Bedeutung | P08 |
| F10 Fortschritt/Revision | getrennte Statusachsen, Approval-/Audit-Spur, Impact/Invalidation | manuelles Häkchen ist kein Prüf-PASS | P03/P09 |
| F11 Prüfung/Integrität/Security | statische Validierung, Nachweise, Importgrenzen, Warnung/Blocker | untrusted Inputs niemals ausführen | P06/P07/P09/P10 |
| F12 Lokale Portabilität/Externe Adapter | Offline, Backup/Restore, optionaler generischer externer Handoff | kein konkretes Drittsystem erforderlich | P03/P08/P10 |

## Core-Path / Extensions

**Jede Nutzerfähigkeit benötigt eine ausführbare (später zu implementierende) manuelle Route:** Profilwahl → Handoff in Copy/Datei/ZIP → externe Agentenantwort → Import → gatebezogener Report → Freigabe/Repair. Die optionalen externen Adapter ergänzen die Strecke; dürfen nie die einzige Route zur Materialisierung, Korrektur oder zum Rückimport sein. Eine optionale Prompt-Library-Importquelle darf lokale eigene Templateeingaben nicht verhindern.

## Verbindliche Akzeptanzbeispiele

- **F01:** Auswahl `macos + web` ohne `ios/android` bleibt technisch gültig; zusätzlich Server, Windows, Linux etc. werden durch die spätere Taxonomie unterstützt.
- **F02:** Ein frei angelegtes Modell besitzt `context_limit = unknown`. Handoff zeigt `SIZE_UNVERIFIED`, nie „unbegrenzt“.
- **F03:** App zeigt Startprompt ohne „KI starten“ und wartet nach Export ausschließlich auf manuellen Import.
- **F04:** Bei nicht genehmigter Modularisierung wird weder Yin/Yang noch Coding freigegeben.
- **F05:** Yin/Yang mit korrekter Syntax, aber fehlender Requirement-Abdeckung gilt nicht Full PASS.
- **F06:** Die drei Dateien werden einmal fachlich erstellt; XML-/Markdown-Prompts werden daraus abgeleitet, ohne `ACCEPTANCE.md` umzuschreiben.
- **F07:** Mehrere Work Units sind nacheinander oder graphzulässig parallel bearbeitbar; ein Coding-Handoff verlangt exakt eine Unit.
- **F08:** Kopieren und Exportieren behauptet keine Ausführung/Annahme durch ein KI-Modell.
- **F09:** 9/10 Fragmente zurück ergibt `PARTIAL`, nicht `COMPLETE`.
- **F10:** Ändert sich der Quell-Hash, bleiben alte Abnahmen sichtbar, sind für die neue Revision jedoch nicht current.
- **F11:** ZIP mit `../`-Pfad wird zurückgewiesen/quarantänisiert, bevor Inhalte in Nutzerdaten gelangen.
- **F12:** Adapterfehler ändert Gate-Status nicht und verhindert nicht manuelle ZIP-Übergabe.

## Produktfähigkeit versus Implementierungsnachweis

Das Register dokumentiert **SOLL-Fähigkeiten**. P01 kann ihre Existenz in der Anforderungskette bestätigen, aber ohne Code, UI und Testlauf keinen Fertigstellungs-PASS für eine dieser 12 Domänen erteilen. Implementierungs-/Testevidenz gehört P09/P10 oder zu einem späteren echten Software-Release.
