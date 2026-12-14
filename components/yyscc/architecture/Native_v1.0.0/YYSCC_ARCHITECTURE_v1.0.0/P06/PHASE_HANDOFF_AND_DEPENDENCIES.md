# Handoff And Dependencies


## Normative Quellen
- P00: P06-Owner-Requirements, Agentenneutralität, Spec-to-Code-Prüffluss, P00 `verification-request`, `evidence-manifest`, `verification-report` und `adapter-descriptor`.
- P01: Unabhängigkeit von Produkten, Backend/Account-/LLM-Zwang, Portabilität.
- P02: `yang-obligation`, `verification-profile(method=runtime)`, `contract-registry`, `baseline-lock`, Normautorität.
- P03: `coverage-plan`, `trace-graph`, Pflicht-Testinventar, Geltung, Capability und Ratio-Verbot unvollständiger Nachweise.
- P04: `preflight-assessment`, `stage-plan`, `criterion-verdict`, `error-classification`, `gate-decision`, Stop/Cancel/Retry.
- P05: bereits existierender **informierender** Vorvertrag; P06 ist normativ nicht von P05 abhängig, da P05/P06/P07 parallel sein dürfen. Runtime-Verfahren schließen die von P05 nachgewiesenen statischen Grenzen, ohne P05-Proofs zu überschreiben.

## Folgephasen
**P07:** Zeit-/Sequenz-/Cross-Contract-Witnesses liefern; echte Runtime-Beobachtungen sind keine Semantik-LLM-Eigenbeweise. **P08:** Candidate Evidence inklusive Host-/Guest-Boundary, Checksums, Trust, Replay, Freshness, Reproduction und Gegenbelege qualifizieren. **P09:** Oracle-genaue Findings und reproduzierbare Recheck-Planung; unverifizierte Repairs nie selbst durchführen. **P10:** Protokolladapter, CLI/CI, SARIF/JUnit/JSON/HTML/Markdown, aber kein P06-eigenes globales UI. **P11:** vollständiges Threat Model, Sandboxing, Secret-/Log-Privacy, Supply Chain, Dependency/Runner Escape und Hardening/Operations. **P12:** alle Real-Run/Trust-Status, P00-Requirements und Cross-Paket-Owner auf 100-%-Architekturvollständigkeit prüfen.

## Weiter-Gate
P07 darf nach P04 parallel starten. Bei sequenzieller Nutzerführung ist P07 der nächste Schritt. P08 darf erst starten, wenn P05/P06/P07 jeweils mit echten eingebetteten Final-ZIPs vorhanden sind. Final-Name P07: `YYSCC_P07_SEMANTIC_CROSS_ARCHITECTURE_FINAL_v1.0.0.zip`. Jede Folgephase muss fehlende oder nur angekündigte Zips als Blocker behandeln. **Keine** historische Referenz erlaubt ein vorzeitiges Runtime-PASS.
