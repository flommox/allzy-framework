# P05 Source Crosswalk, Source Authority und semantische Verträge

Die Referenzen sind lokale, bytegenau fixierte Quellen, keine Netzwerk-URLs oder beweglichen `latest`-Aliase. Alle früheren P00–P04 FINAL ZIP-Dateien bleiben unverändert. Die P05-Schemas ersetzen keine Vorgänger-Schemas.

| Quelle | SHA-256 | Wichtige konsumierte Elemente |
|---|---|---|
| P00 `YYSCC_P00_ARCHITECTURE_BASELINE_FINAL_FROZEN_v1.0.0_2026-11-13.zip` | `e4870728abd5979e7eb738ed1808da5b2ab0392a53c2b09a80f79c47542faa78` | registries/requirements.json, registries/phases.json, 04_CONTRACT_AND_TRACE.md, 05_VERIFICATION_AND_GATE.md, 06_ADAPTERS_REPORTS_REPAIR.md, schemas/finding.schema.json, schemas/adapter-descriptor.schema.json, schemas/evidence-manifest.schema.json |
| P01 `YYSCC_P01_PRODUCT_MASTER_ARCHITECTURE_FINAL_v1.0.0.zip` | `33493c0da42e1e102f93829a1a38409d3f647d14135ed7c18b52f9a9e3e889b0` | PHASE_BOUNDARIES.md, PHASE_CONTRACTS.md, PHASE_PORTABILITY_AND_GOVERNANCE.md |
| P02 `YYSCC_P02_CONTRACT_MODEL_ARCHITECTURE_FINAL_v1.0.0.zip` | `6c7229d07c374c4d290e5bb7059e563585ec6c3dc693f0c30bdfe0e1d0816db0` | PHASE_DATA_SCHEMAS/verification-profile.schema.json, yang-obligation.schema.json, baseline-lock.schema.json, PHASE_SCHEMA_AND_FORMAT_CONTRACT.md |
| P03 `YYSCC_P03_TRACEABILITY_ARCHITECTURE_FINAL_v1.0.0.zip` | `9b448f732eb716fef0e8feb4f629f1958c8112f763fffac8f3702aa9b351fc03` | PHASE_DATA_SCHEMAS/capability-map.schema.json, coverage-plan.schema.json, PHASE_TRACE_GRAPH.md, PHASE_COVERAGE_ALGEBRA.md |
| P04 `YYSCC_P04_GATE_ENGINE_ARCHITECTURE_FINAL_v1.0.0.zip` | `8f7b1bf0a997791de92b0c9882b9eda86d0478f28a6609f5905aef90e40b6a3f` | PHASE_DATA_SCHEMAS/stage-plan.schema.json, criterion-verdict.schema.json, error-classification.schema.json, PHASE_PREFLIGHT_AND_LOCK.md, PHASE_AGGREGATION_AND_POLICY.md |

## Geklärte Vertragsspannungen
1. P05-Proof-Outcomes `PROVEN/CONTRADICTED/INCONCLUSIVE/UNSUPPORTED/EXECUTION_ERROR` sind interne Analyseresultate; P04 kennt weiterhin `PASS/FAIL/UNKNOWN/NOT_RUN/ERROR/NOT_APPLICABLE` und `PASS/BLOCKED` fürs strikte Gate.
2. P00 `adapter-descriptor` bleibt API-Canonical; P05 `analyzer-capability` ist ein ergänzendes, explizit verlinktes Capability-Objekt. Die Implementierung muss semantische Übereinstimmung prüfen, nicht Felder blind aggregieren.
3. P02 `verification-profile` bestimmt erforderliche Verifikationsmethoden. P05 erfindet keine weiteren verpflichtenden Methoden oder erhöht heuristische Prüfungen zu garantierten Normen.
4. P03 `capability-map` und `coverage-plan` bestimmen den vollständigen Pflichtumfang. Ein Parser kann nur die statischen Teilmethoden belegen.
5. P04 `stage-plan` und `preflight` müssen die P05-Verifier auflösen können. Der P05-Task definiert weder neue Task-Stufen noch ein anderes Release-Gate.
6. P08 qualifiziert tatsächliche Evidence; die P05-Beispiele und `qualifiable_candidate` sind ausdrücklich keine qualifizierten Nachweise und keine Replay-/Runtime-Evidence.
7. P10 besitzt SARIF/JUnit/JSON/HTML/Markdown und CLI, P05 liefert lediglich neutrale statische Assertions und P00-kompatible Findings.
8. Proof-Grade `SOUND` ist immer an Annahmen/Quellraum gebunden. Ein vollständiger Universalbeweis für beliebigen Quellcode wird nicht zugesichert.
9. P05 Pattern-Prüfungen gelten nur für ausdrückliche P02/Yang Normen und dürfen keine Build-Architektur aufzwingen.
10. Findings mit Source-Locations sind nur zu genau demselben Code-Blob und Workspace-Scope gültig. Recheck muss nach Source-Änderung neu auflösen.
11. Alle Beispiel-Payloads enthalten synthetische Behauptungen. Kein echter Code-Snapshot, Compiler oder Test wurde damit validiert.
12. Globale ALLZY-/Ownzy-/herstellerspezifische APIs erscheinen nicht in normativen P05-Inputs, Output- und Runtime-Annahmen.
