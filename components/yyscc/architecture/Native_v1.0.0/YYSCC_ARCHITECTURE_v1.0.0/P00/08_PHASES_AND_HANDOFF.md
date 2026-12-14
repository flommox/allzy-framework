---
id: yy.scc.p00.phase-handoff
kind: phase-plan
status: P00_BASELINE_FROZEN
version: 1.0.0
---

# P00 – Ausarbeitungsphasen, Abhängigkeiten, Owner, Artefaktübergaben

## 1. Phasenmodell
Es existieren **13 Architektur-/Dokumentationsphasen P00–P12**. Die hier erstellte P00 ist die Baseline. P01–P11 erarbeiten jeweils vollständige ownergebundene Modularchitektur, P12 konsolidiert und auditiert. Das ist **nicht** die fünfphasige Yin/Yang-Prozesskette und nicht die tatsächliche Prüfengine-Pipeline. Die spätere Codeimplementierung ist eigenständig, nicht Bestandteil dieser Phasen.

Jede spätere Phase erzeugt einen normativen, in sich lesbaren Architekturstand mit eigener Scope-Matrix, Anforderungszuordnung, realen Schemas/Algorithmen, Negativszenarien, Schnittstellen zum P00-Core, Cross-Owner-Annäherung, Validator-Ergebnissen und offenen nachweisbaren Abhängigkeiten. Jeder Output nennt `P00`-Version, alle konsumierten FINAL-Artefakte und ihre Hashes. „Ausschließlich dieser Chat kennt die Regeln“ ist als Dokumentationsarchitektur unzulässig.

## 2. 12 definierte Ausarbeitungsphasen
| Phase | Thema | Ergebnis | HARD-Voraussetzung |
|---|---|---|---|
| P01 | Product Master & Framework Boundaries | Vollständige Produktdefinition, Scope-/Owner-Grenzen, Bedienpfade, Terminologie | P00 |
| P02 | Specification & Contract Model | Eingabe-/Spec-/Vertrags-/Schema-/Versionierungsnormen | P01 |
| P03 | Traceability & Coverage Engine | Graph, Denominator, Applicability, Closed-World und Delta-Coverage | P02 |
| P04 | Conformance Engine & Decision Policies | Prüfdurchlauf, State Machine, Gate Algebra und Policy/Trust | P02, P03 |
| P05 | Static Analysis & Contract Verification | AST-/Schema-/API-/Error-/Pattern-/Boundary-Adapter | P02, P03, P04 |
| P06 | Runtime Verification & Isolated Testing | Testvertrag, Runners, Sandbox- und Evidence-Erzeugung | P02, P03, P04 |
| P07 | Semantic & Cross-Contract Consistency | Spec-Konflikte, generische Semantikadapter, Intermodul-Verträge | P02, P03, P04 |
| P08 | Evidence Integrity & Reproducibility | Provenienz, Hashbindung, Attestation, Replay, Trust | P03, P04, P05, P06, P07 |
| P09 | Agent Feedback & Repair Loop | Findings, Handoffs, Korrekturschleifen, Regression, Recheck | P04–P08 |
| P10 | Exports, CLI, CI/CD & Extension Interfaces | Öffentliche Schnittstellen und Ausgabeformate | P04, P08, P09 |
| P11 | Security, Reliability & Operational Behavior | Threat Model, Isolation, Fehler/Recovery, Privacy, Accessibility | P05, P06, P08, P09, P10 |
| P12 | Final Cross-Audit & Architecture Freeze | Konsolidierte Gesamtarchitektur und unabhängiger Cross-Audit | P01–P11 vollständig |

**P00 bleibt HARD-Voraussetzung sämtlicher Phasen**, selbst wenn in der Tabelle für Übersichtlichkeit nur direkte Vorgänger genannt sind. Transitive Abhängigkeiten gelten ebenfalls. Eine bloß vorhandene Dateibezeichnung ersetzt kein tatsächlich validiertes FINAL-Paket.

## 3. Vorgesehene fixe Artefaktnamen
Die maschinenlesbaren Namen stehen vollständig in `registries/phases.json`; sie dürfen ohne kontrollierte P00-Revision nicht umbenannt werden. Für jeden Phasenabschluss lautet das Muster:
```
YYSCC_P01_PRODUCT_MASTER_ARCHITECTURE_FINAL_v1.0.0.zip
YYSCC_P02_CONTRACT_MODEL_ARCHITECTURE_FINAL_v1.0.0.zip
...
YYSCC_P12_FINAL_AUDIT_ARCHITECTURE_FINAL_v1.0.0.zip
```
Die Präfixe und Namen sind für einen **generischen Dateispeicher** gedacht. ChatGPT Library, Git, lokaler Dateispeicher oder ein Adapter können eine solche Datei bereitstellen; keine dieser Plattformen wird im Framework-Core vorgeschrieben.

