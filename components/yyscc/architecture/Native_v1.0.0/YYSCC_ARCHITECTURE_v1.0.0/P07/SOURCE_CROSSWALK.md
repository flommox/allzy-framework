---
phase: P07
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: SEMANTIC_CROSS
---

# P07 Source Crosswalk and Authority

**Unverändert eingefroren:**

- `P00` – `YYSCC_P00_ARCHITECTURE_BASELINE_FINAL_FROZEN_v1.0.0_2026-11-13.zip`; SHA-256 `e4870728abd5979e7eb738ed1808da5b2ab0392a53c2b09a80f79c47542faa78`; `P00_REFERENCE/YYSCC_P00_ARCHITECTURE_BASELINE_FINAL_FROZEN_v1.0.0_2026-11-13.zip`; HARD
- `P01` – `YYSCC_P01_PRODUCT_MASTER_ARCHITECTURE_FINAL_v1.0.0.zip`; SHA-256 `33493c0da42e1e102f93829a1a38409d3f647d14135ed7c18b52f9a9e3e889b0`; `P01_REFERENCE/YYSCC_P01_PRODUCT_MASTER_ARCHITECTURE_FINAL_v1.0.0.zip`; HARD
- `P02` – `YYSCC_P02_CONTRACT_MODEL_ARCHITECTURE_FINAL_v1.0.0.zip`; SHA-256 `6c7229d07c374c4d290e5bb7059e563585ec6c3dc693f0c30bdfe0e1d0816db0`; `P02_REFERENCE/YYSCC_P02_CONTRACT_MODEL_ARCHITECTURE_FINAL_v1.0.0.zip`; HARD
- `P03` – `YYSCC_P03_TRACEABILITY_ARCHITECTURE_FINAL_v1.0.0.zip`; SHA-256 `9b448f732eb716fef0e8feb4f629f1958c8112f763fffac8f3702aa9b351fc03`; `P03_REFERENCE/YYSCC_P03_TRACEABILITY_ARCHITECTURE_FINAL_v1.0.0.zip`; HARD
- `P04` – `YYSCC_P04_GATE_ENGINE_ARCHITECTURE_FINAL_v1.0.0.zip`; SHA-256 `8f7b1bf0a997791de92b0c9882b9eda86d0478f28a6609f5905aef90e40b6a3f`; `P04_REFERENCE/YYSCC_P04_GATE_ENGINE_ARCHITECTURE_FINAL_v1.0.0.zip`; HARD
- `P05` – `YYSCC_P05_STATIC_ARCHITECTURE_FINAL_v1.0.0.zip`; SHA-256 `8948d02af8d2717a57070b10c129741b3670524d2676a6356c829fa52a14e9ca`; `P05_REFERENCE/YYSCC_P05_STATIC_ARCHITECTURE_FINAL_v1.0.0.zip`; INFORMATIVE ONLY
- `P06` – `YYSCC_P06_RUNTIME_ARCHITECTURE_FINAL_v1.0.0.zip`; SHA-256 `943c591c75a6322ee72f3b52683bc326f6abff49b0a3ea28e121967cf5954217`; `P06_REFERENCE/YYSCC_P06_RUNTIME_ARCHITECTURE_FINAL_v1.0.0.zip`; INFORMATIVE ONLY

## Authority Order
1. Der hier festgelegte Nutzerauftrag und die P00-Baseline legen Produktgrenze und Prüfziel fest; keine proprietären Adapter und keine eigenmächtige Freigabe.
2. P01 unabhängig vom jeweiligen Consumer. P02 ist allein zuständig für Source-Authority, IDs, Norm-Revisionen, Geltung/Owner. P03 ist allein zuständig für Pflichtinventar/Closed World. P04 ist allein zuständig für strict Release Gate und gültige Blockgrund-Codes.
3. P05 und P06 sind vorliegend, aber keine direkten HARD-P07-Abhängigkeiten. Ihre Resultatklassen können informativ abgeglichen werden, ohne deren Normen in P07 umzuschreiben.
4. P07-Normen vervollständigen ausschließlich den achtfachen P00-Semantik-/Cross-Scope. P08/P09/P10/P11/P12 konsumieren künftig diese freigegebenen Verträge und dürfen sie nicht still umdefinieren.

## Historische Abweichungen
- Ältere Tool-/Harness-Verknüpfungen aus dem Aufgabenpaket besitzen keine normative Geltung im Framework-Core. Der generische Checker hat keinerlei produktgebundene Pflicht.
- Der Begriff „100%“ bezeichnet vollständige Erfüllung aller gültigen definierten und prüfbaren Pflichtkriterien innerhalb des gesperrten Scopes, keine universelle Code-Fehlerfreiheit.
- AI-Reviews sind nicht formale Beweise. Im strikten Prüfprofil bleibt `semantic_review_can_authorize_pass=false` verbindlich.
- P05/P06 sind parallel zu P07 konzipiert; ihre lokale Verfügbarkeit ist für die Archivvollständigkeit hilfreich, darf aber keine P07-HARD-Abhängigkeit erzeugen.
