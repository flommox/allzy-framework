---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---

# P10 – Abnahmeplan

**88 geplante Produkttests**: 11 Anforderungen × 4 positive und 4 negative Szenarien. Sie sind **nicht** gegen eine Checker-Produktimplementierung ausgeführt worden. Synthetische Schemaprüfungen sind separat.

## YYSCC-INT-001 / P10-INT-001
- `TEST-P10-001-P01` (positive): Five canonical verbs accept explicit flags → Accept: Five canonical verbs accept explicit flags
- `TEST-P10-001-P02` (positive): stdout returns one JSON envelope → Accept: stdout returns one JSON envelope
- `TEST-P10-001-P03` (positive): validate marks gate NOT_EVALUATED → Accept: validate marks gate NOT_EVALUATED
- `TEST-P10-001-P04` (positive): invalid usage produces exit4 → Accept: invalid usage produces exit4
- `TEST-P10-001-N01` (negative): unknown verb exits zero → Reject/block: unknown verb exits zero
- `TEST-P10-001-N02` (negative): stdout mixes logs and JSON → Reject/block: stdout mixes logs and JSON
- `TEST-P10-001-N03` (negative): invalid source path is silently accepted → Reject/block: invalid source path is silently accepted
- `TEST-P10-001-N04` (negative): diagnostic treated as release pass → Reject/block: diagnostic treated as release pass

## YYSCC-INT-002 / P10-INT-002
- `TEST-P10-002-P01` (positive): P00 report schema preserved → Accept: P00 report schema preserved
- `TEST-P10-002-P02` (positive): projection records source digest → Accept: projection records source digest
- `TEST-P10-002-P03` (positive): version migration records losses → Accept: version migration records losses
- `TEST-P10-002-P04` (positive): unknown optional field disclosed → Accept: unknown optional field disclosed
- `TEST-P10-002-N01` (negative): unknown major silently parsed → Reject/block: unknown major silently parsed
- `TEST-P10-002-N02` (negative): UNKNOWN mapped to PASS → Reject/block: UNKNOWN mapped to PASS
- `TEST-P10-002-N03` (negative): lost baseline hidden → Reject/block: lost baseline hidden
- `TEST-P10-002-N04` (negative): unversioned breaking change → Reject/block: unversioned breaking change

## YYSCC-INT-003 / P10-INT-003
- `TEST-P10-003-P01` (positive): SARIF maps stable rule IDs → Accept: SARIF maps stable rule IDs
- `TEST-P10-003-P02` (positive): unresolved location has no fake line → Accept: unresolved location has no fake line
- `TEST-P10-003-P03` (positive): companion retains gate and evidence → Accept: companion retains gate and evidence
- `TEST-P10-003-P04` (positive): advisory retains note/proof tier → Accept: advisory retains note/proof tier
- `TEST-P10-003-N01` (negative): SARIF alone claims 100 percent → Reject/block: SARIF alone claims 100 percent
- `TEST-P10-003-N02` (negative): bad absolute source URI accepted → Reject/block: bad absolute source URI accepted
- `TEST-P10-003-N03` (negative): SARIF no findings releases blocked run → Reject/block: SARIF no findings releases blocked run
- `TEST-P10-003-N04` (negative): advisory escalated to proven → Reject/block: advisory escalated to proven

## YYSCC-INT-004 / P10-INT-004
- `TEST-P10-004-P01` (positive): JUnit maps verified failed testcase → Accept: JUnit maps verified failed testcase
- `TEST-P10-004-P02` (positive): error for runner unknown → Accept: error for runner unknown
- `TEST-P10-004-P03` (positive): skipped not treated as pass → Accept: skipped not treated as pass
- `TEST-P10-004-P04` (positive): counts equal serialized testcases → Accept: counts equal serialized testcases
- `TEST-P10-004-N01` (negative): JUnit green means P04 PASS → Reject/block: JUnit green means P04 PASS
- `TEST-P10-004-N02` (negative): XML entity reads host file → Reject/block: XML entity reads host file
- `TEST-P10-004-N03` (negative): skipped counted as pass → Reject/block: skipped counted as pass
- `TEST-P10-004-N04` (negative): no companion loss declaration → Reject/block: no companion loss declaration

## YYSCC-INT-005 / P10-INT-005
- `TEST-P10-005-P01` (positive): HTML escapes untrusted strings → Accept: HTML escapes untrusted strings
- `TEST-P10-005-P02` (positive): Markdown is safely rendered → Accept: Markdown is safely rendered
- `TEST-P10-005-P03` (positive): both show baseline and blockers → Accept: both show baseline and blockers
- `TEST-P10-005-P04` (positive): redaction loss explicit → Accept: redaction loss explicit
- `TEST-P10-005-N01` (negative): script in source is executed → Reject/block: script in source is executed
- `TEST-P10-005-N02` (negative): remote markdown image loaded → Reject/block: remote markdown image loaded
- `TEST-P10-005-N03` (negative): blocked result hidden → Reject/block: blocked result hidden
- `TEST-P10-005-N04` (negative): secret written to static view → Reject/block: secret written to static view

