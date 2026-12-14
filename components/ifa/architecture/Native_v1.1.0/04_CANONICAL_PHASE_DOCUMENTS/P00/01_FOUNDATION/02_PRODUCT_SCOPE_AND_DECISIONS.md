---
id: ifa.p00.02_product_scope_and_decisions
title: "P00.02 — Produktmaster, Zielgruppen, Grenzen und bestätigte Entscheidungen"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.02 — Produktmaster, Zielgruppen, Grenzen und bestätigte Entscheidungen

## Produktdefinition

Die Application ist eine lokale, eigenständige Arbeitszentrale für den kontrollierten Durchlauf externer KI-gestützter Framework-Arbeit. Nutzer konfigurieren Projekt und Zielplattformen, wählen Modell- und Promptprofile, übergeben Arbeitspakete manuell oder per optionalem Tooladapter an ihre eigenen Agenten, laden Ergebnisse zurück und verwalten überprüfbare Stufenfreigaben. Sie ist **nicht** der Autor von Genesis, technischen Verträgen, Implementierungscode oder den drei Execution-Dokumenten.

## Primäre Zielgruppen und Nutzungsfälle

- Einzelentwickler mit langen, mehrteiligen KI-Projekten und verschiedenen Provider-/Modellabos.
- Teams mit getrennten Spezifikations-, Implementierungs- und Auditagenten; autoritative Entscheidungen bleiben menschlich.
- Entwickler mit rein lokaler, self-hosted oder gemischter Modellnutzung.
- Große Projekte mit Hunderten Dokumenten, Fragmenten, Work Units und mehreren Überarbeitungsrunden sowie kleine Tool-Projekte mit Genesis Compact / Compact Yin / Direct-Scope-Sicherheitsregeln.
- Workflows mit häufigem Kontext-/Providerwechsel, ZIP/Copy-Handoffs und schrittweiser manueller Übergabe ohne Remote-Steuerung.

## Vollständige Funktionsdomänen

1. **Projekt- und Onboarding-Manager:** Projektname, Projekttyp, Zielplattform-Mehrfachauswahl (z. B. Desktop + Web ohne Mobile), architekturrelevante Plattformdetails optional, freie Phase-/Schrittstandardmodelle, Modellprofile, Vorlage und Ausgabemodus.
2. **Modell-/Promptprofilverwaltung:** beliebige Provider, selbst benannte lokale/remote Modell-IDs, eigene Adaptervorlagen, globaler Standard, Projekt-Override, Phasen-Override, Handoff-Override, Providerwechsel ohne Mutation kanonischer Dateien, kein Zwang zur API-Verbindung.
3. **Prompt-/Template-Library:** neutrale versionierte Template-Sammlung, frei importier-/erweiterbar, XML-Struktur oder anderes Format nur wenn das Profil es fordert, keine vorgetäuschte Hersteller-„Optimierung“ ohne belastbare Referenz.
4. **Genesis-Prompt-Ausgabe und Genesis-ZIP-Eingang:** Externer Genesis-Prozess; die App validiert Struktur, Metadaten, Quellen und deklarierte offene Punkte.
5. **Segmentation-/Modularization-Handoffs:** Aufgaben, Quellen, grenzenbezogene Pakete, Rückimport, kontrollierte Modul-/Submodulplan-Freigabe; fachliche Zerlegung entsteht extern, nicht in App.
6. **Yin/Yang-Spezifikations-Handoffs und Gate A:** Templates nur als wirklich vorhandene Inhalte referenzieren, externe Yin-/Yang-Arbeit und Rückprüfung gegen Genesis, Modul-/Blockbezüge, Typen und Paare.
7. **Implementation-Docs-Handoff und Gate B:** Freigegebene Yin/Yang-Pakete an externen KI-Agenten; Rückgabe/Prüfung der *gemeinsamen, modellneutralen* `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md` pro Package; externe Erstellung explizit, keine Eigenproduktion.
8. **Execution-Handoff und Gate C:** Work-Unit-einzelne Codeaufträge an gewählten Agenten, Rückimport von ZIP/Dateien/optional Repository-Revision; Prüfberichte und externer Testnachweis.
9. **Handoff-Transport:** Copy/Paste, Copy Blocks, einzelne Dateien, ZIP-Bundles, lokale Folder/Drop, optionale generische CLI/URI/IPC-/OS-Sharing-Adapter; dieselben manifestierten Inhalte und IDs.
10. **Batch/Fragment-Handoff:** Mehrere getrennte Fragmente, Work Units, Paketgruppen und Modellausgaben mit stabilen IDs, Integrität und individuellem Rücklauf; keine unkontrollierte semantische Vermischung.
11. **Projektfortschritt und Korrekturkreisläufe:** frei prüfbare Checklisten, Handoff-Historie, Gate-Status, Konflikte, Revisionen, stale-Impact-Propagation, Fehlerreport, Freigabe durch berechtigten Nutzer, nächste zulässige Stufe.
12. **Import/Export und Offline:** Lokale projektbezogene Daten, keine obligatorische Cloud, nachprüfbare Exporte, reproduzierbare Importnachweise und einfache Wiederherstellung.

