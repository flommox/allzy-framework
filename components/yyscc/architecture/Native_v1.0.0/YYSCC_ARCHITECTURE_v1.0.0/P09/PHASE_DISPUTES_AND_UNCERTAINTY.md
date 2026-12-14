---
phase: P09
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
owner_scope: REPAIR
normative_scope: normative_dispute_lifecycle
---

# P09 – Review, Unsicherheit und Anfechtung fehlerhafter Befunde

## 1. Auslöser

Unklarer Witness, eine nicht reproduzierte Behauptung, probabilistische KI-Hypothese, widersprüchliche qualifizierte Evidence, nicht auflösbare Fundstelle oder möglicher False-Positive/False-Negative-Befund erzeugt `REVIEW_REQUIRED` und einen nachvollziehbaren Dispute-Record. Er darf niemals unbesehen zum verbindlichen Code-Fix eskalieren.

## 2. Dispute-Inhalt

Ein Dispute referenziert `finding_id`, `source_report_id`, `baseline`, beanstandete Claim-Ebene (`CLASSIFICATION`, `EVIDENCE`, `APPLICABILITY`, `ROOT_CAUSE`, `TEST_ORACLE`, `FALSE_NEGATIVE`), Gegenbeleg-IDs, Reviewerrolle und angestrebte Klärung. Ein Gegenbeleg durchläuft zunächst P08-Qualifikation. Das ursprüngliche Finding und der P04-Report bleiben unverändert.

## 3. Verbindliche Transitionen

```text
OPEN → UNDER_REVIEW → (CONFIRMED | REJECTED | INCONCLUSIVE)
INCONCLUSIVE → NEW_EVIDENCE_REQUIRED → UNDER_REVIEW
```

`CONFIRMED` bedeutet, dass der Dispute fachlich bestätigt wurde, **nicht**, dass damit ein Release genehmigt ist. Der Reviewer erstellt ggf. einen autorisierten Nachfolge-Finding/Spec-Change und veranlasst neue P04-Verifikation. Ein `REJECTED`-Dispute erfordert einen begründeten Nachweis; automatisch neu versuchen ohne neue Daten ist unzulässig. Bei einer echten neuen Fehlerspur werden `false_negative_candidate` und neues P03/P04-Pflichtinventar geprüft.

## 4. Gültigkeit trotz Review

Ein formaler `FAIL` mit gültigem Proof bleibt bis zur neuen autorisierten Entscheidung ein Blocker. Ein unbewiesener Heuristikfall darf nicht als bestätigter `FAIL` ausgegeben werden; unklarer Vertragsstatus oder fehlende Evidenz blockiert das strikte Gate trotzdem. **Dispute ist keine Ausnahmeschaltung und kein Override**. Für menschliche Review-Hinweise werden Daten minimiert und Claims als `verified`, `probable` oder `unknown` getrennt gezeigt.
