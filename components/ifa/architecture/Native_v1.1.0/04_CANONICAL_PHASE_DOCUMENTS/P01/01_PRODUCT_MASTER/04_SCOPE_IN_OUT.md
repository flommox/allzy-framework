---
id: ifa.p01.04
document_type: product_architecture
phase: P01
status: P01_DOCUMENTED_ARCHITECTURE
version: 1.0.0
p00_baseline_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
source_authority: P00_ARCHITECTURE_BASELINE_FROZEN
language: de
---

# P01.04 — Positivscope, Negativscope und harte Nicht-Funktionen

## Positivscope: verbindlich

- **Projekt:** Anlegen, benennen, lokal verwalten, exportieren/wiederherstellen, Plattform-Mehrfachziele, konfigurierbare Workflow-Standards.
- **Konfiguration:** beliebig viele benutzerdefinierte Provider, Modellprofile, lokale/self-hosted Profile, Prompt-Library-Templates, globale/projekt-/phasen-/handoffbezogene Overrides. Keine zwingende KI-Anmeldung.
- **Manuelle Handoff-Ausgabe:** kopierbare Textblöcke, einzelne Dateien, ZIPs; für mehrere Profile nur Promptvarianten/Index; Eingabequellen, Versionsbezüge, erwartete Outputs, Constraints, Missing-Source-Regeln und Kontextbudgets.
- **Framework-Workflow:** Genesis-Startprompt; externer Genesis-Rückimport; externe Segmentation/Modularization/Packageplanung; externe Yin/Yang-Erstellung; extern erstellte `AGENTS.md`/`CONTEXT.md`/`ACCEPTANCE.md`; externe Work-Unit-Implementierung; wiederholbare Reparatur- und Review-Schleifen.
- **Statische Prüfung:** sichere Dateiintegrität, Schema/Manifest, eindeutige Identitäten, Quellenbezüge, Coverage, Konsistenz, Versions-/Stale-Gates, bereits vorhandene Testevidenz und explizite Human-/External-Review-Evidenz.
- **Revisionsverwaltung:** unveränderte Originale, abgeleitete Work Packages, Audit Log, beteiligte Profile/Promptrevision, statusgetrennte UI, Target-/Batch-IDs, konfligierende Rückgaben.
- **Optionale externe Handoff-Fähigkeit:** generische, deklarative Capability-Profile für den ausdrücklich autorisierten Transport an eine externe App. Deren interne Mechanik bleibt deren Verantwortung.

## Negativscope: ausdrücklich ausgeschlossen

1. Genesis-Editor mit KI-Ausarbeitung/Interviews oder in-App-Fachautorenschaft.
2. Eigene Modellinferenz, Agenten-Ausführung, Workflow-Autopilot, Tool-/Task-Agent-Scheduler und automatische Codekorrektur.
3. Projektcode ausführen, Buildjobs oder Testkommandos starten, Installer laufen lassen oder Deployments auslösen.
4. Eine zweite IDE, ein umfassender Quellcodeeditor, umfassende Memory-/Graph-/Search-Server oder ein fremdes CMS nachbauen.
5. Ein verpflichtender Benutzeraccount, Cloud-Service, SaaS-Backend, kommerzielle Freischaltung, Marken-/Unternehmensreferenz, gebundener Agent oder Provider.
6. Kanonische Yin/Yang- oder Docs-Varianten **pro Modell**: Modellunterschiede gehören in Presentation/Prompt/Transport.
7. Eine angebliche semantische Vollprüfung allein durch Parserheuristik. Ungeprüfte fachliche Korrektheit bleibt offen.
8. Eigenmächtige Reparatur/Harmonisierung der ursprünglich importierten Human- oder Framework-Authority.
9. Absichtliches Verschieben von Requirements zwischen Modulen/Packages oder autonome inhaltliche Fragmentierung.
10. Automatisches Hochladen sämtlicher lokalen Projektdateien, Geheimnisse oder persönlicher Dokumente ohne Scope und Zustimmung.

## Grauzonen: was erlaubt ist, ohne zum Agenten zu werden

| Handlung | Erlaubt? | Begründung / Grenze |
|---|---|---|
| ZIP aus zulässigen Dateien erzeugen; Hashes/IDs ergänzen | Ja | Reproduzierbare mechanische Verpackung |
| Ein XML-/Markdown-Prompt aus überprüfter Vorlage rendern | Ja | Deterministische Formatierung, keine neue fachliche Entscheidung |
| Content-Budget berechnen und vorhandene Fragmente nach genehmigten Grenzen gruppieren | Ja | Keine neue fachliche Segmentierung; Grenzfall ohne sichere Splitkante: `BLOCKED` |
| Vorschaudiff zwischen zwei Textständen zeigen | Ja | Ansicht, kein automatisches Rewrite der Quelle |
| Agentenvorschlag zur Modulplanung als Quellkandidat anzeigen | Ja | Nur extern generiert; Review und Approval nötig |
| Modulliste aus Genesis per in-App-LLM selbst ausdenken | Nein | Fachautorenschaft und KI-Ausführung |
| Bei externer Modellwahl Agentenjobs selbst starten | Nein | Explizit außerhalb des Scopes; Adapter darf nur nach Nutzeraktion Daten übergeben |
| Lokale Syntax-/Schema-/Hashchecks | Ja | Keine behauptete End-to-End-Laufzeitprüfung |
| Fremdes Repository klonen, Builds ausführen, Tests ausführen | Nicht als Standard-App-Aufgabe | Externen Tools/Agenten vorbehalten, keine eigene Projektcode-Ausführung |
| Human Approval dokumentieren | Ja | Erfordert Authorship/Evidenz, nicht nur Checkbox |
| Fremdprodukt-Template als zwingenden Kernstandard codieren | Nein | Verletzung des unabhängigen Open-Source-Vertrags |

## Konformitätsregeln zum Schutz des Negativscopes

Jede Folgephase muss im eigenen Scope-/Architecture-Audit ausweisen, wo der Nutzer externe Arbeit anstößt. Ein neuer „Run AI“, „Generate from idea“, „Fix Code“, „Test now“ oder „Deploy“ UI-Button wäre eine **Scope-Erweiterung**, die P00 widerspricht. Änderungen bedürfen eines expliziten Nutzerauftrags und einer revidierten P00, nicht eines stillen UX-Entwurfs.

## Nicht zu verwechseln

**Zielplattformen eines Nutzerprojekts** können Windows/macOS/Linux/Web/Mobile umfassen; das bedeutet **nicht**, dass die IFA zwingend auf allen diesen Plattformen laufen muss. Die App-Laufzeitplattform bleibt unter O-01 für spätere Spezifikation. Open Source ist bindend; spezifische Lizenz ist aus vorhandener Repository-Lizenz zu verifizieren und darf nicht spontan gewählt werden.
