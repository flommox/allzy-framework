---
phase: P03
status: ARCHITECTURE_FINAL_FROZEN
version: 1.0.0
owner_scope: Traceability & Coverage Engine
artifact_type: architecture_documentation
---

# P03 – Requirements, Ownership und Abdeckung

## P03-Pflichtanforderungen aus der unveränderten P00

| Requirement | Vertrag | Positive Architekturtests | Negative Architekturtests | Fundstellen |
|---|---|---:|---:|---|
| `YYSCC-TRC-001` | Bidirektionales Yin→Yang→Code/Test/Evidence Mapping | 4 | 4 | `PHASE_CONTRACTS.md#p03-bc-001`, `PHASE_TRACE_GRAPH.md`, `PHASE_DATA_SCHEMAS/trace-graph.schema.json` |
| `YYSCC-TRC-002` | Coverage zählt Pflichtinventar statt gelaufene Tests | 4 | 4 | `PHASE_CONTRACTS.md#p03-bc-002`, `PHASE_COVERAGE_ALGEBRA.md`, `PHASE_DATA_SCHEMAS/coverage-report.schema.json`, `PHASE_DATA_SCHEMAS/inventory-closure.schema.json` |
| `YYSCC-TRC-003` | Mehrere Prüfmethoden je Vertrag möglich | 4 | 4 | `PHASE_CONTRACTS.md#p03-bc-003`, `PHASE_COVERAGE_ALGEBRA.md`, `PHASE_DATA_SCHEMAS/coverage-plan.schema.json` |
| `YYSCC-TRC-004` | Fehlende Tests trotz Implementierungsreferenz erkennen | 4 | 4 | `PHASE_CONTRACTS.md#p03-bc-004`, `PHASE_CAPABILITIES_AND_TEST_LINKS.md`, `PHASE_DATA_SCHEMAS/coverage-report.schema.json` |
| `YYSCC-TRC-005` | Unreferenzierter Code nachvollziehbar melden | 4 | 4 | `PHASE_CONTRACTS.md#p03-bc-005`, `PHASE_SCOPE_AND_PROHIBITIONS.md`, `PHASE_DATA_SCHEMAS/unreferenced-code-finding.schema.json` |
| `YYSCC-TRC-006` | Out-of-Scope/Verbote prüfen | 4 | 4 | `PHASE_CONTRACTS.md#p03-bc-006`, `PHASE_SCOPE_AND_PROHIBITIONS.md`, `PHASE_DATA_SCHEMAS/trace-graph.schema.json` |
| `YYSCC-TRC-007` | Applicability-Ausnahme nur mit Owner-Freigabe | 4 | 4 | `PHASE_CONTRACTS.md#p03-bc-007`, `PHASE_APPLICABILITY.md`, `PHASE_DATA_SCHEMAS/applicability-decision.schema.json` |
| `YYSCC-TRC-008` | Cross-Module Referenzen und Versionsabgleich | 4 | 4 | `PHASE_CONTRACTS.md#p03-bc-008`, `PHASE_CROSS_MODULE_AND_DIFF.md`, `PHASE_DATA_SCHEMAS/trace-graph.schema.json` |
| `YYSCC-TRC-009` | Trace-Diff zwischen Revisionen | 4 | 4 | `PHASE_CONTRACTS.md#p03-bc-009`, `PHASE_CROSS_MODULE_AND_DIFF.md`, `PHASE_DATA_SCHEMAS/trace-diff.schema.json` |
| `YYSCC-TRC-010` | Deklarierte Coverage pro Verifier-Capability | 4 | 4 | `PHASE_CONTRACTS.md#p03-bc-010`, `PHASE_CAPABILITIES_AND_TEST_LINKS.md`, `PHASE_DATA_SCHEMAS/capability-map.schema.json` |
| `YYSCC-TRC-011` | Keine Vermischung von Evidence mit Source-of-Truth | 4 | 4 | `PHASE_CONTRACTS.md#p03-bc-011`, `PHASE_MASTER.md`, `PHASE_TRACE_GRAPH.md`, `PHASE_DATA_SCHEMAS/trace-graph.schema.json` |

## Abdeckung und nicht vorweggenommene Nachweise
Alle 11 P03-Requirements sind genau einer Phase und einem normativen P03-BC-Vertrag zugeordnet. 88 geplante Architektur-Akzeptanzszenarien sind referenziert und ausführbar **erst nach Implementierung** eines realen Checkers. Die Schemas und ihre synthetischen Fixtures werden jedoch als Dokumentations-Artefakte tatsächlich mit einem lokalen Validator geprüft. Architektur-Tests sind keine Conformance-Engine-Runtime-Tests.
