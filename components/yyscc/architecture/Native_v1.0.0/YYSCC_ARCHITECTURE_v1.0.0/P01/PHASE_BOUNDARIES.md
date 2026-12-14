---
project: Yin/Yang Spec-to-Code Conformance Checker
phase: P01
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
language: de
machine_keys: en
P00_version: 1.0.0
P00_sha256: e4870728abd5979e7eb738ed1808da5b2ab0392a53c2b09a80f79c47542faa78
---

# P01 – Framework-, Modul- und Owner-Grenzen

## 1. Abhängigkeitsrichtung ist unverhandelbar
```
Independent Yin/Yang Framework core (generic specifications & contracts)
               ↑                 ↑
     Independent YYSCC       Other consumers
               ↑
  External IDE / CLI / CI / agent / hosted adapter
```
Die Pfeile bedeuten **Nutzung / Abhängigkeit vom Core**, nicht Besitz. Keine Framework-Komponente hat eine verpflichtende Rückabhängigkeit zu einem Consumer oder einer organisationsinternen Plattform. Der YYSCC-Core kann als eigenständige Library, CLI oder eingebetteter Checker distribuiert werden, ohne die Nutzerautorisierung, das Hosting oder den Speicheranbieter eines Consumers zu benötigen.

## 2. Drei Boundary-Typen
**Authority Boundary:** Yin/Yang-Owner erzeugen und veröffentlichen die normative, versionierte Spec. Der Checker **konsumiert** sie, darf sie aber nicht eigenmächtig erstellen, verändern, neu interpretieren oder während einer Prüfung ersetzen. Ein Konflikt ist eine Dokument-Owner-Aufgabe.

**Verification Boundary:** Checker bewertet fixierte Code-/Spec-/Policy-/Environment-Revisionsbezüge, orchestriert deklarierte Prüffähigkeiten und fasst Evidenz zusammen. Ein externer Verifier/Runner kann Daten liefern, aber keine eigene selbstbezeugte Gate-Freigabe erzwingen. Die konkrete Trust-Grenze folgt in P08/P11.

**Execution/Consumer Boundary:** Quellcodeänderung, Ticketing, Agentensteuerung, Datenspeicherung über die lokale Outputdatei hinaus, Git-/CI-/IDE-UI und tatsächliche Blockierung externer Releases erfolgen durch Consumer oder optionale Adapter. Der Checker meldet `PASS`/`BLOCKED`, er übernimmt keine Kontrolle über fremde Plattformen.

## 3. Normative Fähigkeiten als logische Ports
| Portfamilie | Mindestverantwortung P01 | Außerhalb von P01 |
|---|---|---|
| Normative Input | Autorisierte Yin/Yang-Quelle identifizierbar; bindende Teile kenntlich | Spec-Schema/Anchor/Versioning P02 |
| Snapshot Input | identifizierte Implementierungsrevision ohne Source-Mutation | Fingerprint- und Replay-Regeln P08 |
| Policy Input | explizite strict-Policy, kein versteckter PASS | Status-Reducer P04 |
| Capability Input | unverfügbare Methode sichtbar, keine Sprachfixierung | Analyzer-/Runner-Verträge P05/P06/P10 |
| Evidence Input | Evidence ist kein beliebiger grüner Text | Evidenzmodell P08 |
| Report Output | Blocker sind nachvollziehbar | canonical JSON/Projektionen P10 |
| Feedback Output | begründete Repair-/Owner-Handoffs | Handoff-Lifecycle P09 |
| Gate Output | pass/block determiniert nur freigegebenen Scope | exakte Gate-Algebra P04, externer Enforcer P10 |

