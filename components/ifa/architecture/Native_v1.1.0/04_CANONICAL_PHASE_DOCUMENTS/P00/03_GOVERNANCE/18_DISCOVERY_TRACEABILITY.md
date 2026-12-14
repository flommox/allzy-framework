---
id: ifa.p00.18_discovery_traceability
title: "P00.18 — Discovery-Trace: komplette aktuelle Gesprächsentscheidungskette"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.18 — Discovery-Trace: komplette aktuelle Gesprächsentscheidungskette

## Dokumentierter Ablauf und Autoritätswirkung

Dieses Register bildet die sachlichen Aussagen aus der vorliegenden Discovery-Konversation in chronologischer Reihenfolge ab. Frühere Assistentenantworten sind nur dann Entscheidungen, wenn sie durch die ausdrücklichen Nutzerreaktionen bestätigt oder korrigiert wurden. Wo die Ansichten während des Gesprächs revidiert wurden, gilt die **zuletzt explizit bestätigte Nutzerposition**. Der vorliegende Text ist keine Rohchatkopie; er ist die belastbare, abgeschlossene normative Extraktion der für dieses Produkt relevanten Aussagen.

| Gesprächsschritt | Ausgangsfrage / Korrektur | Autoritative Konsequenz | Umgesetzt in P00 |
|---|---|---|---|
| C01 | Kleines Handoff und älteres umfassendes Archiv: was muss gemacht werden? | Source Authority, ältere Handoff-Annahmen nur Kontext | 01, 02, Source Register |
| C02 | Framework muss unabhängig von eigenen Tools und Commercial sein | Neutrales Open Source, keine Rückabhängigkeit | 01, 02, 12 |
| C03 | „Was wird die Application?“ | Kein spekulativer Desktop-IDE-Bau, zunächst Nutzen festlegen | 02, 13 |
| C04 | Framework ist Methodik; Utility führt aus | Applikation nicht selbst als Engine/Agent verstehen | 01, 02 |
| C05 | Eine Oberfläche könnte Frameworkteile zusammenführen | Kein automatischer Zwang zu In-App-Ausführung | 02, 12 |
| C06 | Extern Genesis erzeugen, Packages herstellen, Ergebnisse prüfen | Zentraler Handoff-/Import-/Prüffluss | 03, 05, 06, 07–09 |
| C07 | Zeitaufwand kritisch, keine reine visuelle Hilfe | Kernnutzen: reproduzierbares Packaging und Conformance | 02, 14 |
| C08 | Genauer Zwischenweg Yin/Yang? | Genesis → Segmentation → Modularization → externe Yin/Yang → Gate A | 03, 06, 07 |
| C09 | Dreierstruktur aus früherem Implementation-Workflow | AGENTS, CONTEXT, ACCEPTANCE jeweils logisch getrennt | 08 |
| C10 | App soll diese drei Docs NICHT selbst schreiben | Docs-Handoff an KI-Agenten, Rückimport, Gate B | 01, 08 |
| C11 | Handoff-Prompt und Zielmodell gehören dazu | Prompt-/Modellprofilwahl pro Handoff, Prompt Library | 04, 05 |
| C12 | Onboarding-Projektname, Genesis-Modell, XML-Beispiel | Startprompt konfigurierbar, Modellprofil/Formatvorlage frei | 04, 13 |
| C13 | Für Implementation mehrere Zielmodelle, gemeinsamer Kontext | mehrere Promptvarianten, ein kanonischer Satz drei Docs | 04, 05, 08 |
| C14 | Nutzer kann eigene KIs und Standardmodelle hinzufügen | freie Provider/local/selfhosted/Overrides | 04, 13 |
| C15 | Zielplattformen beliebig kombinieren, z. B. Desktop+Web ohne Mobile | echter Multi-Select, getrennt von KI-/Agentenplattform | 04, 13 |
| C16 | Tool konfiguriert/verpackt, aber arbeitet selbst nichts | kein eigener Agent, Codegenerator, Docs-Autor oder autonomer Runner | 01, 05, 09 |
| C17 | Viele Fragmente optional an externe Tools/Agents weitergeben | Batch, neutrale Capability-Adapter, Rückimport | 12 |
| C18 | Phasen zuerst festlegen | P00–P10 Phasenkontrakte | 14 |
| C19 | P00 wichtigstes Dokument, vollständig und cross-auditiert | mehrere normative Dateien, Register, Nachweis, geprüfte ZIP | 00, 15, 17, Register |

## Abweichungen in den Assistenten-Zwischenentwürfen, die NICHT übernommen werden

- Integrierter Genesis-Editor und direktes Projekt-Coding in der Anwendung: später vom Nutzer ausgeschlossen.
- Selbständige Erzeugung von AGENTS/CONTEXT/ACCEPTANCE: explizit korrigiert zugunsten externer KI.
- Implizites eigenständiges Erfinden von Packages nach Genesis: methodische Trennung in externe Segmentation/Modularization und genehmigte Planungsrückgabe.
- Proprietäre Toolnamensliste als Framework-Abhängigkeit: ausdrücklich ausgeschlossen.
- Formalprüfung gleich Releasefreigabe: von Gate-A/B/C- und Evidenzmodell abgelöst.
- Nur ein Modell/eine Zielplattform: mehrfach korrigiert zugunsten freier Profile und Multi-Select.

## Kontraktprüfung des Discovery-Trace

Jeder der 19 Sachschritte besitzt eine konkrete Implementierungsstelle in dieser P00. Die hier angeführten nummerierten Dokumente sind der normative Rückverweis. Das Register ist nicht als Chronik sämtlicher wortwörtlicher Assistentenantworten zu lesen; irrelevante Wiederholungen und Zwischenvorschläge erzeugen keine separaten Funktionen.