## 4. Strenger Start-/Handoff-Vertrag
Nach Start eines späteren Phase-Jobs:
1. P00 Paket physisch vorhanden und Integrität geprüft (`SHA-256` / Manifest).
2. `phase_id` wird aus Metadaten validiert, `hard_dependencies` aus dem Register ausgelesen.
3. Bei jeder echten HARD-Abhängigkeit: FINAL-Datei suchen/prüfen, darin die erwartete Phase, P00-Revision, Norm-Register, Auditstatus, Hash und vollständige Dateien feststellen.
4. Fehlt eine Abhängigkeit oder liegt nur ein Kandidat, unvollständiges Dokument, Dateiname ohne Bytes oder ein Check ohne Evidence vor: `BLOCKED_DEPENDENCY` mit Namen und erwarteter Revision, **nicht** beginnen.
5. Quellkonflikt/Version Drift → `BLOCKED_CONFLICT`, normative Entscheidung abwarten.
6. Ausschließlich eigene Phase ausarbeiten; andere Komponenten dürfen fachlich zitiert und als externe Verträge konsumiert, nicht heimlich neu spezifiziert werden.
7. Eigene Normen mit eindeutigen IDs, Schema/Tests/Negativfällen schreiben, P00-Requisiten prüfen, Cross-Audit durchführen; bei offenen P0/P1-Konflikten kein FINAL.
8. Erzeugtes FINAL-Paket versionieren und im Handoff mit SHA-256, Testabdeckung, bewusst ausstehenden Runtime-Nachweisen und nächste zulässige Phasen nennen.

## 5. Parallelität – sicher und begrenzt
- P05/P06/P07 dürfen **nach P04** parallel entstehen, sofern sie normativ nur auf bereits abgeschlossene P02–P04-Verträge zugreifen und ihre eigenen Owner-Grenzen nicht überschreiten.
- P08 benötigt P05/P06/P07, da Evidence-Modelle auf den konkreten Prüfresultaten aufbauen.
- P09 benötigt abgeschlossene P08-Evidenzmodelle; P10 den Repair-/Report-Vertrag; P11 validiert ihre kombinierten Sicherheits-/Betriebswirkungen.
- P12 startet erst nach allen P01–P11 FINALs; keine „Cross-Audit ohne Tatsachenbasis“.
- Unabhängige Auditoren dürfen logische Reviews früher durchführen, ersetzen aber kein finales P12.

## 6. Verbindlicher Aufbau jedes späteren FINAL-Phasenarchivs
Mindestens:
```
START_HIER.md
PHASE_MASTER.md
PHASE_CONTRACTS.md
PHASE_DATA_SCHEMAS/
PHASE_TRACEABILITY.json
PHASE_ACCEPTANCE_TESTS.md
PHASE_CROSS_AUDIT.md
PHASE_DEPENDENCIES.json
PACKAGE_MANIFEST.json
```
`PHASE_MASTER` hat vollständige technische Details, nicht lediglich Stichworte; `PHASE_TRACEABILITY` verknüpft jede P00 Requirement-ID mit normativem Abschnitt, Tests und Abgrenzung; `PACKAGE_MANIFEST` nennt alle Hashes. Weitere Dateien sind bei Bedarf erlaubt. Fehlende Artefakte sind vor FINAL zu korrigieren.

## 7. Phasen-DoD und Eskalation
- Alle zugewiesenen Requirement-IDs sind abgedeckt und haben normative Fundstellen.
- Schemafelder, Typen, Nullbarkeit, Enumwerte, Constraints, State-Transitions, Fehlercodes, APIs/CLI, Trust-/Security-Failurefälle und Tests sind dort, wo Teil des Owner-Scopes, explizit ausgearbeitet.
- Kein `TODO`, kein verstecktes „future phase“ für den bestätigten Zielumfang 1.0.0.
- Alle konsumierten Abhängigkeiten sind materialisiert und validiert; keine erfundenen FINAL-Pakete.
- Cross-Audit besteht ohne P0/P1-Konflikte; P2-Beobachtungen nur wenn keine Pflichtlücke und in Audit nachvollziehbar.
- Normative Änderungen an der P00-Invariante stoppen die Phase und verlangen expliziten Change-Prozess; die Phase ändert P00 nicht im Stillen.

## 8. Anschluss an spätere Yin/Yang-Ableitung
Erst nach einem bestandenen P12-Architektur-Cross-Audit können für die **Implementierung des Checkers selbst** die zugehörigen fachlichen Yin- und technischen Yang-Module aus der finalisierten Architektur abgeleitet werden. Das folgt den allgemeinen Genesis-/Segmentation-/Modularization-/Specification-Prinzipien. Ein P00-Release oder eine P01-Phasen-ZIP sind noch keine implementierbare Runtime, ebenso wenig ein angebliches erfolgreiches Codekonformitäts-Resultat.