## 4. Phasenowner-Matrix – keine Doppelownership
| Phase | Exklusive Detailverantwortung | Was P01 nur fordert, nicht vorgreift |
|---|---|---|
| P01 | Produktidentität, Ziel/Non-Goal, Rollen, Abhängigkeitsrichtung, normative Quellenklassifikation auf Ebene des Produktversprechens | – |
| P02 | Spec-/Contract-Metadaten, Normativitätsfelder, Baseline-Revision und Vertrags-Schemas | P01 definiert keine finale Spec-Dateistruktur |
| P03 | Graph, Coverage-Denominator, Applicability, Trace-Edges, Untraced | P01 definiert keine Graphdatenbank oder Denominatorformel |
| P04 | State Machine, deterministischer Reducer, Policy-/Failure-Algebra | P01 legt keine abschließenden Exit-Code-/Reducer-Details fest |
| P05 | Statik-/AST-/API-/Pattern-Verifier und Capability-Deckung | P01 verlangt keinen konkreten Compiler |
| P06 | dynamische Tests, Sandboxrunner, Test-Evidenzproduktion | P01 legt keinen konkreten Container-/VM-Typ fest |
| P07 | Semantikadvisory, Spec-Konflikt, Cross-Contract-Validierung | P01 ersetzt keine Owner-Spec durch eine KI-Antwort |
| P08 | Evidence-Manifest, Hashes, Integrität, Attestation, Repro | P01 erfindet keine kryptografische Beweisaussage |
| P09 | Findings, Handoff, Repair Loop, Regression und Recheck | P01 schreibt keine Coding-Agenten-SDKs vor |
| P10 | Standard-JSON, SARIF/JUnit/XML/MD/HTML, CLI/CI, Plugin-API | P01 wählt kein API-/CLI-Transportsystem verbindlich |
| P11 | Threat Model, Trust-Isolation, Security/Operations/Privacy | P01 verlangt keine einzelne Infrastruktur |
| P12 | FINAL Integration/independent audit nach vorhandenen P01–P11 FINALs | P01 behauptet keinen vollumfänglichen Release-Cross-Audit |

## 5. Konkrete Abgrenzungsfälle
**A. Reine JSON-API ohne Git:** Nutzer liefert ein Verzeichnisarchiv mit Code, Contract- und Testfixture. Der Kern kann es ohne Git-Requirement prüfen; fehlende im Auftrag geforderte Execution-Capability blockiert. P02–P08 legen Art der Bindung fest.

**B. Produkt mit zwingend bestimmtem Design-Pattern:** Der Contract Owner hat Yang normativ festgelegt. Der Checker darf das Pattern gegen die deklarierte, nachweisbare Bedingung prüfen. Das ist **Projektpflicht**, niemals globale Frameworkpflicht.

**C. UI ohne spezielle Pattern-Pflicht:** Verifier darf nicht implizit Actor, FC/IS, Ports & Adapters oder zusätzliche Layer verlangen. Stilhinweis ist allenfalls advisory, niemals fälschlicher MUST-FAIL.

**D. Externer Remote-Service:** Nur ein explizit gewählter externer Adapter darf den Service beanspruchen. Wird eine verpflichtende Prüfung dadurch nicht ausführbar, blockiert das Gate; es entsteht kein Core-Netzzwang.

**E. CI-Blockade:** Der Checker liefert das verlässliche Gate-Signal, der Host muss es technisch durchsetzen. Ignoriert eine CI es, ist das ein Integrationsfehler des Hosts und darf nicht als Checker-Erfolg verkauft werden.

**F. KI-Antwort sagt „sieht korrekt aus“:** Das allein ist weder Evidence für sämtliche Pflichtkriterien noch Autorität, eine neue Spec zu schaffen. Der Core hält die Coverage-Lücke sichtbar.

**G. Testagent überschreibt im Workspace Tests:** Prüf- und Source-Revision sind unklar geworden. Neuer Snapshot und Trust-Check sind zwingend. P08/P11 spezifizieren TOCTOU-Mitigation.

## 6. Konfliktregel
Wenn eine spätere Phase P01-Ownergrenzen überschreiten muss, wird ein nachvollziehbarer Cross-Owner-Change angefordert. Bei Widersprüchen, die P00-Entscheidungen berühren, bleibt der Phasenabschluss blockiert, bis die Autorität explizit geklärt ist. Ein Architektur-Design darf P00 keinesfalls durch einen schöneren eigenen Algorithmus übersteuern.
