---
id: ifa.p08.01
phase: P08
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07
requirement_anchors: [IFA-HOF-007, IFA-EXT-002, IFA-EXT-005, IFA-EXT-009]
language: de
---

# P08.01 — Authority, Scope, Ausführungsgrenze

**Geltung:** Normativer P08-Architekturvertrag, keine tatsächliche IFA-Implementation und keine KI-/Codeausführung. Vorphasen bleiben byteunverändert. Bei Konflikt hat P00 bzw. der fachliche Vorgänger-Owner Vorrang; Fehlstellen werden als `UNRESOLVED` dokumentiert, nicht kreativ ergänzt.


## Verbindlicher Auftrag
P08 spezifiziert die **Transport-/Koordinationsschicht** zwischen P04-Rendering, P05-Planung, P06 Gate A, P07 Gate B und den künftigen P09-Coding-Returns. Es verändert keine dieser Phasen. Quellen: vollständig und hashverifiziert vorliegende P00–P07-Archive. `P08` ist weder eigene Agentenruntime noch Dokumentenprozessor und führt keine Projektprogramme, Builds, Tests oder KI-Inferenz aus.

## Positivscope
1. Nutzergesteuerte Übergabe als kopierbarer Prompt, separate UTF-8-Dateien und ZIP. Optional `Open With`/URI/IPC/CLI/OS-Integration nur als **explizite, freigegebene Weitergabe von Daten an eine fremde Anwendung**.
2. Formatierung und Modelle über P04 beziehen, Task/Output-Authority ausschließlich vom aktuell zuständigen Phasenowner (P05–P07; P09 später).
3. Rückgabe als fremde, unvertrauenswürdige Bytes aufnehmen, sicher prüfen, einem bekannten Handoff zuordnen und den zuständigen Gate-Validator aufrufen. Der Transport bestätigt keine inhaltliche Gültigkeit.
4. Viele Fragmente und Packages mit separater Identität/Provenienz transportieren. Ohne Adapter bleibt jeder Workflow vollständig benutzbar.

## Negativscope
- Keine automatische Agentenarbeit, keine versteckten Toolcalls, keine selbständige „Remote Run“-API und kein stiller Start von Shell/CLI/Interpreter.
- Keine Umplanung von genehmigten Modulen/Work Units, keine semantische Zusammenfassung, kein eigenmächtiger Quelltext-Fix und keine Eignungsbewertung nach Marketing-Modellnamen.
- Kein Cloudzwang und keine produkt-/anbieterspezifischen Dokumentationsverträge. Der neutrale Kern kennt nur Adapter-/Capability-IDs, nicht konkrete externe Firmennamen.
- Kein `PASS`/`APPROVED` aus `COPIED`, `DOWNLOADED`, `DISPATCHED`, `RECEIVED`, Benutzer-Checkbox oder externem Modell-Selbstattest.

## Zwingende Ownership-Aufteilung
| Owner | Regel |
|---|---|
| P03 | Zustandsachsen, IDs, immutable Ledger/Journal, Candidate/Attempt/Zuweisung, Stale-Fortschreibung |
| P04 | Auswahl/Komposition/Hashing der Promptvarianten, Profile, Template-/Format-/Budgetrechte |
| P05 | Genesis, Segmentierung, Modulplan, Work Units, freigegebene Planrevision |
| P06 | Yin/Yang-Quellen, Gate A und semantische Review-Authority |
| P07 | die kanonischen drei Implementation-Dokumente, Gate B, genau eine Unit je Coding-Handoff |
| P08 | Transportmanifeste, Batch/Fragment/Adapter, Consent, Empfangs-/Copy-Protokoll, sichere Retouren-Hülle |
| P09 | Code-/Test-Evidence, Gate C, Unit/Package/Project-Abnahme |
| P10 | übergreifendes Security-, Privacy-, Plattform- und Cross-Audit, finale Release-Grenzen |

## Autoritätsinvariante
Für jeden erzeugten Handoff müssen vor dem Materialisieren die konkrete Task-Contract-Revision, Output-Contract, unveränderte Source-Snapshot-IDs, erwartete Rückgabestruktur und Zielprofilrevision bekannt sein. Abweichung von der gebundenen Quelle → Exportblocker. Ein Adapter darf nur transportbezogene Metadaten hinzufügen, nicht den vertrauenswürdigen Produktinhalt umdeuten.
