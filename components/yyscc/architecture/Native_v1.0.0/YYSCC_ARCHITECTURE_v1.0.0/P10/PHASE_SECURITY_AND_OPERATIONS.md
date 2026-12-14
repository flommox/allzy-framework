---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---


# P10 – Cross-cutting interface security, reliability and privacy

## Input boundaries
CLI flags, files, JSON, SARIF, JUnit XML, externe Adapter-Descriptoren, API bodies, source-text und Repair-Nachrichten sind unabhängig vom Transport als untrusted anzunehmen. Schemas schützen Form, P08 prüft Evidenz, P11 überprüft später die operativen Isolationsmaßnahmen. P10 verlangt entsprechend: eindeutige Canonicalization, Resource-/Size-Limits, Encoding-Regeln, Timeout- und Cancellation-Semantik, Redaction, minimierte Credential-Scopes, isolierte Render-Prozesse und sichere URI-Behandlung.

## Threat -> constraint -> outcome
| Threat | P10 constraint | failure state |
|---|---|---|
| Source HTML/Markdown injection | context-aware escape/sanitize; no remote execution | `EXPORT_REJECTED` |
| XML XXE/ENTITY | DTD/entities disabled | `INVALID_XML` |
| URI path traversal/symlink | normalized relative paths + root binding | `PATH_SCOPE_VIOLATION` |
| Stored report tamper | recompute digest, P08 trust | `TRUST_UNQUALIFIED` |
| Report-to-Release confusion | `command_kind` + P04 gate binding | `CI_GATE_BLOCKED` |
| Plugin undisclosed side effect | capability probe + network policy | `CAPABILITY_REJECTED` |
| Retry double execution | caller-bound idempotency key | `IDEMPOTENCY_CONFLICT` |
| Stale trust snapshot | P08 freshness and revocation check | `STALE_EVIDENCE` |
| Unredacted secrets | field classification + pre-export scan | `PRIVACY_BLOCKED` |
| Renderer crash/write partial | temp write + atomic commit + manifest | `INCOMPLETE_EXPORT` |
| Unsupported format/major | explicit compatibility error | `VERSION_UNSUPPORTED` |

## Host security ownership
P11 führt die systematische Threat-Model-/Operational-Härtung auf Basis dieser Schnittstellenverträge durch. P10 **gibt keine Produktionssicherheitsbescheinigung** für eine noch nicht existierende Implementierung. Auf einem Host ohne ausreichende Isolation kann ein fehlender Runner oder Renderer nicht durch irreführende `PASS`-Zuweisung umgangen werden.
