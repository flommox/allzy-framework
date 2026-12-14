---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---


# P10 – Quellenabgleich und Authority

| Norm / Thema | Normative Eingabe | P10-Owner-Ausarbeitung |
|---|---|---|
| CLI / Exitcodes | P00 `06_ADAPTERS_REPORTS_REPAIR.md`, `YYSCC-INT-001`; P04 GateDecision | `PHASE_CLI_PROTOCOL.md` |
| JSON Source | P00 `schemas/verification-report.schema.json`; P02 Revisionen | `PHASE_JSON_AND_VERSIONING.md` |
| SARIF | P00 Exports, P05 findings, P07 advisory | `PHASE_SARIF_MAPPING.md` |
| JUnit | P00 Exports, P06 Runtime Cases, P08 Evidence | `PHASE_JUNIT_MAPPING.md` |
| Markdown/HTML | P00 Report Renderer, P09 Privacy | `PHASE_HUMAN_RENDERING.md` |
| CI | P04 `gate-decision.schema.json`, `enforcement-handoff.schema.json` | `PHASE_CI_ENFORCEMENT.md` |
| Plugin/Capability | P00 `adapter-descriptor.schema.json`, P05/P06/P07 capabilities | `PHASE_ADAPTER_EXTENSION.md` |
| Local/Offline | P00 product-boundaries, P01, P08 detached audit | `PHASE_OFFLINE_LOCAL.md` |
| API/IPC | P00 port list, P09 Handoff Transport | `PHASE_API_TRANSPORT.md` |
| Foreign Evidence | P08 `evidence-batch`, `attestation-verification`, revocation | `PHASE_FOREIGN_EVIDENCE.md` |
| Portable Export | P08 `detached-audit-package`, P04/P09 reports | `PHASE_EXPORT_BUNDLE.md` |

## Quellenprüfung
- P00–P09 werden als **unveränderte Originalarchive** eingebettet und in `PHASE_DEPENDENCIES.json` mit exaktem SHA-256 geführt.
- Es werden keine unsicheren Normen aus der aktuellen Unterhaltung gegen existierende P00-Bytes ausgetauscht; P00 bleibt eingefroren. Der im P00-CLI-Abschnitt unklare Utility-Exit0-Scope ist in P10 als **explizite beschränkte Auslegung** dokumentiert, nicht durch Bearbeitung der P00 geändert.
- Externe Formate SARIF 2.1.0 und JUnit XML sind Interoperabilitätsziele, keine unabhängigen P04-Gate-Quellen. Deren offizielle Standardspezifikationen sind für eine spätere Implementierung versionsgebunden zu kontrollieren.
- Alle projektspezifischen Plattformen, Frameworks oder Third-Party-Tools sind lediglich optionale Hosts. Kein proprietäres Produkt ist normative Voraussetzung.