## YYSCC-INT-006 / P10-INT-006
- `TEST-P10-006-P01` (positive): P04 release pass produces release exit0 → Accept: P04 release pass produces release exit0
- `TEST-P10-006-P02` (positive): blocked trust gives nonzero → Accept: blocked trust gives nonzero
- `TEST-P10-006-P03` (positive): CI checks code/spec digest → Accept: CI checks code/spec digest
- `TEST-P10-006-P04` (positive): utility success is not release → Accept: utility success is not release
- `TEST-P10-006-N01` (negative): CI trusts utility exit0 → Reject/block: CI trusts utility exit0
- `TEST-P10-006-N02` (negative): CI commit differs from report → Reject/block: CI commit differs from report
- `TEST-P10-006-N03` (negative): runner timeout treated green → Reject/block: runner timeout treated green
- `TEST-P10-006-N04` (negative): CI checks only SARIF count → Reject/block: CI checks only SARIF count

## YYSCC-INT-007 / P10-INT-007
- `TEST-P10-007-P01` (positive): descriptor version negotiated → Accept: descriptor version negotiated
- `TEST-P10-007-P02` (positive): probe narrows capabilities → Accept: probe narrows capabilities
- `TEST-P10-007-P03` (positive): deterministic adapter selection → Accept: deterministic adapter selection
- `TEST-P10-007-P04` (positive): unsupported produces UNKNOWN → Accept: unsupported produces UNKNOWN
- `TEST-P10-007-N01` (negative): plugin claims undeclared ability → Reject/block: plugin claims undeclared ability
- `TEST-P10-007-N02` (negative): trust inferred from brand → Reject/block: trust inferred from brand
- `TEST-P10-007-N03` (negative): network plugin used without opt-in → Reject/block: network plugin used without opt-in
- `TEST-P10-007-N04` (negative): adapter updated without requalifying → Reject/block: adapter updated without requalifying

## YYSCC-INT-008 / P10-INT-008
- `TEST-P10-008-P01` (positive): filesystem-only invocation supported → Accept: filesystem-only invocation supported
- `TEST-P10-008-P02` (positive): stdout local JSON parseable → Accept: stdout local JSON parseable
- `TEST-P10-008-P03` (positive): offline missing capability blocks → Accept: offline missing capability blocks
- `TEST-P10-008-P04` (positive): no required account or DB → Accept: no required account or DB
- `TEST-P10-008-N01` (negative): cloud required for report → Reject/block: cloud required for report
- `TEST-P10-008-N02` (negative): silent remote telemetry → Reject/block: silent remote telemetry
- `TEST-P10-008-N03` (negative): missing runner yields PASS → Reject/block: missing runner yields PASS
- `TEST-P10-008-N04` (negative): local run requires OAuth → Reject/block: local run requires OAuth

## YYSCC-INT-009 / P10-INT-009
- `TEST-P10-009-P01` (positive): transport envelope versioned → Accept: transport envelope versioned
- `TEST-P10-009-P02` (positive): idempotent retry same request → Accept: idempotent retry same request
- `TEST-P10-009-P03` (positive): host auth scope separate → Accept: host auth scope separate
- `TEST-P10-009-P04` (positive): 202 Accepted not PASS → Accept: 202 Accepted not PASS
- `TEST-P10-009-N01` (negative): request body impersonates host → Reject/block: request body impersonates host
- `TEST-P10-009-N02` (negative): key reused with different digest → Reject/block: key reused with different digest
- `TEST-P10-009-N03` (negative): RPC OK means release → Reject/block: RPC OK means release
- `TEST-P10-009-N04` (negative): remote transport silently activates → Reject/block: remote transport silently activates

## YYSCC-INT-010 / P10-INT-010
- `TEST-P10-010-P01` (positive): foreign evidence parsed as untrusted → Accept: foreign evidence parsed as untrusted
- `TEST-P10-010-P02` (positive): qualification delegates P08 → Accept: qualification delegates P08
- `TEST-P10-010-P03` (positive): qualified FAIL stays FAIL → Accept: qualified FAIL stays FAIL
- `TEST-P10-010-P04` (positive): baseline mismatch quarantined → Accept: baseline mismatch quarantined
- `TEST-P10-010-N01` (negative): foreign JSON PASS trusted → Reject/block: foreign JSON PASS trusted
- `TEST-P10-010-N02` (negative): revoked evidence imported green → Reject/block: revoked evidence imported green
- `TEST-P10-010-N03` (negative): JUnit summary used as proof → Reject/block: JUnit summary used as proof
- `TEST-P10-010-N04` (negative): missing subject digest accepted → Reject/block: missing subject digest accepted

## YYSCC-INT-011 / P10-INT-011
- `TEST-P10-011-P01` (positive): manifest closes exact artifact set → Accept: manifest closes exact artifact set
- `TEST-P10-011-P02` (positive): offline viewer verifies all hashes → Accept: offline viewer verifies all hashes
- `TEST-P10-011-P03` (positive): redacted omissions disclosed → Accept: redacted omissions disclosed
- `TEST-P10-011-P04` (positive): expiry and trust-state documented → Accept: expiry and trust-state documented
- `TEST-P10-011-N01` (negative): bundle missing evidence says complete → Reject/block: bundle missing evidence says complete
- `TEST-P10-011-N02` (negative): path traversal in archive → Reject/block: path traversal in archive
- `TEST-P10-011-N03` (negative): hash mismatch ignored → Reject/block: hash mismatch ignored
- `TEST-P10-011-N04` (negative): offline claims perpetual trust → Reject/block: offline claims perpetual trust

## Durchführungsstatus
`product_runtime_tests_executed=0`. Später erforderliche Tests: reale CLI auf Betriebssystemen, SARIF/JUnit-Parser-Interop, HTML-/Markdown-Sanitizer-Fuzzing, CI-Consumer-Gates, Offline-/API-/Plugin-Testmatrix, P08-crypto-/revocation-check und Recheck-Nachweise.
