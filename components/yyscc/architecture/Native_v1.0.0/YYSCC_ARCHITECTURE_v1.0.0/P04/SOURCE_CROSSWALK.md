# P04 Source Crosswalk & Autorität

P04 benutzt ausschließlich die bereits als echte Archive vorliegenden, bytegenau gepinnten P00–P03 Quellen. Die Authority wird nicht durch den Namen, ein `latest`-Alias oder ein Modellurteil erhöht.

| Artefakt | SHA-256 | Genutzte normative Teile |
|---|---|---|
| P00 `YYSCC_P00_ARCHITECTURE_BASELINE_FINAL_FROZEN_v1.0.0_2026-11-13.zip` | `e4870728abd5979e7eb738ed1808da5b2ab0392a53c2b09a80f79c47542faa78` | registries/requirements.json, 05_VERIFICATION_AND_GATE.md, schemas/*, registries/phases.json |
| P01 `YYSCC_P01_PRODUCT_MASTER_ARCHITECTURE_FINAL_v1.0.0.zip` | `33493c0da42e1e102f93829a1a38409d3f647d14135ed7c18b52f9a9e3e889b0` | PHASE_BOUNDARIES.md, PHASE_CONTRACTS.md |
| P02 `YYSCC_P02_CONTRACT_MODEL_ARCHITECTURE_FINAL_v1.0.0.zip` | `6c7229d07c374c4d290e5bb7059e563585ec6c3dc693f0c30bdfe0e1d0816db0` | PHASE_BASELINE_LOCK_AND_CHANGE.md, PHASE_DATA_SCHEMAS/* |
| P03 `YYSCC_P03_TRACEABILITY_ARCHITECTURE_FINAL_v1.0.0.zip` | `9b448f732eb716fef0e8feb4f629f1958c8112f763fffac8f3702aa9b351fc03` | PHASE_COVERAGE_ALGEBRA.md, PHASE_TRACE_GRAPH.md, PHASE_CONTRACTS.md |

## Aufgelöste Grenzfälle
1. P00s `gate_status` hat nur `PASS/BLOCKED`; P04 führt keine dritte Release-Gate-Stufe ein. Laufzustand `CANCELLED` wird auf `BLOCKED` serialisiert.
2. P03 kann `mandatory_coverage=null` liefern; das P00-Report-Schema verlangt eine Zahl. Für Preflight-Blocker ist `0.0` lediglich exportkonforme Fehlersicht mit klarer Limitations-Notiz, niemals mathematisch bestätigte echte Coverage. P10 definiert weitere Exporte.
3. `gate_profile=custom` darf Beratungsresultate liefern, aber nie strict `100% PASS` ausgeben. Waivers erzeugen keine Scheinkonformität.
4. P04 definiert die Bedeutung eines erfolgreichen Evidence-Qualifikationsnachweises; eigentlicher Trust-/Crypto-Vertrag bleibt P08.
5. Ein Schema, das einen PASS-Payload formal akzeptiert, prüft noch nicht dessen semantische Wahrhaftigkeit. Cross-Object-Validierung und echte Evidence sind erforderlich.
6. P04 definiert die externe Gate-Übergabe; P10 entscheidet CLI/CI-Transport und Exitcodes. Externe Durchsetzung wird nie vom Checker behauptet.
7. Der publizierte Framework-Core hat keine Bindung an irgendein proprietäres Produkt oder einen bestimmten Cloud-, Agenten-, Compiler- oder Identitätsprovider.
8. Ein 100-%-Label beschreibt vollständige nachweisbare Vertragsdeckung im fixierten Scope, keine globale mathematische Softwarefehlerfreiheit.
