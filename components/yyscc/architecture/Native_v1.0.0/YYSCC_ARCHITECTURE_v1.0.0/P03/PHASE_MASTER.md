---
phase: P03
status: ARCHITECTURE_FINAL_FROZEN
version: 1.0.0
owner_scope: Traceability & Coverage Engine
artifact_type: architecture_documentation
---

# P03 – Traceability & Coverage Engine: vollständiger Architekturmaster


## 1. Auftrag, Zweck und Grenze
P03 spezifiziert den **abgeleiteten, revisionsgebundenen Referenzgraphen und die Vollständigkeitsberechnung** zwischen einer autorisierten Yin/Yang-Spezifikation und Code-/Test-/Evidence-Artefakten. Die autoritative Pflichtmenge stammt ausschließlich aus **P02 SpecManifest + ContractRegistry + BaselineLock + VerificationPolicy**; P03 erzeugt keine fachlichen Verträge und verändert keine Norm. P03 wird erst nach Erstellung einer Implementierung als Vorbereitungs- und Auswertungsschicht des Conformance-Laufs verwendet. Ein Prüfer ist **kein Implementierungsagent** und schreibt keine Quelldateien oder Yin/Yang-Verträge um.

**Produktunabhängigkeit:** Die Engine ist ein separater, frei portierbarer Framework-Core. Sie darf ohne proprietäre Konten, bestimmte IDE, CI, Hosting-, Storage-, Search-, Graphdatenbank-, Cloud-, KI- oder ALLZY-/Ownzy-Dienste arbeiten. Die Graph-Abbildung ist ein abstraktes Datenmodell; Adapter für Git, Dateisystem, beliebige Programmiersprachen oder Verifikationsanbieter sind austauschbare **Consumer-seitige Implementierungen**. Kein proprietäres Produkt ist normative Voraussetzung oder Beispielreferenz.

**Nicht-P03:** P02 besitzt Spec-/Contract-/Baseline-Schemaautorität; P04 besitzt finalen Run-State und Gate-Entscheidung; P05 prüft statische Programmbehauptungen; P06 erzeugt Runtime-Tests und Laufnachweise; P07 bewertet Semantik und Vertragskonflikte; P08 legt Beleg-Vertrauen, kryptografische Validierung, Reuse und Frische fest; P09 führt Agent-Feedback-Schleifen, P10 Export/CLI/CI, P11 harte operative Sicherheits-/Resource-Policies. P03 definiert dazu bereits notwendige **Port-Verträge**, aber keine unautorisierten Vorgaben für ihre Algorithmen.

## 2. Normative Eingaben und Baseline-Lock
1. **SpecManifest** mit Quelle, Klassifikation, `inventory_mode`, Norm-IDs, `scope_id`, `policy_ref` und Owner-Autorität (P02).
2. **ContractRegistry** mit Yin-Intents, Yang-Obligations, VerificationProfiles, ApplicabilityExpressions, kanonischen Relationen, Contract-/Profile-Revisionen (P02).
3. **BaselineLock** mit `lock_digest`, `manifest_digest`, `inventory_digest`, `policy_digest`, `source_snapshots`, Owner/Trust-Provenienz (P02); an aktuelle, tatsächlich materialisierte Bytes gebunden, nicht an mutable Branch-Namen.
4. **ContextSnapshot**: explizites, eingefrorenes Schema der Geltungsvariablen plus fachlich autorisierte Werte; Provenienz-/Trust-Prüfung ist Voraussetzung für gültige Out-of-Scope-Entscheidungen. Ein fehlender Kontextwert ist nicht gleich false.
5. **CodeSnapshot** aus dem tatsächlich zu prüfenden Commit/Build/Artefakt; alle `code_ref` müssen auf dieses Snapshot rückführbar sein. Referenz ohne materialisierte Datei/Artefakt = deklarierter Hinweis, kein Beweis.
6. **VerifierInventory**: unterstützte Methoden, Capabilities, Versionen und Vertrauensprofile. Verfügbarkeit ist von Eignung, Ausführung und gültiger Evidence getrennt.
7. **EvidenceLinks** aus P05–P08: noch nicht implementiert. Für P03 wird nur das referenzielle Austauschmodell definiert. Fixture-Payloads sind keine echte Evidence.

