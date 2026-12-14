---
phase: P04
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: GATE_ENGINE
---

# P04 – Handoff And Dependencies

## Eingangsartefakte (verbindlich)
- P00: normative 122-Requirement-Baseline und P00 verification-policy/report/request/evidence/finding-Schemas.
- P01: unabhängiges Produktmodell und Core-/Consumer-Grenzen.
- P02: Contract Registry, Yin/Yang-IDs, Manifest, Baseline Lock, Owner-Applicability.
- P03: Trace-/Coverage-/Capability-Records, geschlossene MUST-Menge und Evidence-Qualifikationsschnittstellen.
P04 ist ohne gültige Source-Archive oder bei abweichenden SHA-256-Hard-Locks `BLOCKED_DEPENDENCY`; es findet kein stilles Ersetzen durch ähnliche Library-Dateien oder neuere `latest`-Versionen statt. Diese Package-Validierung belegt nur die **Architekturdateien**, nicht die spätere Checker-Runtime.

## Präzise Owner-Handoffs
| Phase | P04 Output | Nicht P04-Owner |
|---|---|---|
| P05 | Task-/Stage-Contract, CriterionResult-Semantik, Static-Evidence-Erwartung | AST-/Sprachanalyzer |
| P06 | Runnerzustand, Timeout-/Cancel- und Prerequisite-Gate | Sandbox-/Testausführung |
| P07 | Spec-Conflict- und Cross-Contract-Blockgründe | semantische/fachliche Entscheidungsorakel |
| P08 | Baseline-Lock-/Evidence-Consumption und Trust-Gates | Trustchain, crypto, evidence repository |
| P09 | Fehler-/Run-Handoff, finale Entscheidung, parent_run_id | Reparaturstrategie, Agent-Prompts, Schleifen-Controller |
| P10 | GateDecision und Enforcement-Handoff | CLI-Exitcodes, JSON/SARIF/JUnit/Markdown/HTML-Exporte, CI-Adapter |
| P11 | Security-Blocker und Vertrauensgrenzen | Isolationsmechanik, sichere Operationen, Threat Model |
| P12 | 13 Normverträge, Schemas, Trace, Tests und Freeze-Nachweis | unabhängiger Cross-Phase-Audit |

## Nächste zulässige Phase
`P05 – Static Analysis & Contract Verification` mit erwartetem Final-Namen `YYSCC_P05_STATIC_ARCHITECTURE_FINAL_v1.0.0.zip`. HARD P00, P01, P02, P03, P04. P04 darf den späteren finalen Release-Audit P12 nicht vorwegnehmen.