## Explizit ausgeschlossen

- Integriertes Genesis-Interview/Genesis-Autorensystem; Prompt wird bereitgestellt, Genesis vollständig außerhalb erstellt.
- Eigene programmierende KI, eingebauter Agentenruntime, autonome Tool-Ausführung oder Scheduling von KI-Aufträgen.
- Vollständige IDE, Embedded-Codeeditor, selbständige Builds/Tests, Installer, Deployment oder Laufzeitprüfung fremder Projekte.
- Proprietäre Ökosystembindung, zentrale Cloud-Pflicht, Kosten-/Lizenz-/Commercial-Funktionen fremder Plattformen.
- Ein zweiter Memory-Core, vollständiger Suchserver, zweiter Git-Host, vollständiger Dokumentenprozessor; stattdessen Framework-Verträge oder externe Funktionen nutzen.
- Reine Visualisierung ohne Nutzen; jede Ansicht dient Handoff, Validierung, Status oder Review.
- Anbietergebundene kanonische AGENTS/CONTEXT/ACCEPTANCE Varianten: Unterschiede ausschließlich in Prompts/Adapter-Metadaten, nicht in fachlicher Autorität.

## Trade-offs / bewusste Architekturentscheidungen

- **Manueller Prozess zuerst, immer vollwertig:** direkte API-/Toolintegration ist Komfort, nicht Voraussetzung. Der Nutzer kann über Browser/Agenten-UI kopieren, Dateien herunterladen, Agentenergebnisse exportieren und in die App zurückladen.
- **Kein eigener KI-Aufruf bedeutet begrenzte Semantik:** App kann autoritatives Wissen nicht erraten. Ein menschlicher Freigabeschritt oder extern belegter Review kann erforderlich sein.
- **Mehrere Implementierungsmodelle:** Ein Package hat einen gemeinsamen kontraktualen Kern und `N` formatierte Prompt-/Handoffvarianten. Im Projekt-Onboarding sind Modelle nur erwartete Kandidaten; die spätere Work-Unit-Auswahl kann abweichen.
- **Zielplattform ≠ Agentenplattform ≠ Modell:** Desktop/Web/Mobile-Mehrfachzielwahl hat fachlichen Einfluss; KI-Ausgabeformat und Agenten-Transport sind getrennte Dimensionen.
- **Keine Ausführung in der App:** Statische Analyse/Schema-/Evidenzprüfung findet lokal statt, externe Build-/Testausführung nur beim Agenten/Nutzer; fehlende Evidenz ist nicht „erledigt“.

## Freigabekriterien für den Produktumfang

Ein funktionsfähiger künftiger Build erfüllt den gesamten im Register `P00_REQUIREMENTS.json` dokumentierten Normumfang. Kein Feature darf als „optional“ deklariert werden, wenn es hier als Pflicht gesetzt ist. Insbesondere eigene Provider, manuelle Handoffs, Mehrfachplattformen, externer Docs-Generator, Gate A/B/C, Fragment-Batching, sichere Rückführung und Stale-Invalidation sind Pflichtfähigkeit. **Optional** sind konkrete Dritt-App-Adapter und direkte Modellkommunikation; eine KI-Ausführung innerhalb der App bleibt ausgeschlossen, auch bei Adapterbenutzung.
