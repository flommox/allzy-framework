---
phase: P03
status: ARCHITECTURE_FINAL_FROZEN
version: 1.0.0
owner_scope: Traceability & Coverage Engine
artifact_type: architecture_documentation
---

# P03 – Coverage-Mathematik, Inventarschluss und Gate-Handoff


## 1. Definitionen
`R`: eindeutig identifizierte Pflicht-Criteria aus autorisierter, vollständiger P02-Baseline, inklusive negativer Verträge und project-policy-gehärteter SHOULD/MAY. `A` ist die anwendbare Teilmenge, `N` die mit vorab genehmigtem `OUT_OF_SCOPE` belegte Teilmenge, `U` die ungeklärte Geltung; `R = A ⊎ N ⊎ U`, daher `|R|=|A|+|N|+|U|`. `V⊆A` enthält ausschließlich vollständig durch gültige Evidence belegte Criteria; `F`, `Q`, `T`, `E` bilden jeweils `FAIL`, `UNKNOWN`, `NOT_RUN`, `ERROR`, disjunkt zu V. `mandatory_coverage` bezeichnet bei gültigem nichtleerem A und leerem U den rationalen Anteil `|V| / |A|`. `null` bedeutet **nicht entscheidbar**, nicht Null Prozent und nicht Hundert Prozent.

## 2. Der Nenner wird vor dem Test festgelegt
P02s Quellenregister + Source-Snapshot + Policy bilden das Inventar. Das `InventoryClosure`-Record nennt erkannte, autorisierte Quellen sowie ausgeschlossene Quellen und die vollständige Manifest-Quelle. Es muss gegen `BaselineLock.payload.inventory_digest` und `manifest_digest` gegengeprüft werden. `inventory_mode=CLOSED` gilt für Release-100-%: alle normativen Quellen und Scope-Exclusions müssen vom Owner explizit deklariert und auf tatsächlich geprüfte Bytes abgebildet sein. Ein `inventory_mode=OPEN` ist zulässig für Discovery/Diagnostic, gibt aber keinen 100-%-Release-PASS für undefinierte Pflichten; ein zusätzlicher autorisierter Snapshot des konkret geschlossenen Release-Scopes ist notwendig.

Scope-Shrinking gegen Ende des Tests ist unzulässig. `APPROVED_NA` liegt weiterhin im Gesamtsatz R; es verschwindet nur aus A. Genehmigte N/A sind im Report sichtbar samt Begründung und Audit-Referenz. Der Agent darf die `policy_ref` und die Count-Baseline nicht selbst ändern.

## 3. Ein Kriterium – mehrere Belege
Für ein Criterion C mit Verifikationsprofilen `M(C)` bestimmt die P02-Policy, ob **alle** Methoden verpflichtend sind oder explizite, dokumentierte Alternativen gewählt werden dürfen. P03 bewahrt `M(C)` vollständig und berechnet nur Erfüllung. Für jede erforderliche Methode: `profile_exists`, `capability_resolved`, `test_defined` oder qualifizierter anderer Methodentyp, `run_executed`, `evidence_trusted`, `revision_bound`, `oracle_satisfied`. Nur die vollständige Konjunktion je geforderter Methode zählt als C∈V. Ein Test, der 15 Anforderungen prüft, schafft 15 **separat** bewertete Criteria und 15 separat zuordenbare Assertions; ein Sammel-PASS ohne individuelle Orakel reicht nicht.

