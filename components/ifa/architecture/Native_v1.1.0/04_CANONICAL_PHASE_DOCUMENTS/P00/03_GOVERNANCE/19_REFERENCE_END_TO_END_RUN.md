---
id: ifa.p00.19_reference_end_to_end_run
title: "P00.19 — Durchgehender Beispiel-Workflow und konkrete erwartete Artefakte"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.19 — Durchgehender Beispiel-Workflow und konkrete erwartete Artefakte

Dieses Beispiel ist bewusst generisch und **keine** Implementierung einer konkreten Software. Es zeigt die korrekte Trennung zwischen App-Ausgabe, externen Agentenergebnissen und prüfbaren Statuswechseln. Namen, IDs und Digests sind lediglich illustrative Werte; ein realer Handoff muss echte verifizierbare Hashes tragen.

## Startkonfiguration

Projekt `Example Notes Utility`; Ziele `desktop` + `web`, `mobile` explizit **nicht** ausgewählt. Genesis-Ansprechpartner `Model-G`; Specification-Agent `Model-S`; Implementation Docs Agent `Model-D`. Codingkandidaten `Model-A` und `Model-B` mit eigenen neutralen Formatprofilen. Die Provider, Modelnamen und Profile sind **frei vom Nutzer konfigurierbar**; keine fest verdrahtete API-Pflicht. Ohne tatsächliche Profilreferenzen wird universelles Markdown ausgegeben und korrekt als Fallback gekennzeichnet.

## Durchlauf

1. **App** erzeugt `handoff-genesis-001` mit Genesis-Startprompt und Projektmetadaten. Der Prompt wird kopiert. **Externer Agent** erstellt Genesis Full/Compact und liefert ZIP. **App** prüft ZIP, legt Source Snapshot `source-001` an. Keine automatischen Module.
2. **App** baut `handoff-seg-001` mit Genesis-Slice und Aufgabe „Project Tree + Block IDs“. **Externer Agent** gibt `segmentation` zurück. **App** prüft Block-IDs und Originalquelle. Fehlt ein kritischer Requirement-Link, steht der Step auf `NEEDS_REVIEW` und kein Modulplan wird freigegeben.
3. **App** baut `handoff-mod-001` aus freigegebener Segmentation. **Externer Agent** definiert `module.notes`, `submodule.notes.create` und `submodule.notes.search` samt Scope/Ownern. **App** übernimmt genehmigten externen Plan und erstellt zwei *technische Handoffcontainer* mit passenden Kontext-Slices. Die Anzahl wird nicht eigenmächtig erfunden.
4. **App** erstellt Spezifikations-Handoff `handoff-spec-001` mit voll zugänglichen Templates. **Externer Agent** schreibt Yin/English Yang. **App** prüft Gate A. Erst `SPEC_APPROVED` mit validierten Paarlinks und Sourceabdeckung erlaubt nächsten Schritt.
5. **App** baut `handoff-docs-001` aus genehmigtem Package Plan und aktuellen Yin/Yang-Dateien. **Externer Agent** erzeugt eine Transportdatei mit drei logischen Abschnitten `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md`. **App** extrahiert die drei Blöcke verlustfrei, validiert Pflichtabschnitte, IDs, Sources, Work Units, Test- und Completion-Coverage. Nach Review `DOCS_APPROVED`.
6. **App** bereitet zwei Promptvarianten für zwei mögliche Coding-Modelle vor. Beide verweisen auf **denselben** dreiteiligen kanonischen Dokumentensatz und dieselben Yin/Yang-Hashes. Ein Handoff-Index erklärt, welcher Agent welche Promptdatei öffnen soll. Wählt der Nutzer später einen dritten Provider, wird nur ein zusätzlicher Prompt gerendert.
7. **App** erstellt für Unit `wu-notes-create` den konkreten Code-Handoff. **Externer Agent** implementiert und liefert ZIP mit Diff, geänderten Bytes und Testreport. **App** prüft Gate C: falscher Contract/fehlender Testnachweis führt zu gezieltem `REPAIR_PROMPT`; der Agent repariert und gibt erneut zurück. Niemals führt die App selbst `npm test`, Compiler oder Shell-Skripte aus.
8. **App** markiert die Unit erst nach den nötigen belegten Prüfungen als accepted. Nach allen Units kann Package `pkg-notes-core` angenommen werden. Ein Projekt kann trotzdem offen bleiben, bis eine externe Integration-/Releaseprüfung nachgewiesen ist.

## Drei konkrete Rückgabeformen, gleicher Prüfvertrag

**A: ZIP-Datei** mit `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md`: drei Dateien an einen Handoff gebunden. **B: einzelnes Markdown-Bundle** mit `## FILE: AGENTS.md`, `## FILE: CONTEXT.md`, `## FILE: ACCEPTANCE.md`: sicher in drei logische Inhalte zerlegbar. **C: drei Copy-/Paste-Blöcke**: über explizit angegebene Output-ID zugewiesen; App darf nicht allein aus Dateierweiterung erraten, ob sie vollständig sind.

## Fehlertabelle

| Zurückgegebene Situation | Erwarteter nächster Schritt |
|---|---|
| fehlende dritte Datei | Gate B: FAILED, Repair-Handoff für genau fehlenden Teil |
| Yang nicht gegen neueste Genesis geprüft | Gate A: STALE/REVIEW, neuer Source-Snapshot nötig |
| Modellprofil geändert, aber Source identisch | Promptvarianten aktualisieren, fachlicher Vertrag bleibt gültig |
| geänderte Package-Ownership | Scope-Change geht zum externen Specification-/Planning-Agenten und menschlicher Freigabe |
| CLI-/OS-Handoff nicht verfügbar | auf Copy/ZIP wechseln ohne Request-/Hashverlust |
| 20 von 21 Fragmentrückgaben vorhanden | Batch PARTIAL, keine Komplettmeldung |
| generisches Test-„Passed“ nur als Text | `UNVERIFIED_ASSERTION`, keine Runtime-Freigabe |
| Code passt zu Yang, Yang verletzt Genesis | Gate A blockiert, auch wenn Gate C statisch grün ist |

## Was die Anwendung bei korrekter Ausführung niemals vortäuscht

- Sie „hat“ keinen KI-Agenten ausgeführt, wenn der Nutzer nur eine ZIP exportiert hat.
- Sie hat keinen Build/Testlauf durchgeführt, wenn nur eine externe Testdatei importiert wurde.
- Sie hat keine fachlich neue Genesis/Spec/Work Unit erzeugt, wenn sie nur ein Format/Paket gerendert hat.
- Sie macht aus einem externen Tool automatisch keine Framework-Pflichtkomponente.
