# P11 – Testabnahme (Architecture Plan)

12 P00 MUSTs × je vier positive und vier negative Szenarien = **96 geplante Produktabnahmen**. **0/96 gegen produktive Checker-Implementierung ausgeführt**. Die separaten synthetischen Fixtureprüfungen sind reine Architektur-/Datenmodelltests.


## YYSCC-SEC-001 — Untrusted Code / Test Isolation (`P11-SEC-001`)

- `TEST-P11-001-P01` **POSITIVE**: admitted sandbox with read-only immutable source and no network. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-001-P02` **POSITIVE**: host probe validates credential isolation and no privileged mounts. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-001-P03` **POSITIVE**: test child process is killed and temporary files cleaned. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-001-P04` **POSITIVE**: container/VM feature missing causes deterministic block. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-001-N01` **NEGATIVE**: test obtains host credentials. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-001-N02` **NEGATIVE**: source input write is permitted. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-001-N03` **NEGATIVE**: egress occurs despite DENY_ALL. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-001-N04` **NEGATIVE**: host probe lied but run was marked PROVISIONED. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.

## YYSCC-SEC-002 — Trust Domains & Control Plane (`P11-SEC-002`)

- `TEST-P11-002-P01` **POSITIVE**: owner-authorized read-only finding path is accepted. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-002-P02` **POSITIVE**: adapter can propose but not commit a gate. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-002-P03` **POSITIVE**: AI string with command is treated as data. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-002-P04` **POSITIVE**: grant expiry and policy digest checked. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-002-N01` **NEGATIVE**: AI advisory triggers shell write. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-002-N02` **NEGATIVE**: plugin claim grants OVERRIDE_GATE. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-002-N03` **NEGATIVE**: untrusted source impersonates Spec Owner. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-002-N04` **NEGATIVE**: missing authorization ref still ALLOWED. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.

## YYSCC-SEC-003 — Secrets, PII & Redaction (`P11-SEC-003`)

- `TEST-P11-003-P01` **POSITIVE**: project-internal local report redacted by policy. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-003-P02` **POSITIVE**: public export only after classification and consent. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-003-P03` **POSITIVE**: redaction produces new digest and source relation. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-003-P04` **POSITIVE**: secret leak leads to export block and owner incident. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-003-N01` **NEGATIVE**: raw token appears in HTML report. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-003-N02` **NEGATIVE**: public report contains private filename/PII. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-003-N03` **NEGATIVE**: secret source digest reused as redacted digest. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-003-N04` **NEGATIVE**: unapproved remote AI receives confidential bytes. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.

## YYSCC-SEC-004 — Minimal Privilege & Read-only Enforcement (`P11-SEC-004`)

- `TEST-P11-004-P01` **POSITIVE**: source read via verified handle root. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-004-P02` **POSITIVE**: output write limited to separate root. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-004-P03` **POSITIVE**: atomic report commit after fsync verifies path. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-004-P04` **POSITIVE**: cross-platform equivalent ACL probe accepted. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-004-N01` **NEGATIVE**: checker mutates source implementation. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-004-N02` **NEGATIVE**: adapter writes policy file. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-004-N03` **NEGATIVE**: symlink swap points out of root. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-004-N04` **NEGATIVE**: hardlink target receives unauthorized write. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.

## YYSCC-SEC-005 — Safe Ingest & Archive Threats (`P11-SEC-005`)

- `TEST-P11-005-P01` **POSITIVE**: bounded small archive accepted. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-005-P02` **POSITIVE**: streaming decompression actual bytes tracked. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-005-P03` **POSITIVE**: canonical normalized paths unique. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-005-P04` **POSITIVE**: archive format denied when cannot safely parse. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-005-N01` **NEGATIVE**: ZIP ../host traversal. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-005-N02` **NEGATIVE**: link or device entry escapes workspace. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-005-N03` **NEGATIVE**: nested ZIP bomb exceeds aggregate budget. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-005-N04` **NEGATIVE**: XML external entity resolves host file. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.

## YYSCC-SEC-006 — Resource Budget & Deterministic Errors (`P11-SEC-006`)

- `TEST-P11-006-P01` **POSITIVE**: finite wall/cpu/memory quotas are applied. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-006-P02` **POSITIVE**: clean success includes child shutdown receipt. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-006-P03` **POSITIVE**: cancel creates block and stable outcome. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-006-P04` **POSITIVE**: crash leaves no false gate claim. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-006-N01` **NEGATIVE**: timeout leaves grandchild alive. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-006-N02` **NEGATIVE**: OOM interpreted as code assertion failure. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-006-N03` **NEGATIVE**: disk-full partial report becomes PASS. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-006-N04` **NEGATIVE**: infinite deadlock without cancellation. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.

