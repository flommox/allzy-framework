---
id: ifa.p01.08
document_type: product_architecture
phase: P01
status: P01_DOCUMENTED_ARCHITECTURE
version: 1.0.0
p00_baseline_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
source_authority: P00_ARCHITECTURE_BASELINE_FROZEN
language: de
---

# P01.08 — Minimal- und Vollworkflow inklusive Repeat/Repair

## Workflow-Wahrheit

**Minimal** bedeutet wenige Nutzerinteraktionen, **nicht** das Entfernen obligatorischer Prüf- oder Methodikgates. **Vollworkflow** bedeutet mehrere Module, Packages, Modelle, Fragmente und teilweise parallele externe Arbeit, nicht eine neue in-App-Agentenruntime. Beide nutzen dieselben P00-Invarianten.

## WF-MIN — einziges kleines Tool, rein manuell

**Voraussetzung:** eine gültige Framework-Vorlage und ein vom Nutzer gewählter Modellprofilname. Keine Cloud-/Providerkeys, kein installiertes Dritttool, kein Codeeditor in IFA erforderlich.

1. `Create project`: Projektname + Zielplattform(en); Defaults gelten, solange nicht überschrieben. Nur explizit eingegebene Plattformen werden in Prompt aufgenommen.
2. `Genesis handoff`: IFA bindet Promptprofil/Template-Hash und Exportabsicht; Nutzer kopiert Text zu externer KI.
3. `Genesis return`: Nutzer lädt Dateien/ZIP hoch; IFA verifiziert Integrität und zeigt Scope/Quelle; fehlende Angaben landen in Review statt stiller Ergänzung.
4. `Segmentation handoff`: IFA gibt externe Arbeitsanweisung mit geprüfter Genesis aus; Nutzer importiert Blockliste.
5. `Modularization handoff`: IFA gibt Blockliste + Scopeauftrag aus; Nutzer importiert Modulplan und bestätigt Ownership/Abhängigkeiten.
6. `Specification`: Yin/Yang werden extern erzeugt und zurückgegeben; Gate A validiert Links/Paare/Templates/Quellen und fordert semantischen Review.
7. `Package docs`: IFA packt genehmigte Spec-Slices mit Drei-Dateien-Erstellungsauftrag; externer Agent liefert `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md`; Gate B.
8. `Work unit execution`: IFA exportiert einen Prompt mit genau einer Work Unit; Code-/Testarbeit extern; Rückgabe importieren, Gate C.
9. `Close`: Nach belegten Units/Handoffs/Prereqs folgt Package-Acceptance; Projektfreigabe bleibt von Integration und Runtime-Evidence abhängig.

**Fehlende externe semantische Evidenz:** Workflow hält bei `NEEDS_REVIEW`, nie automatische Abnahme. Die IFA organisiert diese Reviewentscheidung, schreibt aber keine Fachlösung.

## WF-FULL — große verteilte Dokumentation mit vielen Agenten

1. Ein Genesis-Projekt wird in stabilen Source-Snapshots geführt. Import-Manifest enthält echte Dateien und sha256-Verknüpfungen.
2. Segmentation bildet extern dokumentierte Blocks, Modularization definiert extern Ownership-/Dependency-Graph, danach genehmigter Package-/Work-Unit-Plan. Nur daraus kann IFA Handovers materialisieren.
3. Für ausgewählte Yin/Yang-Scopes erzeugt IFA `N` Handoffs entsprechend genehmigter Work-Boundaries. Abhängige Aufgaben starten erst nach ihren dokumentierten Prereqs.
4. Nach Gate A werden Docs-Handoffs pro Package mit genehmigten Yin/Yang-Slices vorbereitet. Externer Docs-Agent liefert genau drei fachlich modellneutrale Dateien. Gate B protokolliert Cross-Doc-Coverage.
5. Ein Package besitzt mehrere Work Units. Nutzer kann verschiedene Agentenmodelle pro Work Unit wählen. IFA erzeugt nur passende Prompt-Darstellungen, nicht pro Modell neue Contracts.
6. Parallel bearbeiten darf der Nutzer nur unabhängig geplante Units/Packages. IFA prüft bei Rückimport Revision, Parent-/Unit-ID, erwartete Dateien und Double-Submission-Konflikte.
7. Batch-Fragmenttransport kann in Gruppen mit Partial-Returns erfolgen. Einzelne Ergebnisse sind zugeordnet, ohne benachbarte Unvollständigkeit zu kaschieren.
8. Stale-Sourcen invalidieren nur durch Graph nachweislich betroffene Downstream-Freigaben; bei nicht bestimmbarer Reichweite Reviewpflicht. Unberührte Sources bleiben byteidentisch.
9. Package- und Projektabschluss prüfen vollständige Handoff-/Unit-/Cross-Package-Evidenz, externe Integrations-/Runtime-Tests separat.

