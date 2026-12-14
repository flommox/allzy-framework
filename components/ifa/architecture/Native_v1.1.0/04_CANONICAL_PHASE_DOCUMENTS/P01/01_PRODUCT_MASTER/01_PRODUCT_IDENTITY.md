---
id: ifa.p01.01
document_type: product_architecture
phase: P01
status: P01_DOCUMENTED_ARCHITECTURE
version: 1.0.0
p00_baseline_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
source_authority: P00_ARCHITECTURE_BASELINE_FROZEN
language: de
---

# P01.01 — Produktidentität, Wertangebot und Zielgrenzen

## Mission und Zweck

Die **Integrated Framework Application** (kurz IFA, Bezeichnung als Arbeitsname) bündelt die Bedienung bereits vorhandener methodischer Framework-Verträge zu einem nachvollziehbaren Import–Handoff–Review–Freigabe-Ablauf. Sie ist keine IDE und keine Wissensdatenbank als Selbstzweck. Ihr messbarer Nutzen ist das Verhindern von verlorenen Anforderungen, falschen Quelle-/Modellständen, vermischten Work Units und unbelegten Fertigmeldungen bei extern durchgeführten KI-Arbeiten.

**Zentrales Problem:** Eine vollständige Genesis ist häufig größer als ein einzelnes KI-Gespräch. Nach der externen Segmentierung, Modularisierung und Spezifikation entstehen zahlreiche voneinander abhängige Arbeitspakete. Ohne gemeinsame Steuerung kann ein späterer Agent mit falscher Version, unvollständigem Kontext, nicht freigegebenem Yin/Yang oder unklaren Akzeptanzkriterien arbeiten. Die IFA löst das über IDs, Source-Snapshots, Handoff-Manifeste, Rückimport und evidenzbasierte Freigaben. **Sie schreibt die Inhalte nicht selbst.**

## Präzise Abgrenzung

- **Methodische Norm:** Framework Core definiert Reihenfolge, Terminologie, Yin/Yang-Verträge, Templates, Source-Authority und Conformance. Die IFA konsumiert diese Normen und verändert sie nicht.
- **Fachliche Autorenschaft:** Nutzer und externe, frei gewählte KI-Agenten erzeugen Genesis, Segmentierung, Modularisierung, Yin/Yang, `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md`, Code und externe Testnachweise.
- **Verantwortung der IFA:** Projektkonfiguration, Modell-/Promptprofil-Auswahl, Quellenprüfung, deterministische Handoff-Materialisierung, sichere Im-/Exporte, Zuordnung der Rückgaben, begrenzt statische Prüfungen, Ungewissheitskennzeichnung, Gate-/Revisionsprotokoll und Freigabe-Koordination.
- **Ausdrücklich keine IFA-Autorenschaft:** keine fachliche Modulplanung, keine semantische Dokumenterstellung, keine automatische Reparatur autoritativer Artefakte, keine KI-Inferenz, kein autonomer Agent, kein Editor/Compiler/Test-Runner, kein Deployment.
- **Unabhängigkeit:** Kein proprietäres Ökosystem, Produktservice, Cloudkonto, kommerzieller Tarif, fester Git-Host, bestimmter Agent, Secret-Vault oder bestimmter Storage-Provider ist Voraussetzung. Ziel ist frei verwendbare Open-Source-Nutzung; konkrete Lizenz aus Repository zu bestätigen.

## Nutzersicht: Ergebnis je Durchlauf

1. **Reproduzierbarer Auftrag:** Eine eindeutig benannte Handoff-ID verweist auf geprüfte Quellrevisionen, genau eine fachlich zulässige Aufgabe, einen ausgewählten Prompt sowie Modell- und optionales Toolprofil.
2. **Nachvollziehbare Rückgabe:** Importierter Dateistand ist unveränderlich identifizierbar, mit Hash versehen und dem Auftrag/Package/Work-Unit-Scope zugeordnet.
3. **Belegter Prüfstatus:** Struktur/Referenzen/Abhängigkeiten werden deterministisch geprüft; semantische Lücken und nicht ausgeführte Tests bleiben sichtbar. Kein `PASS` durch bloßen Import oder manuelles Abhaken.
4. **Nächster zulässiger Schritt:** Die Anwendung erklärt, welche Arbeit jetzt extern erfolgen darf, was noch fehlt und welcher Korrektur-Handoff notwendig ist.

## Produktprinzipien

- **Manual-first, not manual-only:** Clipboard, ZIP, Datei und manueller Rückimport bilden den vollständigen Standardfluss. Optionaler Adapter darf Komfort hinzufügen, aber keine fachliche Fähigkeit monopolisieren.
- **Model-agnostic canon:** Dokumente sind modellneutral. Ein Agent für Genesis kann verschieden sein vom Agenten für Yin/Yang, Docs, Coding oder Korrektur. Modellspezifische Prompts sind Transportvarianten, nicht andere fachliche Wahrheiten.
- **Platform independent:** Desktop + Web ohne Mobile ist gültig; Ziele dürfen beliebige Teilmengen sein. Zielplattform des Nutzerprojekts != Laufzeitplattform der IFA != Modell-/Agentenumgebung.
- **Least context:** Nur die freigegebenen, für einen Schritt erforderlichen Quellen/Slices exportieren. Nichts stillschweigend weglassen oder hinzufügen.
- **Evidence over appearance:** Grün ist kein Dekorationszustand. `APPROVED`, `PASSED`, `PROJECT_ACCEPTED` verlangen unterschiedliche Belege.
- **Offline by design:** Alle lokalen Prüf-/Handoff-Fähigkeiten sollen ohne Pflichtnetz funktionieren; externe Cloud-Agenten sind außerhalb des Systems.

## Festgelegte Funktionseinheit

Die IFA besteht konzeptionell aus **Projektverwaltung**, **Profil-/Promptverwaltung**, **Handoff-Materialisierung**, **Rückimport und Conformance-Gates**, **Fortschritts- und Revisionskoordination** sowie einer **optionalen externen Tool-Transport-Schnittstelle**. Diese Kategorien sind Verantwortungsdomänen, keine separate Pflichtprozesslandschaft und keine eigenständigen verteilten Microservices.

## Gegenprobe

Kann ein Nutzer ein Projekt vom Genesis-Prompt bis zum extern belegten Package-Abschluss ausschließlich über Copy/ZIP-Dateien durchlaufen? **Muss: ja.** Würde das Abschalten jedes externen Tooladapters einen fachlichen Schritt blockieren? **Darf: nein.** Würde ein KI-/Agentenprozess in der App gestartet? **Darf: nein.** Entsteht beim Wechsel des Modells eine neue Yang-Autorität? **Darf: nein.**
