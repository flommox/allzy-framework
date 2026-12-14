---
phase: P03
status: ARCHITECTURE_FINAL_FROZEN
version: 1.0.0
owner_scope: Traceability & Coverage Engine
artifact_type: architecture_documentation
---

# P03 – Elf verbindliche Trace/Coverage-Verträge

## Normative P03-Boundary-Contracts
Alle folgenden Verträge sind MUST. Sie ergänzen P00 und konkretisieren P02, ohne beide zu mutieren. Der Bindungsanker ist die jeweilige P00-Requirement-ID. Jeder Vertrag hat ein Positiv- und Negativorakel; Details stehen in den nachgeordneten Domänendokumenten.

## P03-BC-001
### Bidirektionaler Normgraph
**Owner Requirement:** `YYSCC-TRC-001`. **Normative Regel:** Jeder aktive Yin-Intent benötigt autorisierte Yang-Kanten; Yang führt zu atomaren Criteria, Criteria zu Verifierprofilen, Code-/Test-/Evidence-Referenzen; Vorwärts-/Rückwärtsabfrage basieren auf denselben, resolvierten, revisionsgebundenen Edges. Deklarierte Kanten sind kein Proof.

**Abnahme:** Yin->Yang->Criterion->Method und Rückwärtssuche ergeben identische IDs mit eingefrorener Source.

**Negativorakel:** Yin ohne Yang, Orphan-Edge oder Backlink auf andere Revision blockiert.

**Downstream:** Für finale PASS-Entscheidung erforderlich sind P04-Gate und P08-Evidence-Trust; P03 liefert lediglich nachprüfbare Graph-/Coverage-Metadaten.

## P03-BC-002
### Vollständiger Denominator
**Owner Requirement:** `YYSCC-TRC-002`. **Normative Regel:** `R` entsteht aus **allen** autorisierten Pflichten der Source-Closure, niemals aus gelaufenen Tests oder gelieferten Befunden. Jedes Criterion ist einmal vorhanden. R=A+N+U; V⊆A.

**Abnahme:** 500 anwendbare Pflicht-Criteria, 480 qualifiziert, Coverage 0.96 und NO-GO.

**Negativorakel:** 480 bestandene von 480 ausgeführten Tests werden nicht zu 100 Prozent von 500 Pflichten.

**Downstream:** Für finale PASS-Entscheidung erforderlich sind P04-Gate und P08-Evidence-Trust; P03 liefert lediglich nachprüfbare Graph-/Coverage-Metadaten.

## P03-BC-003
### Mehrere Methoden ohne Doppelzählung
**Owner Requirement:** `YYSCC-TRC-003`. **Normative Regel:** Jedes Criterion hat eine eindeutige Identität und eine Menge vertraglich geforderter `verification_id`s. Verifier- und Testidentitäten werden getrennt; mehrere qualifizierte Ausführungen erhöhen den Denominator nicht. Alle laut Policy verpflichtenden Methoden müssen erfüllt sein.

**Abnahme:** Drei Tests für ein Criterion resultieren in genau einer gezählten Pflicht.

**Negativorakel:** Duplizierte Test-ID oder Evidence-ID erhöht R/V nicht und erzeugt bei Konflikt einen Blocker.

**Downstream:** Für finale PASS-Entscheidung erforderlich sind P04-Gate und P08-Evidence-Trust; P03 liefert lediglich nachprüfbare Graph-/Coverage-Metadaten.

## P03-BC-004
### Testdefintion vs Run vs Evidence
**Owner Requirement:** `YYSCC-TRC-004`. **Normative Regel:** Für jede Prüfmethode werden vier Schritte getrennt: Test/Oracle spezifiziert, physisch vorhanden, tatsächlich an die Baseline gebunden ausgeführt, Evidence gültig. `tests_declared>0` oder `execution_count>0` ist allein kein Proof.

**Abnahme:** Fehlender Run nach Testdefinition führt NOT_RUN.

