# P11 – Normative Contract Register

Dies ist der Index. Die vollständige Ausführungssemantik, Failure Modes, Trust Grenzen und Negative-Tests sind in den zwölf eigenständigen Owner-Dokumenten normativ. Kein schema-valides Datenobjekt ist ohne semantische und P08-Vertrauensprüfung als reale Sicherheitsgarantie qualifiziert.

## P11-SEC-001 — Untrusted Code / Test Isolation
- **P00 source:** `YYSCC-SEC-001` (`MUST`): Untrusted Code/Tests sind Sicherheitsgrenze.
- **P00 acceptance:** Sandbox standardmäßig read-only und egress-deny.
- **P00 negative:** Tests lesen Host-Credentials.
- **Normative owner:** `PHASE_SANDBOX_AND_UNTRUSTED_EXECUTION.md`. **Exchange contract:** `SCHEMAS/sandbox-lease.schema.json`.
- **Required decision:** Positive security prerequisites must be observable and policy-bound; negative hostile cases must fail closed, must not rewrite implementation or spec, and must never create P04 release PASS.
- **Acceptance:** `TEST-P11-001-P01`…`P04` and `TEST-P11-001-N01`…`N04` (planned).

## P11-SEC-002 — Trust Domains & Control Plane
- **P00 source:** `YYSCC-SEC-002` (`MUST`): Separate Trust-Domains für Contracts, Plugins, AI.
- **P00 acceptance:** Trust-Policy auswertbar.
- **P00 negative:** Prompt Injection autorisiert Shell-Write.
- **Normative owner:** `PHASE_TRUST_DOMAINS_AND_PROMPT_INJECTION.md`. **Exchange contract:** `SCHEMAS/boundary-grant.schema.json`.
- **Required decision:** Positive security prerequisites must be observable and policy-bound; negative hostile cases must fail closed, must not rewrite implementation or spec, and must never create P04 release PASS.
- **Acceptance:** `TEST-P11-002-P01`…`P04` and `TEST-P11-002-N01`…`N04` (planned).

## P11-SEC-003 — Secrets, PII & Redaction
- **P00 source:** `YYSCC-SEC-003` (`MUST`): Secrets und PII redigieren.
- **P00 acceptance:** Statische/Runtime Reports ohne auth/private data.
- **P00 negative:** Token erscheint im HTML-Export.
- **Normative owner:** `PHASE_DATA_CLASSIFICATION_AND_REDACTION.md`. **Exchange contract:** `SCHEMAS/disclosure-review.schema.json`.
- **Required decision:** Positive security prerequisites must be observable and policy-bound; negative hostile cases must fail closed, must not rewrite implementation or spec, and must never create P04 release PASS.
- **Acceptance:** `TEST-P11-003-P01`…`P04` and `TEST-P11-003-N01`…`N04` (planned).

## P11-SEC-004 — Minimal Privilege & Read-only Enforcement
- **P00 source:** `YYSCC-SEC-004` (`MUST`): Minimalberechtigungen und kein selbstständiger Schreibzugriff.
- **P00 acceptance:** File ACL und Runner Grants gesondert.
- **P00 negative:** Validator überschreibt Implementierungsdatei.
- **Normative owner:** `PHASE_LEAST_PRIVILEGE_AND_FILESYSTEM.md`. **Exchange contract:** `SCHEMAS/file-lease.schema.json`.
- **Required decision:** Positive security prerequisites must be observable and policy-bound; negative hostile cases must fail closed, must not rewrite implementation or spec, and must never create P04 release PASS.
- **Acceptance:** `TEST-P11-004-P01`…`P04` and `TEST-P11-004-N01`…`N04` (planned).

## P11-SEC-005 — Safe Ingest & Archive Threats
- **P00 source:** `YYSCC-SEC-005` (`MUST`): Symlink/Path Traversal/ZIP-Bomb Schutz.
- **P00 acceptance:** Kanonsierung und Byte/Depth Limits vor Parsing.
- **P00 negative:** Archive lädt außerhalb Workspace.
- **Normative owner:** `PHASE_SAFE_ARCHIVE_AND_INPUT_PARSING.md`. **Exchange contract:** `SCHEMAS/archive-preflight.schema.json`.
- **Required decision:** Positive security prerequisites must be observable and policy-bound; negative hostile cases must fail closed, must not rewrite implementation or spec, and must never create P04 release PASS.
- **Acceptance:** `TEST-P11-005-P01`…`P04` and `TEST-P11-005-N01`…`N04` (planned).

## P11-SEC-006 — Resource Budget & Deterministic Errors
- **P00 source:** `YYSCC-SEC-006` (`MUST`): Deterministisches Limit-/Errorhandling.
- **P00 acceptance:** Timeout/OOM/Bad Input in gebundene Ergebnisse.
- **P00 negative:** Deadlock lässt Prozess ewig laufen.
- **Normative owner:** `PHASE_RESOURCE_LIMITS_AND_LIFECYCLE.md`. **Exchange contract:** `SCHEMAS/resource-observation.schema.json`.
- **Required decision:** Positive security prerequisites must be observable and policy-bound; negative hostile cases must fail closed, must not rewrite implementation or spec, and must never create P04 release PASS.
- **Acceptance:** `TEST-P11-006-P01`…`P04` and `TEST-P11-006-N01`…`N04` (planned).

