---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---

# P10 – JSON-Schema-Register

| Schema | Normative extension purpose | Example |
| `cli-invocation.schema.json` | Canonical CLI invocation metadata; flags are command-specific. | `EXAMPLES/cli-invocation.example.json` |
| `cli-result.schema.json` | Command result and explicit gate/utility distinction. | `EXAMPLES/cli-result.example.json` |
| `report-projection.schema.json` | View provenance without changing source gate. | `EXAMPLES/report-projection.example.json` |
| `sarif-mapping.schema.json` | Mapping plan, not the external SARIF 2.1.0 JSON output schema. | `EXAMPLES/sarif-mapping.example.json` |
| `junit-mapping.schema.json` | JUnit projection metadata; NOT a replacement for P04 verification. | `EXAMPLES/junit-mapping.example.json` |
| `rendered-report.schema.json` | Human report renderer provenance and security claims. | `EXAMPLES/rendered-report.example.json` |
| `ci-verdict.schema.json` | CI consumer sample; no P10 grant authority. | `EXAMPLES/ci-verdict.example.json` |
| `adapter-probe.schema.json` | Probe result, distinct from P00 adapter descriptor. | `EXAMPLES/adapter-probe.example.json` |
| `adapter-selection.schema.json` | Deterministic capability selection for optional plugins. | `EXAMPLES/adapter-selection.example.json` |
| `operation-envelope.schema.json` | Optional API transport neutral logical request. | `EXAMPLES/operation-envelope.example.json` |
| `foreign-evidence-import.schema.json` | Foreign evidence imports must qualify through P08. | `EXAMPLES/foreign-evidence-import.example.json` |
| `export-bundle.schema.json` | Portable offline archive inventory with truthful completeness/loss indicators. | `EXAMPLES/export-bundle.example.json` |

Alle Schemas verwenden JSON Schema Draft 2020-12. P10-Schemas sind Ergänzungs-/Transportobjekte; sie ersetzen **nicht** die P00/P04/P08/P09-Originalschemas. Alle Beispiele sind synthetisch. Schema-Conformance allein reicht nicht für Cross-Object-Semantik oder Kryptographie. Der Paketvalidator kombiniert JSON-Schema, referenzielle Konsistenz und native semantische Negativfälle.
