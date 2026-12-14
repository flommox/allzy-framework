---
id: ifa.p01.07
document_type: product_architecture
phase: P01
status: P01_DOCUMENTED_ARCHITECTURE
version: 1.0.0
p00_baseline_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
source_authority: P00_ARCHITECTURE_BASELINE_FROZEN
language: de
---

# P01.07 — Feature-to-Owner und Verantwortung ohne Fremdsysteme

## Verantwortungsmodell

P01 legt **fachliche Produktowner** fest; P02–P10 liefern die konkreten Schemas, Screens, Prüfverfahren und Integrationsverträge. `Responsible` bedeutet Spezifikation/Arbeit innerhalb der Application, **nicht** dass die Application die externe fachliche Aufgabe ausführen dürfte. Externe Autoren sind ausdrücklich außerhalb des Produkts. `Approved` ist kein automatischer Nebeneffekt eines ausgeführten Tasks.

| Fähigkeit / Quelle | Fachliche Autorenschaft | App-Verantwortung | Technischer Detailowner | Finale Entscheidung |
|---|---|---|---|---|
| Projektname/Zielplattformen | Nutzer | Konfiguration, lokale Persistenz, Vorschau | P02/P03 | Nutzer |
| Provider-/Modellprofile | Nutzer | Eingabe, Registry, Default-Auflösung, Exporthülle | P04/P03 | Nutzer |
| Prompt-Vorlagen | Framework-Norm oder vom Nutzer importierte Templatequelle | Validierung, unveränderte Quelldaten, Rendering | P04 | Templateauthority/Nutzer |
| Genesis | externer Agent aus Nutzerauftrag | Startprompt, Return-Import, Quellen-/Strukturcheck | P05 | Nutzer/Reviewer |
| Topic-/Blocksegmentation | externer Agent | Handoff, Return, Referenz-/Coveragecheck | P05 | Nutzer/Reviewer |
| Module/Submodule/Work-Unit-Plan | externer Agent | Handoff, Graph-/Owner-Checks, Freeze-Tracking | P05/P03 | Nutzer/Reviewer |
| Yin/Yang | externer Specification-Agent | Template- und Source-Handoff, Gate A, Repair | P06 | Nutzer/Reviewer |
| AGENTS/CONTEXT/ACCEPTANCE | externer Docs-Agent | drei-Dateien-Handoff und Gate B | P07 | Nutzer/Reviewer |
| Code, Builds, Tests | externer Coding-/Test-Agent oder Mensch | Work-Unit-Handoff, Return und Evidenzprüfung | P09 | Nutzer/Reviewer |
| Copy-/ZIP-/File-Transport | App | lokale deterministische Materialisierung | P08 | Nutzer bestätigt Export |
| Direktadapter-Transport | externe Toolintegration | Consent, Capability-Prüfung, erlaubter Transport | P08/P10 | Nutzer bestätigt Versand |
| Stale/Audit/Approval | App-Verantwortung, Approval durch Mensch | Zustands-/Hash-/Auditregeln | P03/P09 | Nutzer/Policy nach Norm |
| Security und QA | App/extern getrennt | Importgrenzen, sicherer Report, keine Ausführung | P10 | Evidenzbasierter Gate-Owner |

## RACI auf Produktebene (Rollencodes)

Legende: `P` = Projekt-Nutzer/Human Product Owner, `X` = Externer KI-Autor, `V` = Reviewer, `A` = IFA-Daten-/Gatesteuerung, `T` = optionaler Tooladapter. `R` responsible, `A` accountable, `C` consulted, `I` informed. Die Tabelle ist **Prozess-RACI**, keine implementierte Rollen-/ACL-Matrix.

| Vorgang | P | X | V | A | T |
|---|---|---|---|---|---|
| Projekt konfigurieren | R/A | — | — | C | — |
| Genesis fachlich verfassen | A | R | C | I | — |
| Fachlichen Modulplan definieren | A | R | C | I | — |
| Yin/Yang verfassen | A | R | C | I | — |
| Drei Execution-Docs verfassen | A | R | C | I | — |
| Quellintegrität, ZIP/ID-Checks | A | — | I | R | — |
| Semantische Ausnahmen reviewen | A | C | R | I | — |
| Handoff absichtlich extern übergeben | R/A | I | — | C | R (optional) |
| Coding/Build/Test durchführen | A | R | C | I | — |
| Package genehmigen | R/A | — | C | C | — |

Für Teamumgebungen können mehrere reale Nutzer die Funktionen ausführen. Eine verpflichtende zentrale Identity-/Permission-Schicht entsteht daraus nicht. P03/P10 regeln revisionssichere Actor-Erfassung; P01 beansprucht keine Multiuser-Synchronisierung.

## Keine doppelten fachlichen Owner

- Ein Requirement hat eine normative P00-Owner-Phase, eine Projekt-Source und genau die genehmigte Modul-/Work-Unit-Owner-Verknüpfung.
- Supporting/Context-Slices dürfen konsumiert, aber nicht als neue Primary Ownership beansprucht werden.
- Die drei Implementation-Dokumente sind abgeleitete Ausführungsbeschreibung, **kein neuer Human-Intent-Owner**.
- Verschiedene Modelprofile ändern nur Handoff-Gestaltung; kein zweites kanonisches Yang je Modell.
- Die Application besitzt allein Handoff-/Audit-/Validierungsmetadaten und strukturelle Statuslogik.

## Konfliktpfad bei Ownership-Kollision

Zwei externe Packages beanspruchen denselben Primary Scope: IFA weist Kollision mit IDs, Source-Snapshots und kontrahierten Besitzerrollen aus. Weder „neueste Datei gewinnt“ noch automatische Umverteilung. Der zuständige externe Autor/Mensch muss einen revidierten Plan liefern; danach müssen alle abhängigen Nachweise stale werden. Nur der genehmigte neue Plan ist für die nächste Materialisierung autoritativ.

## Feature-to-Owner-Abnahme

Alle 12 Produktdomänen besitzen Owner und Gate-Verbindung in `P01_FEATURE_MATRIX.json`. Für die 132 normativen Anforderungen existiert ein maschinenlesbares Mapping auf P01-Produktdomänen **ohne** Überschreiben der P00-Ownerphase. Mehrfachbetroffenheit ist als `product_capabilities`-Liste erlaubt; ein Requirement bleibt aber nur einem normativen Primary Owner zugewiesen.
