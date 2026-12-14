# P11 – Quellenherkunft, Authority und Scope

**Primary source:** `UPSTREAM_ARCHIVES/YYSCC_P00_ARCHITECTURE_BASELINE_FINAL_FROZEN_v1.0.0_2026-11-13.zip` → `registries/requirements.json` (genau zwölf `YYSCC-SEC-001`–`012`) und `07_SECURITY_OPERATIONS.md`, `08_PHASES_AND_HANDOFF.md`, `09_TEST_AND_ACCEPTANCE.md`. P00 1.0.0 bleibt eingefroren.

**Normative precedent:** P01 Framework independence, P02 locked specs/owner authority, P03 trace and applicability, P04 strict gate, P05 parser/capability/source refs, P06 sandbox and runtime budgets, P07 AI isolation, P08 provenance/redaction/retention/trust, P09 repair retry+regression, P10 CLI/CI/export/plug-in/transport. Nur die phaseneigenen, byteidentischen Final-ZIPs im Paket sind Quellen. Keine alten privaten Produktdokumente gelten als bindende Architektur des universal-Open-Source-Frameworks.

**Source-Conflict Register:** `SC-P11-01` P00 Exit0 release-only vs. P10 utility success. Interpretation als Output-Grenze in `PHASE_CROSS_OWNER_AUDIT.md`, in P12 endgültig autoritativ klären. `SC-P11-02` P00 P11 security scope ist höher priorisiert als optionale host-/adapterweite Convenience Defaults. `SC-P11-03` P08 redaction verändert Bytes und Digest; P11 verbietet Anspruch auf ursprünglichen Integrity-Hash für redigierte Exporte. Keine Änderungen an Vorgängerdateien.

**Evidence:** `PHASE_DEPENDENCIES.json`, Datei-Hashes, Audit-Validator und Package-Manifest. Eine SHA-/CRC-/Schema-Validierung ist ein interner maschineller Check, kein unabhängiger menschlicher Architekturreview oder realer Penetrationstest.