## YYSCC-SEC-007 — Network Egress & Explicit Consent (`P11-SEC-007`)

- `TEST-P11-007-P01` **POSITIVE**: local operation remains offline. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-007-P02` **POSITIVE**: targeted consent has bound run and adapter. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-007-P03` **POSITIVE**: redirect endpoint rechecked before connect. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-007-P04` **POSITIVE**: expired opt-in blocks remote adapter. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-007-N01` **NEGATIVE**: silent telemetry sends source data. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-007-N02` **NEGATIVE**: proxy or DNS bypasses host egress deny. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-007-N03` **NEGATIVE**: consent from another run accepted. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-007-N04` **NEGATIVE**: redirect to metadata IP allowed. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.

## YYSCC-SEC-008 — Transport, Artifact & Plugin Integrity (`P11-SEC-008`)

- `TEST-P11-008-P01` **POSITIVE**: artifact bytes match declared digest. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-008-P02` **POSITIVE**: signed issuer validated with trust roots. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-008-P03` **POSITIVE**: adapter update triggers P08 requalification. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-008-P04` **POSITIVE**: report transport retains replay binding. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-008-N01` **NEGATIVE**: hash-only evidence declared fully trusted. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-008-N02` **NEGATIVE**: new plugin binary uses stale evidence. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-008-N03` **NEGATIVE**: wrong signer key accepted. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-008-N04` **NEGATIVE**: unauthenticated remote artifact commits gate. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.

## YYSCC-SEC-009 — Storage Retention & Export (`P11-SEC-009`)

- `TEST-P11-009-P01` **POSITIVE**: local retention policy applies to temp and logs. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-009-P02` **POSITIVE**: redacted export has new digest. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-009-P03` **POSITIVE**: verified purge records backups and copies. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-009-P04` **POSITIVE**: legal hold authorization is auditable. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-009-N01` **NEGATIVE**: confidential report public by default. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-009-N02` **NEGATIVE**: deletion claims done while backup remains. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-009-N03` **NEGATIVE**: remote copy untracked by retention plan. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-009-N04` **NEGATIVE**: missing evidence after purge still claimed reproducible. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.

## YYSCC-SEC-010 — Headless, Accessibility & Compliance Boundaries (`P11-SEC-010`)

- `TEST-P11-010-P01` **POSITIVE**: headless CLI verifies without GUI. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-010-P02` **POSITIVE**: machine errors readable without ANSI. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-010-P03` **POSITIVE**: stable codes survive localization. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-010-P04` **POSITIVE**: optional UI presents accessible controls. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-010-N01` **NEGATIVE**: vendor account required for CLI. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-010-N02` **NEGATIVE**: GUI mandatory to inspect failures. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-010-N03` **NEGATIVE**: color only indicates blocker. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-010-N04` **NEGATIVE**: automatic legal certification claim. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.

## YYSCC-SEC-011 — Secure Update & Schema Migration (`P11-SEC-011`)

- `TEST-P11-011-P01` **POSITIVE**: old format treated read-only where compatible. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-011-P02` **POSITIVE**: version pair with explicit migration map. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-011-P03` **POSITIVE**: rollback preserves original immutable data. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-011-P04` **POSITIVE**: changed trust root demands requalification. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-011-N01` **NEGATIVE**: legacy PASS reused across major update. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-011-N02` **NEGATIVE**: unknown major silently accepted. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-011-N03` **NEGATIVE**: unsigned plugin downgrade allowed. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-011-N04` **NEGATIVE**: migration crash drops original archive. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.

## YYSCC-SEC-012 — Recovery, Replay & Idempotency (`P11-SEC-012`)

- `TEST-P11-012-P01` **POSITIVE**: restart replays terminal P04 record read-only. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-012-P02` **POSITIVE**: two retries use one idempotency key. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-012-P03` **POSITIVE**: checkpoint event hash and lease validated. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-012-P04` **POSITIVE**: crash before commit starts new fenced attempt. Expected `ACCEPT_AS_SECURITY_PRECONDITION_ONLY`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-012-N01` **NEGATIVE**: duplicate P04 gate commit. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-012-N02` **NEGATIVE**: same idempotency key for different request. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-012-N03` **NEGATIVE**: stale lease controls new attempt. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
- `TEST-P11-012-N04` **NEGATIVE**: run resumes with missing checkpoint as PASS. Expected `REJECT_OR_BLOCK_WITH_EXPLICIT_CAUSE`. Evidence: locked input/policy, host observation, reason and owner ref.
