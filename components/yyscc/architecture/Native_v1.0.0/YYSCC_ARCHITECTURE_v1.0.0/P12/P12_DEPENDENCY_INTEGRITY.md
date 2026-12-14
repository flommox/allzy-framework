# P12 – Abhängigkeits-Closure und konkrete Archivbeweise

P12 verlangt laut P00 die vollständige direkte Abhängigkeit P01–P11, plus P00 als Baseline. `P11` enthält im `UPSTREAM_ARCHIVES/` sämtliche Originalvorgänger P00–P10 **einmal als Originalbytes**. Dadurch wird P12 ohne elf weitere redundante Archivkopien transportierbar. Der neue P12-ZIP-Root besitzt P11 in `UPSTREAM/`.

| Phase | Original-ZIP | SHA-256 | Einträge | Manifest-Ausnahmen |
| --- | --- | --- | --- | --- |
| P00 | YYSCC_P00_ARCHITECTURE_BASELINE_FINAL_FROZEN_v1.0.0_2026-11-13.zip | e4870728abd5979e7eb738ed1808da5b2ab0392a53c2b09a80f79c47542faa78 | 44 | 0 |
| P01 | YYSCC_P01_PRODUCT_MASTER_ARCHITECTURE_FINAL_v1.0.0.zip | 33493c0da42e1e102f93829a1a38409d3f647d14135ed7c18b52f9a9e3e889b0 | 22 | 0 |
| P02 | YYSCC_P02_CONTRACT_MODEL_ARCHITECTURE_FINAL_v1.0.0.zip | 6c7229d07c374c4d290e5bb7059e563585ec6c3dc693f0c30bdfe0e1d0816db0 | 51 | 1 |
| P03 | YYSCC_P03_TRACEABILITY_ARCHITECTURE_FINAL_v1.0.0.zip | 9b448f732eb716fef0e8feb4f629f1958c8112f763fffac8f3702aa9b351fc03 | 61 | 1 |
| P04 | YYSCC_P04_GATE_ENGINE_ARCHITECTURE_FINAL_v1.0.0.zip | 8f7b1bf0a997791de92b0c9882b9eda86d0478f28a6609f5905aef90e40b6a3f | 86 | 1 |
| P05 | YYSCC_P05_STATIC_ARCHITECTURE_FINAL_v1.0.0.zip | 8948d02af8d2717a57070b10c129741b3670524d2676a6356c829fa52a14e9ca | 98 | 1 |
| P06 | YYSCC_P06_RUNTIME_ARCHITECTURE_FINAL_v1.0.0.zip | 943c591c75a6322ee72f3b52683bc326f6abff49b0a3ea28e121967cf5954217 | 118 | 1 |
| P07 | YYSCC_P07_SEMANTIC_CROSS_ARCHITECTURE_FINAL_v1.0.0.zip | c42659f784d5e12f53887e9c5d6de47be8cf1044098f82aa098bd0192b2d29ed | 96 | 1 |
| P08 | YYSCC_P08_EVIDENCE_ARCHITECTURE_FINAL_v1.0.0.zip | efaa18b417dbd3297e3a62c575fbf2466a31f909f8f596a8d5689eabbe6c0dd8 | 129 | 0 |
| P09 | YYSCC_P09_REPAIR_ARCHITECTURE_FINAL_v1.0.0.zip | 5ae1bacfa663a52c035099b08d22e23fb4b08b556b98d1a4685c015fdc92712c | 114 | 0 |
| P10 | YYSCC_P10_INTEGRATIONS_ARCHITECTURE_FINAL_v1.0.0.zip | 7286e6441c57870966e32c524b6c82898bb932a5b243c2c98984a17c01f2473d | 123 | 0 |
| P11 | YYSCC_P11_SECURITY_ARCHITECTURE_FINAL_v1.0.0.zip | b4c5c403e71be43532250e5820b726d56f657b4c36c1c5e24668a97d52912e20 | 128 | 0 |

### Prüfalgorithmus
1. Alle 12 Top-Level-Archive byteweise gegen SHA-256 prüfen; gleiches gegen eingebettete Original-Vorgängerbytes.
2. Jedes ZIP mit CRC/ZIP-Lesefunktion vollständig testen, doppelte Dateipfade, absolute Pfade, `..` und Backslashes ablehnen.
3. Alle 1.052 manifestierten Dateien anhand des äußeren Pakets getrennt auf SHA-256 und Länge prüfen; zusätzlich sind genau sechs historisch nicht manifestierte Validierungsberichte durch den Gesamt-ZIP-Hash gebunden.
4. P00-P12-DAG topologisch und ohne Doppelabhängigkeiten prüfen; P12 wartet zwingend auf sämtliche P01–P11.
5. Kein Hash aus einer vorherigen Textmeldung ist allein der Beleg; tatsächliche Archivbytes werden gerechnet und mit dem eingefrorenen Register verglichen.
6. Jedes neue Paket benötigt ein vollständiges Selbstinventar inklusive eigener Auditresultate, soweit nicht technisch durch das Selbsthash-Problem ausgeschlossen.
