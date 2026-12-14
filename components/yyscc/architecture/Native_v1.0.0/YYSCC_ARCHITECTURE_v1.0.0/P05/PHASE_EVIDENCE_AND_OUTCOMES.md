# P05 – Evidence And Outcomes


## Statische Ergebnisse ohne Gate-Selbsterhöhung
P05 eigene Outcomes: `PROVEN`, `CONTRADICTED`, `INCONCLUSIVE`, `UNSUPPORTED`, `EXECUTION_ERROR`. Diese sind keine neuen P04 Criterion-Statuswerte, sondern typisierte Zwischenresultate. Jeder P05-Task bindet `contract_id`, `contract_revision`, `criterion_id`, `verification_id`, `method=static`, `run_id` und P04 Baseline. Die Transformation zu P04 erfolgt erst nach P08 Trust/Freshness und P03 Method-Fullness.

| P05 Outcome | Bedeutung | P04 vor Trust | Möglicher P04 Criterion-Status bei qualifiziertem Proof |
|---|---|---|---|
| PROVEN | Invariant innerhalb ausgewiesener Scope-/Soundness-Annahmen gezeigt | PENDING_EVIDENCE_QUALIFICATION | PASS für **diesen** methodischen Teil; erst bei kompletter Pflichtmethodendeckung Criterion PASS |
| CONTRADICTED | Gegenbeispiel / beweisbarer Vertragsbruch | PENDING_EVIDENCE_QUALIFICATION | FAIL / CONTRACT_FAILURE |
| INCONCLUSIVE | Information, Reichweite oder Entscheidbarkeit unzureichend | UNKNOWN | UNKNOWN / COVERAGE_INCOMPLETE |
| UNSUPPORTED | Gebundene Capability fehlt | UNKNOWN | UNKNOWN / UNSUPPORTED_CAPABILITY |
| EXECUTION_ERROR | Parser/Analyzer/Resolver/Tool defekt | ERROR | ERROR / RUNTIME_ERROR |

Nicht gestartet gehört zu P04 `NOT_RUN`, nicht zu P05 Outcome. Vertrauen und Gültigkeit der Evidence beurteilt P08. Ein Analyzer behauptet nicht, dass `PROVEN` unabhängig von seinen Soundness-Annahmen absolut gilt. Ein unverifizierter Analyzer-Claim darf nicht für P04 PASS zählen. Widerspruch zwischen qualifizierten Prüfern → P04/P08 Evidence Conflict und Blocker, kein Mehrheitsvotum.

## Projektion ist noch keine Evidence
Die Datentypen `schema-parity`, `api-surface`, `control-flow` und `pattern-decision` liefern erst **provisorische Analyseprojektionen**. Selbst wenn dort `PROVEN` steht, zählt das erst nach einem gebundenen `static-assertion` mit soundem Proof-/Witness-Vertrag, P03-Methodendeckung und P08-Qualifikation. Ein äußerlich gültiges JSON ermächtigt keinen P04-Criterion-PASS.

## Beweisobjekt
`static-assertion` enthält gebundenes Oracle, Methode, Source-/Contract-Anker, Claim-Klasse, analysed-universe closure, `soundness_claim`, Annahmen, detaillierte Witness-/Proof-Artefaktreferenzen, Limitationen, Adapter-/Regeldigest. P05 Reports referenzieren P00 `finding` und P00 `evidence-manifest`, erzeugen aber selbst keinen freigegebenen Release Report. Kein fiktiver Proof wird aus synthetischen Beispielen übernommen.

## Maschinelles Feedback
`CONTRADICTED` kann P00 `finding` stützen, mit Klasse `CONTRACT_FAILURE`, `confidence=verified` nur nach qualifizierter Evidence. Heuristik → `REVIEW_REQUIRED` und `probable`/`unknown`, nicht falsches `verified`. `INCONCLUSIVE` kann mit `missing_capabilities`, `unresolved_symbols` und `required_methods` in den Agent-Handoff gehen, der nicht direkt spekulative Codeänderungen verlangt. P09 besitzt die eigentliche Repair-Payload.