Vor Graph-/Coverage-Operationen müssen Schemaidentitäten, Dokumenthashes und die eingebetteten Source-IDs konsistent sein. Jede fehlende, doppelte, widersprüchliche oder vom Besitzer nicht autorisierte Pflicht-Quelle erzeugt `SPEC_GAP`, `SPEC_CONFLICT` oder `BASELINE_DRIFT`; kein „best effort PASS“.

## 3. Logische Verarbeitungspipeline
```text
LOCKED SpecManifest / ContractRegistry / BaselineLock
   -> INVENTORY_CLOSURE [autorisierte Quellen vollständig?]
   -> OBLIGATION_NORMALIZE [Yin↔Yang; unique criterion keys]
   -> APPLICABILITY_RESOLVE [three-valued; authorized context/exception]
   -> GRAPH_MATERIALIZE [typed IDs, revisions, resolved edges]
   -> CAPABILITY_PLAN [profile/method/oracle/trust capability]
   -> CODE_DISCOVERY_AND_SCOPE [referenzierte + unreferenzierte Artefakte]
   -> TEST_DEFINITION_VS_EXECUTION_VS_EVIDENCE_MATRIX
   -> COVERAGE_SNAPSHOT [status per unique mandatory criterion]
   -> TRACE_DIFF / INCREMENTAL_IMPACT [optional]
   -> P04 Gate-Aggregator / P09 Findings / P10 Exporte
```
Bei unvollständigem Preflight wird kein „leerer 100-%-Coverage“-Bericht konstruiert. Ein P03 `coverage_report` ist **eine vorläufige Rechen-/Referenzsicht**, kein Release-PASS und kein Runtime-Beweis.

## 4. Normative Coverage-Identität
`criterion_id` ist eine stabile ID für **eine einzelne, wirklich eigenständige, verbindliche Vertragsverpflichtung**, deklariert und freigegeben in der Spec-Baseline. Sie ist **kein** Testname, Code-Symbol, Quellenpfad, `evidence_id` und auch kein automatisch zufällig aus einem Testplan erzeugtes Namensschema. Pro aktiver relevanter Yang-Verpflichtung wird die zugehörige Menge atomarer, überprüfbarer Criteria aus einem autorisierten Contract/VerificationProfile erhalten; eine unzerlegte Mehrfachpflicht, die technisch nicht atomar prüfbar ist, blockiert als `SPEC_GAP`, statt künstlich 100 % zu zählen.

Die Normbeziehung ist `intent_id → contract_id → criterion_id → verification_id`. Mehrere Yin-Intents dürfen denselben Contract referenzieren; mehrere unabhängige Verifikationsmethoden dürfen dasselbe Criterion stützen; eine Methode kann mehrere Criteria prüfen, **ohne** zusätzliche Requirements zu erzeugen. Obligation-Splitting/-Merging erfordert neue autorisierte Baseline samt Migration, kein dynamisches Nenner-Tuning nach Testergebnissen.

`MUST` und `MUST_NOT` werden standardmäßig hart geprüft; andere Modalitäten nur bei **vorher eingefrorener, autorisierter** Policy-Härtung. `MUST_NOT` wird über explizit verifizierbares Negativorakel abgedeckt, nicht durch Abwesenheit einer Annotation. Alle Ursprungsknoten behalten Quelle, Revision, Scope und Authority.

