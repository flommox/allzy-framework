---
phase: P04
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: GATE_ENGINE
---

# P04 – Errors And Retry

## Fehlerursachen sind nicht austauschbar
`FAIL` bedeutet eine vertrauenswürdig belegte, konkrete Vertragverletzung **im Implementierungsziel**. `ERROR` bedeutet Tool-/Runner-/Adapter-/Testinfrastrukturdefekt oder unqualifizierbare Evidence. `UNKNOWN` bedeutet unsupported, offene Geltung oder fehlendes überprüfbares Oracle. `NOT_RUN` beschreibt nicht gestartete, abgebrochene oder durch gescheiterte Prerequisites übersprungene notwendige Prüfungen. `SPEC_CONFLICT` und `SPEC_GAP` adressieren die Specs, nicht automatisch den Coding-Agenten.

| Quelle | Beispiel | Criterion | Blocker | Erstverantwortung |
|---|---|---|---|---|
| Target implementation | Gegenbeleg für `MUST_NOT` | FAIL | CONTRACT_FAILURE | Implementer |
| Normative source | Zwei unverträgliche Yang-Statements | UNKNOWN | SPEC_CONFLICT | Spec-Owner |
| Source coverage | Yin ohne gebundene Yang-Pflicht | UNKNOWN | SPEC_GAP | Spec-Owner |
| Capability | Pflichtmethoden-Adapter fehlt | UNKNOWN | UNSUPPORTED_CAPABILITY | Integrator |
| Runner | Timeout, Crash, OOM | ERROR | RUNTIME_ERROR | Runner-Operator |
| Evidence | Hash-/Trust-/Expiry-Fehler | ERROR / UNKNOWN | EVIDENCE_INVALID | Evidence-Provider |
| DAG | Prerequisite kaputt | NOT_RUN | COVERAGE_INCOMPLETE | Controller/Runner |
| Security | Code fordert nicht genehmigtes Netzwerk | ERROR / NOT_RUN | SECURITY_POLICY | Security-Controller |
| Human cancellation | Cancel vor Abschluss | NOT_RUN | CANCELLED | Caller |

Korrigierende Retries sind neue Runs, deren `parent_run_id` auf alten Lauf zeigt; P04 schreibt keinen Code und ändert keine Spec. `retriable=true` kann bei transienten Runnerfehlern gesetzt werden; der Report bleibt BLOCKED. Retry-Budgets, Schleifen-/Progressschutz und die Kommunikation zum Agenten gehören P09. P04 verhindert in-place Wiederöffnung und schreibt unveränderliche Kausalketten vor. Keine erratene fehlerhafte Codezeile aus einem abstürzenden Test ohne Assertion-Evidence.
