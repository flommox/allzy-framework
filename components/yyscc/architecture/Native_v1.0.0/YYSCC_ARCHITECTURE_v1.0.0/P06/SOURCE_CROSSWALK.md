# P06 – Quellen und Authority Crosswalk

## Kanonische Quellenhierarchie
1. **Nutzerentscheidung aus diesem Chat:** unabhängiges universelles Open-Source-Framework, 100-%-Pflicht-Gate im definierten nachgewiesenen Scope, neutraler KI-Agenten-Handoff, keine ALLZY-/Ownzy-Pflicht, keine autonome Codeänderung.
2. **P00 Freeze:** acht exakt definierte P06-Requirements; P00 Norm, Phasen-Abhängigkeiten und Status-Vertrag.
3. **P02 Contracts:** `verification-profile(method=runtime)`, `yang-obligation`, `contract-registry`, `baseline-lock`.
4. **P03 Traceability:** vollständiges Pflichtinventar, Case-Anwendbarkeit, required capabilities, Test/Code/Evidence-Bindings.
5. **P04 Gate:** Task-Plan, Preflight, `criterion-verdict`, `gate-decision`, Reason-/Error-Taxonomie, niemals nur P06 selbst freigeben.
6. **P01 Portabilität:** keine verpflichtenden proprietären Dienste oder Agenten.
7. **P05 Static:** fertig vorliegender, *nicht* normativ für P06 blockierender Belegrahmen; beide Phasen dürfen parallel sein.

## Welche Quellen sind tatsächlich eingefroren?
- `P00`: `YYSCC_P00_ARCHITECTURE_BASELINE_FINAL_FROZEN_v1.0.0_2026-11-13.zip` — SHA-256 `e4870728abd5979e7eb738ed1808da5b2ab0392a53c2b09a80f79c47542faa78`; ZIP-CRC geprüft; für P06 eingebettet.
- `P01`: `YYSCC_P01_PRODUCT_MASTER_ARCHITECTURE_FINAL_v1.0.0.zip` — SHA-256 `33493c0da42e1e102f93829a1a38409d3f647d14135ed7c18b52f9a9e3e889b0`; ZIP-CRC geprüft; für P06 eingebettet.
- `P02`: `YYSCC_P02_CONTRACT_MODEL_ARCHITECTURE_FINAL_v1.0.0.zip` — SHA-256 `6c7229d07c374c4d290e5bb7059e563585ec6c3dc693f0c30bdfe0e1d0816db0`; ZIP-CRC geprüft; für P06 eingebettet.
- `P03`: `YYSCC_P03_TRACEABILITY_ARCHITECTURE_FINAL_v1.0.0.zip` — SHA-256 `9b448f732eb716fef0e8feb4f629f1958c8112f763fffac8f3702aa9b351fc03`; ZIP-CRC geprüft; für P06 eingebettet.
- `P04`: `YYSCC_P04_GATE_ENGINE_ARCHITECTURE_FINAL_v1.0.0.zip` — SHA-256 `8f7b1bf0a997791de92b0c9882b9eda86d0478f28a6609f5905aef90e40b6a3f`; ZIP-CRC geprüft; für P06 eingebettet.
- `P05`: `YYSCC_P05_STATIC_ARCHITECTURE_FINAL_v1.0.0.zip` — SHA-256 `8948d02af8d2717a57070b10c129741b3670524d2676a6356c829fa52a14e9ca`; ZIP-CRC geprüft; für P06 eingebettet.

## Keine stillen Übernahmen
- P05 `PROVEN` ist kein Runtime-PASS. P06 darf unaufgelöste dynamische Pfade ergänzend testen, aber nicht P05-Heuristiken aufwerten.
- P00/Owner definieren `ARCHITECTURE_FINAL_FROZEN`; diese P06-Prüfung behauptet weder implementierte Sandbox noch produktiven Runner.
- Die Begriffe Auth/Approval/Identity bedeuten **neutrale Authority-Claims**, niemals eine bestimmte Hersteller-Identity.
- Test- und Fixture-Pfade dieses Archivs sind nur Verweise; eine Implementierung muss Content-Digests und Zugriffspfad-Sicherheit P11 berücksichtigen.
- Falls spätere Quellen mit P00–P04 kollidieren, sind sie kein Freibrief, bestehende Eigentümernormen umzuschreiben.

## P06 Evidence-Handoff an P08
P06 produziert ein `runtime-evidence-batch` mit `PENDING_P08`; P08 muss tatsächliche Issuer-Autorität, Host-/Guest-Trennung, reale Artefaktbytes, Attestations-Signaturen, Replay-Angriffe und Freshness prüfen. Das in diesem Paket validierte Beispiel ist **synthetisch** und von vornherein nicht vertrauenswürdig als reales Produktergebnis.