**Negativorakel:** Nur benannter, nicht materialisierter Test gilt nicht als PASS.

**Downstream:** Für finale PASS-Entscheidung erforderlich sind P04-Gate und P08-Evidence-Trust; P03 liefert lediglich nachprüfbare Graph-/Coverage-Metadaten.

## P03-BC-005
### Unreferenzierter Code und Policy
**Owner Requirement:** `YYSCC-TRC-005`. **Normative Regel:** Codeinventar wird unabhängig vom Trace-Graph entdeckt und gegen erlaubten Scope, kontrollierte Ausnahmen, Build-/Vendor-Ausnahmen und Closed/Open-World-Regeln verglichen. Ein unreferenziertes Artefakt löst zuerst ein klassifiziertes Finding aus, nicht pauschal einen Contract FAIL.

**Abnahme:** Erlaubte Helper-Datei wird mit Owner/Policy verknüpft und nicht als Vertragsverstoß klassifiziert.

**Negativorakel:** Legitimer Helper wird nicht automatisch FAIL; verbotenes Feature wird nicht als Erweiterung verschwiegen.

**Downstream:** Für finale PASS-Entscheidung erforderlich sind P04-Gate und P08-Evidence-Trust; P03 liefert lediglich nachprüfbare Graph-/Coverage-Metadaten.

## P03-BC-006
### Verbotene und Out-of-Scope-Funktionen
**Owner Requirement:** `YYSCC-TRC-006`. **Normative Regel:** `MUST_NOT`, Verbote und projektspezifische Non-Goals bleiben als benannte negative Criteria aktiv; `FORBIDS`-Edges müssen maschinenreferenzierbar sein. Eine Umsetzung außerhalb eines genehmigten Scopes darf nicht ohne Nachweis entwarnt werden.

**Abnahme:** Verbotener Export mit verifizierbarem Negativorakel wird als Vertragsverstoß klassifiziert.

**Negativorakel:** Nicht spezifizierte Featureerweiterung wird nicht unbesehen akzeptiert.

**Downstream:** Für finale PASS-Entscheidung erforderlich sind P04-Gate und P08-Evidence-Trust; P03 liefert lediglich nachprüfbare Graph-/Coverage-Metadaten.

## P03-BC-007
### Ownerautorisierte Geltung
**Owner Requirement:** `YYSCC-TRC-007`. **Normative Regel:** Geltungsprädikate werden nur mit fixiertem Kontext dreifach ausgewertet. `NOT_APPLICABLE` braucht festgehaltenen Ausdruck, Kontextfingerprint, Grund und Owner-Autorität. Agenten dürfen Geltung nicht selbst lockern.

**Abnahme:** Genehmigter Out-of-Scope-Kontext bleibt in R als N sichtbar.

**Negativorakel:** Ein selbstdeklarierter N/A-Wert ohne Approval kann R nicht verkleinern.

**Downstream:** Für finale PASS-Entscheidung erforderlich sind P04-Gate und P08-Evidence-Trust; P03 liefert lediglich nachprüfbare Graph-/Coverage-Metadaten.

## P03-BC-008
### Cross-Module und Revision
**Owner Requirement:** `YYSCC-TRC-008`. **Normative Regel:** Edges zwischen Modulen müssen existierende Module/Contracts referenzieren. Die referenzierten IDs und Revisionen sind auflösbar; kompatible Migrationsbeziehungen werden nach vorab erklärten Policies bewertet. Kein automatischer „latest“-Resolver.

**Abnahme:** Kompatible Modul-Revisionen sind im Graph explizit gebunden.

**Negativorakel:** Nicht vorhandener Modulref oder ungeprüfter Revisionssprung blockiert.

**Downstream:** Für finale PASS-Entscheidung erforderlich sind P04-Gate und P08-Evidence-Trust; P03 liefert lediglich nachprüfbare Graph-/Coverage-Metadaten.