## P11-SEC-007 — Network Egress & Explicit Consent
- **P00 source:** `YYSCC-SEC-007` (`MUST`): Keine unbeabsichtigten Netzwerkzugriffe.
- **P00 acceptance:** Egress-Policy explizit und lokal default off.
- **P00 negative:** Plugin sendet Source remote ohne Zustimmung.
- **Normative owner:** `PHASE_NETWORK_DEFAULT_DENY.md`. **Exchange contract:** `SCHEMAS/network-exception.schema.json`.
- **Required decision:** Positive security prerequisites must be observable and policy-bound; negative hostile cases must fail closed, must not rewrite implementation or spec, and must never create P04 release PASS.
- **Acceptance:** `TEST-P11-007-P01`…`P04` and `TEST-P11-007-N01`…`N04` (planned).

## P11-SEC-008 — Transport, Artifact & Plugin Integrity
- **P00 source:** `YYSCC-SEC-008` (`MUST`): Transport-/Artefaktintegrität.
- **P00 acceptance:** Hashes und optionale Attestation für Adapter.
- **P00 negative:** Unsignierter Plugin-Wechsel ohne Drift.
- **Normative owner:** `PHASE_INTEGRITY_SUPPLY_CHAIN.md`. **Exchange contract:** `SCHEMAS/artifact-qualification-input.schema.json`.
- **Required decision:** Positive security prerequisites must be observable and policy-bound; negative hostile cases must fail closed, must not rewrite implementation or spec, and must never create P04 release PASS.
- **Acceptance:** `TEST-P11-008-P01`…`P04` and `TEST-P11-008-N01`…`N04` (planned).

## P11-SEC-009 — Storage Retention & Export
- **P00 source:** `YYSCC-SEC-009` (`MUST`): Storage/Retention/Delete und Exportgrenzen.
- **P00 acceptance:** Local retention config, purge protocol und Audit.
- **P00 negative:** Vertrauliche Reports dauerhaft öffentlich.
- **Normative owner:** `PHASE_STORAGE_RETENTION_PRIVACY.md`. **Exchange contract:** `SCHEMAS/retention-action.schema.json`.
- **Required decision:** Positive security prerequisites must be observable and policy-bound; negative hostile cases must fail closed, must not rewrite implementation or spec, and must never create P04 release PASS.
- **Acceptance:** `TEST-P11-009-P01`…`P04` and `TEST-P11-009-N01`…`N04` (planned).

## P11-SEC-010 — Headless, Accessibility & Compliance Boundaries
- **P00 source:** `YYSCC-SEC-010` (`MUST`): Compliance/Accessibility ohne plattformfixe UI-Pflicht.
- **P00 acceptance:** CLI vollständig bedienbar, visuelle UI optional.
- **P00 negative:** Pflicht-GUI oder zwingendes Konto.
- **Normative owner:** `PHASE_HEADLESS_COMPLIANCE_ACCESSIBILITY.md`. **Exchange contract:** `SCHEMAS/headless-access.schema.json`.
- **Required decision:** Positive security prerequisites must be observable and policy-bound; negative hostile cases must fail closed, must not rewrite implementation or spec, and must never create P04 release PASS.
- **Acceptance:** `TEST-P11-010-P01`…`P04` and `TEST-P11-010-N01`…`N04` (planned).

## P11-SEC-011 — Secure Update & Schema Migration
- **P00 source:** `YYSCC-SEC-011` (`MUST`): Sichere Update- und Version-Migration.
- **P00 acceptance:** Keine stillschweigende Evidence-Kompatibilität.
- **P00 negative:** alte Schema-Version als neue interpretiert.
- **Normative owner:** `PHASE_SAFE_UPDATES_AND_MIGRATIONS.md`. **Exchange contract:** `SCHEMAS/migration-evaluation.schema.json`.
- **Required decision:** Positive security prerequisites must be observable and policy-bound; negative hostile cases must fail closed, must not rewrite implementation or spec, and must never create P04 release PASS.
- **Acceptance:** `TEST-P11-011-P01`…`P04` and `TEST-P11-011-N01`…`N04` (planned).

## P11-SEC-012 — Recovery, Replay & Idempotency
- **P00 source:** `YYSCC-SEC-012` (`MUST`): Recoverability und Idempotenz.
- **P00 acceptance:** abgebrochener Run kann nachvollziehbar neu gestartet werden.
- **P00 negative:** Doppelte Gate-Freigabe nach Replay.
- **Normative owner:** `PHASE_RECOVERY_IDEMPOTENCE.md`. **Exchange contract:** `SCHEMAS/resume-decision.schema.json`.
- **Required decision:** Positive security prerequisites must be observable and policy-bound; negative hostile cases must fail closed, must not rewrite implementation or spec, and must never create P04 release PASS.
- **Acceptance:** `TEST-P11-012-P01`…`P04` and `TEST-P11-012-N01`…`N04` (planned).