## 5. Invarianten (P03-I01 bis I26)
| ID | Unverhandelbare Invariante | Blocker bei Verletzung |
|---|---|---|
| I01 | Normquellen stammen ausschließlich aus autorisierter P02-Baseline | SPEC_GAP / BASELINE_DRIFT |
| I02 | Inventar-Closure ist positiv nachgewiesen; nur aufgelistete Dateien zu sehen reicht nicht | COVERAGE_INCOMPLETE |
| I03 | Jede aktive Pflicht enthält eindeutige `criterion_id` und Quellrevision | SPEC_CONFLICT |
| I04 | Yin-Pflichten haben autorisierte Yang-Kanten | SPEC_GAP |
| I05 | Yang-Pflichten besitzen eindeutige, prüfbare Criteria | SPEC_GAP |
| I06 | `criterion_id` wird höchstens einmal gezählt | COVERAGE_INCOMPLETE |
| I07 | Test-ID und Evidence-ID ändern die Anzahl von R nicht | COVERAGE_INCOMPLETE |
| I08 | `OUT_OF_SCOPE` nur bei ownerautorisierter, eingefrorener Entscheidung | SPEC_GAP |
| I09 | `UNRESOLVED` wird nie stillschweigend `NOT_APPLICABLE` | SPEC_GAP |
| I10 | `R`, `A`, `V` und `N/A` bleiben getrennt | COVERAGE_INCOMPLETE |
| I11 | `A=∅` ist nicht 100-%-PASS | NO_APPLICABLE_CHECKS |
| I12 | Jede Pflichtmethode besitzt konkretes Oracle, Capability und Evidence-Klasse | SPEC_GAP |
| I13 | Verifier `SUPPORTED` bedeutet nicht `EXECUTED` | UNSUPPORTED_CAPABILITY |
| I14 | `EXECUTED` bedeutet nicht `EVIDENCE_VALID` | EVIDENCE_INVALID |
| I15 | Veraltete, untrusted, inkonsistente Evidence erhöht V niemals | EVIDENCE_INVALID |
| I16 | Widersprechende qualifizierte Belege führen nicht zu Majority-PASS | EVIDENCE_CONFLICT |
| I17 | Alle aktiven Edges lösen auf existierende Knoten gleicher Revision und Scope auf | SPEC_GAP |
| I18 | Trace ist bidirektional abfragbar; Backlink muss dieselbe Kante meinen | COVERAGE_INCOMPLETE |
| I19 | Cross-Module-Kanten benötigen kompatible Versionsresolution | SPEC_CONFLICT |
| I20 | `FORBIDS` enthält Negativorakel und verbotene Zielreferenz | SPEC_GAP |
| I21 | Unreferenzierter Code ist Policy-basiert zu klassifizieren, nicht pauschal FAIL | POLICY_MISMATCH |
| I22 | Entfernte/ersetzte Pflicht im Revision-Diff wird nie ignoriert | BASELINE_DRIFT |
| I23 | Diagnostic-Recheck ist kein finaler Release-Nachweis | COVERAGE_INCOMPLETE |
| I24 | Code- oder Testbefunde erzeugen keine neuen Normtexte | SPEC_CONFLICT |
| I25 | Snapshot-/Trust-Änderung entwertet nicht belegbare Evidence-Reuse | EVIDENCE_INVALID |
| I26 | Kein automatisches Release-PASS ohne P04-Gate samt P08-Evidence-Validierung | COVERAGE_INCOMPLETE |

## 6. Algorithmen und Grenzfälle
Der eigentliche Pflichtbestand `R` wird vor Start aller Tests aus der aufgelösten P02-Baseline gebildet. `A` ist die Teilmenge mit autorisiertem `IN_SCOPE`; `N` die autorisiert `OUT_OF_SCOPE` erklärte Menge; `U` alle ungeklärten Geltungen. `R = A ⊎ N ⊎ U` (disjunkte Zerlegung). Für `V` gilt `V ⊆ A`: nur belegte, **nach P08 gültige und an dieselbe Revision gebundene** vollständige Criteria. Bei `U≠∅`, nicht nachgewiesener Inventar-Closure, ungültiger Authority oder `|A|=0` ist `mandatory_coverage = null`, niemals `1.0`. Für `|A|>0` und `U=∅` ist `mandatory_coverage=|V|/|A|`. Coverage `1.0` **allein** ist nicht hinreichend für Gate-PASS; globale P04-Blocker bleiben entscheidend. Ein `FAIL`, `UNKNOWN`, `ERROR` oder `NOT_RUN` bei anwendbarem Criterion blockiert.