## P03-BC-009
### Revision Delta und Impact
**Owner Requirement:** `YYSCC-TRC-009`. **Normative Regel:** Ein Vergleich zweier autorisierter Baselines erstellt disjunkte Mengen `added`, `removed`, `modified`, `unchanged` und ein transitives Impact-Set. Entfernte Pflicht darf nur mit Change-/Owner-Entscheid als regelkonform gelten; frühere Evidence wird nicht ungeprüft übernommen.

**Abnahme:** Pflichtänderung erzeugt Recheck-Plan mit Betroffenen.

**Negativorakel:** Entfernte MUST-Norm verschwindet nicht still aus Coverage.

**Downstream:** Für finale PASS-Entscheidung erforderlich sind P04-Gate und P08-Evidence-Trust; P03 liefert lediglich nachprüfbare Graph-/Coverage-Metadaten.

## P03-BC-010
### Capability- und Verifier-Abdeckung
**Owner Requirement:** `YYSCC-TRC-010`. **Normative Regel:** Für jede Pflichtmethode wird ein konkreter Verifier-Capability-Vertrag samt Version, Methode, Oracle, Evidence-Typ, Trust-Profil und Verfügbarkeit benötigt. SUPPORT bedeutet nicht erfolgreiche Ausführung, Ausführung nicht Beweis.

**Abnahme:** Fehlende Capability resultiert in UNKNOWN/UNSUPPORTED_CAPABILITY.

**Negativorakel:** Nicht unterstützte oder untrusted Methode wird nie PASS.

**Downstream:** Für finale PASS-Entscheidung erforderlich sind P04-Gate und P08-Evidence-Trust; P03 liefert lediglich nachprüfbare Graph-/Coverage-Metadaten.

## P03-BC-011
### Authority: Spec ≠ Evidence
**Owner Requirement:** `YYSCC-TRC-011`. **Normative Regel:** Der Graph enthält normative und abgeleitete Knoten mit unterschiedlichen Authority-Klassen. Nur eine autorisierte P02-Baseline schafft/ändert Norm. Findings, LLM-Reviews, Testcode, Kommentare oder Codeinventar dürfen keine neue Norm schreiben.

**Abnahme:** Verdächtige Codeabweichung wird als Finding und ggf. Owner-Review, nicht als neue Muss-Anforderung, markiert.

**Negativorakel:** Code erzeugt keine neue Pflichtnorm durch denselben Namen oder Kommentar.

**Downstream:** Für finale PASS-Entscheidung erforderlich sind P04-Gate und P08-Evidence-Trust; P03 liefert lediglich nachprüfbare Graph-/Coverage-Metadaten.

## Fehlerklassen und Autorität
| Fehler | Verantwortlicher Owner | Konsequenz |
|---|---|---|
| Fehlende Norm-/Yang-Kante | P02 Source / P03 Mapping | `SPEC_GAP` → Blocker |
| Ungültiger Codepfad | P03 Discovery/P05 Resolver | `UNKNOWN` oder evidenzbasierter `FAIL` |
| Ungelaufene Prüfung | P06 Runner / P03 Matrix | `NOT_RUN` → Blocker |
| Unsupported Verifier | P10 Adapter / P03 Capability-Mapping | `UNKNOWN` → Blocker |
| Untrusted/alte Evidence | P08 | `ERROR/UNKNOWN` → Blocker |
| Policy-genehmigtes N/A | P02 Owner / P03 Evaluation | Nur aus anwendbarer Menge entfernen |
| Spezifikationsdiff/gelöschte Pflicht | P02 Change / P03 Delta | Neuvalidierung erforderlich |
| Verletzter Verbotstest | P05/P06/P07 | `FAIL` mit Evidence → Blocker |

Normative Wörter **MUST**, **MUST_NOT**, **SHOULD**, **MAY** sind Modalitäten aus der externen Spec; Produktrequirements dieser Architekturphase sind separat markiert.