## 4. Deterministischer Algorithmus (für P04 konsumierbar)
```text
deriveCoverage(specLock, registry, ownerContext, codeSnapshot, verificationMatrix):
  require validateP02SchemasAndHashes(specLock, registry)
  require validateOwnerAuthority(specLock) and inventoryClosureVerified(specLock)
  R = atomicMandatoryCriteria(registry, lockedPolicy(specLock))
  require R fully enumerated and unique and R not empty
  A,N,U = {},{},{ }
  for c in R:
    a = evaluate3val(c.applicability, ownerContext)
    if a == IN_SCOPE: A.add(c)
    elif a == OUT_OF_SCOPE and authorizedNA(c, specLock, ownerContext): N.add(c)
    else: U.add(c)
  require A disjoint N disjoint U and union(R) == A union N union U
  if U != {} or A == {}: coverageRatio = null
  else:
    V = {c in A | everyMandatoryMethodHasP08QualifiedEvidence(c, specLock, codeSnapshot)}
    coverageRatio = exactRatio(|V|, |A|)
  blockers = unresolvedEdges + unknownCapabilities + missingTestRuns
             + evidenceProblems + unapprovedNA + specGaps + coverageGaps
  return CoverageReport(R,A,N,U,V,coverageRatio,blockers,baseline_refs)
```
Das Modell listet zusätzlich jede nicht belegte Pflicht einzeln und erklärt ihren Grund. `coverage_ratio=1.0` wird nie allein in `gate_status=PASS` übersetzt; das ist Verantwortung P04, inklusive EVIDENCE-, SECURITY- und POLICY-Blockern.

## 5. Unterschiedliche Statusfälle
| Fall | Ergebnis für Criterion | Coverage | Gesamtfreigabe |
|---|---|---|---|
| Erforderlicher Test vorhanden, nicht ausgeführt | NOT_RUN | keine Deckung | Block |
| Methode nicht unterstützt | UNKNOWN | keine Deckung | Block |
| Vertrauen ungültig | ERROR/UNKNOWN | keine Deckung | Block |
| Vertragsverstoß durch valides Orakel bestätigt | FAIL | keine Deckung | Block |
| Mehrere qualifizierte Evidence widersprechen | UNKNOWN / EVIDENCE_CONFLICT | keine Deckung | Block |
| Owner-N/A gültig | NOT_APPLICABLE | nicht Teil von A; bleibt in R | kein automatischer PASS |
| Geltung unklar | UNKNOWN | Ratio `null` | Block |
| A leer | – | Ratio `null` | NO_APPLICABLE_CHECKS |
| 500 A, 480 V, 20 NOT_RUN | 480 PASS / 20 NOT_RUN | 0.96 | Block |
| 1 A, 1 V, 3 positive Tests | PASS | 1.0 | P04 prüft Rest |

## 6. Abdeckung nach Dimensionen
Die Reports geben mindestens `requirement_coverage`, `method_coverage`, `test_definition_coverage`, `test_execution_coverage`, `qualified_evidence_coverage` und `cross_module_coverage` als **separate** Dimensionen an. Keiner dieser Werte ersetzt den Pflichtnenner; optionales UI darf zusätzliche Prozentwerte anzeigen, die klar beschriftet sind. Formal `methodsRequired` darf nicht zu `criteriaRequired` addiert werden. Ein fehlender Methodentest kann das betreffende Criterion trotz alternativer vorhandener Tests blockieren.

## 7. Auditierbarkeit / Code ohne Tests
Jeder Pflichtdatensatz enthält `criterion_id`, `contract_id`, `contract_revision`, `scope_id`, `applicability_decision_id`, `required_methods[]`, `code_refs[]`, `test_definition_refs[]`, `test_run_refs[]`, `evidence_refs[]`, `criterion_status`, `block_reasons[]`. Bei fehlendem Code-Kandidaten, Testdefinition oder Runner wird die erste nachweisbare Lücke explizit markiert, ohne eine technische Ursache zu halluzinieren. Fehlende Testdefinition ist je Methode ein eigenes `TEST_DEFINITION_MISSING`, ein vorhandener, nie gestarteter Test ist `NOT_RUN`.

## 8. Release vs Diagnostic
Diagnostische Teilscans dürfen eine ausdrücklich `partial` markierte Coverage-Sicht erzeugen, mit `eligible_for_release=false`, ohne alte bestandene Bereiche vorzutäuschen. Der finale Lauf erfordert ein geschlossenes Inventar und alle obligatorischen Belege bzw. qualifizierte, bewiesene Reuse-Regeln P08. P03 schlägt Recheck-Impact vor, führt aber keinen eigenen Release-PASS aus.