## WF-REPAIR — unabhängige Korrekturrunden

- Input: P00-Gate-Bericht mit Rule-ID, Quelle, betroffener Revision, Evidenzklassifikation und erwarteter Reparatur-Outputliste.
- App: erzeugt `repair_handoff_id`, listet fehlende/falsche Eigenschaften, schließt unveränderte Contract-Slices ein, kennzeichnet `must_not_change`.
- Externer Agent: bearbeitet nur beanstandete Inhalte, wahrt Version-/Owner-Vertrag, liefert revidierte Datei(en).
- App: neue Candidate-Revision, sichere Check-Wiederholung, Diff/Abdeckung. Keine automatische Überschreibung des zuvor genehmigten Standes.
- Review: Bei Revisionswechsel Scope-Impact. Reparatur steht nie selbst für ein neues fachliches Human Intent.

## WF-MULTI-MODEL — verschiedene Hersteller pro Stage

`Genesis: M1` → `Segmentation: M2` → `Modularization: M2` → `Yin: M3` → `Yang: M1` → `Docs: M2` → `Code Unit A: M3` → `Code Unit B: M4`. Diese Auswahl ändert **keine einzige** kanonische Requirement-ID. Pro Handoff wird das tatsächlich ausgewählte Profil und die erzeugte Promptrevision festgehalten. Providerwechsel ist möglich; fehlende Prompts/Größenbudgets führen zu explizitem Fallback oder Blocker.

## WF-FAILURE-MATRIX

| Fehler | Korrekte Reaktion | Explizit verboten |
|---|---|---|
| Genesis-Return fehlt | `AWAITING_RESULT`, erneute manuelle Übergabe möglich | Genesis durch IFA generieren |
| Source unvollständig | `BLOCKED_SOURCE_INCOMPLETE`, genaue Dateiliste | fehlende Kapitel erfinden |
| Modell-/Formatprofil fehlt | klarer Profil-Blocker, ggf. benannter universeller Fallback | still anderes Modell wählen |
| ZIP weist Sicherheitsverstoß auf | Quarantäne/Reject, keine aktive Auswertung | Dateien bedenkenlos entpacken |
| Gate A fachlich unsicher | `NEEDS_REVIEW`, externer Review-Handoff | semantischen PASS behaupten |
| Work Unit Return ohne Tests | Evidence `NOT_RUN` oder `UNVERIFIED` | technische Package-Abnahme |
| Stale Parent Package | importierte Revision nur als Candidate/Review | alte Prüfung als current ausgeben |
| Adapter offline | Copy/Datei/ZIP ohne Scopeänderung | Gate-Verhalten an Adapter koppeln |

## Nachweis des Vollworkflow-Vertrags

Jeder festgelegte Pfad wird in `P01_ACCEPTANCE_SCENARIOS.json` als reproduzierbarer Mock- oder Review-Fall abgebildet. P02 baut daraus die UI Journeys; P03 die State Transitions; P04–P09 die fachlich konkreten Input/Output Contracts.