**Synthetisches Demonstrationsbeispiel:** 500 verbindliche anwendbare Criteria; 480 haben qualifizierte PASS-Belege; 20 wurden nicht geprüft. Ergebnis `480/500 = 96 %` und `BLOCKED`. 480/480 grüne **ausgeführte** Tests sind kein 100-%-Beweis. Bei 1 Criterion und drei PASS-Tests lautet der Nenner weiterhin 1.

## 7. Rückwärts- und Vorwärtsnavigation
Beide Richtungen werden aus **derselben Menge gerichteter, typisierter und revisionsgebundener Kanten** abgeleitet. Eine UI darf Backlinks anzeigen, aber keine zweiten alternativen Kanten als Wahrheit speichern. Eine `implements`-Kante zeigt nur eine deklarierte Implementierung; ein `proves`-Pfad benötigt valide Evidence, freigegebene Methode und tatsächliche Beweisbindung. Kein Dateiname, Kommentar, `@contract`-Tag oder LLM-Hinweis ist für sich allein Beweis.

## 8. Codeentdeckung und Boundary-Policy
Der Projektscope bestimmt, welche Code- und Buildartefakte geprüft werden; das Scanning liefert `discovered_artifacts`, unabhängig von vorhandenen Spec-Referenzen. `CLOSED` bedeutet: geschlossene Inventar- und Scope-Policy und geschlossene normative Features; nicht jeder Hilfscode ist verboten. `OPEN` erlaubt zusätzliche Features nur im explizit gestatteten Erweiterungsraum und unter den weiterhin gültigen Verboten. Ein unbekanntes Artefakt ist zunächst `PENDING_REVIEW`; echte `FORBIDS`-Verletzungen können `PROHIBITED_FEATURE` melden, aber nur mit Methode/Evidence. Der Umfang des Unreferenced-Scans, ignored paths, generierter Code und vendored dependencies müssen vor dem Lauf revisionsgebunden in Policy erklärt sein. Unvollständiges Discovery darf nicht 100 % suggerieren.

## 9. Nachgelagerte Ports
- **P04** erhält `CoveragePlan` + `CoverageReport` + deterministische Blocker, besitzt einzig die finale Gateentscheidung.
- **P05–P07** konsumieren `Criterion/VerifierBinding` und liefern Verifikations-Outputs; P03 beansprucht keine statischen, dynamischen oder semantischen Prüfresultate ohne diese Adapter.
- **P08** besitzt Evidence-Trust und Reuse-Regeln; P03 zählt nur durch P08 qualifizierte Outcomes.
- **P09** referenziert Finding/Code-Locations/Impacts, verwaltet aber Agenten-Reparaturen.
- **P10** konsumiert Graph-/Coverage-Sichten für CLI/JSON/SARIF/HTML, ohne den Graph als Pflichtdatenbank aufzuzwingen.
- **P11** legt Budgets/Parser-Limits/DoS- und Sandbox-Schutz fest; P03 darf keine beliebigen Prädikate ausführen.

## 10. Architektur-Status
Alle folgenden JSONs und Tests sind **synthetische Dokumentations-Fixtures**, keine erfolgreiche Prüfung fremden Codes. P03 kann `ARCHITECTURE_FINAL_FROZEN` erreichen, ohne dass P04–P11 implementiert wären. Für eine reale Release-Freigabe müssen diese späteren Komponenten und ihre Nachweise tatsächlich existieren.
