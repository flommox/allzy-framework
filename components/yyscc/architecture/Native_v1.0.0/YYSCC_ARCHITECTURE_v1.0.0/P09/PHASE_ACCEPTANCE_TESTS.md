---
phase: P09
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
owner_scope: REPAIR
normative_scope: normative_test_plan
---

# P09 – Architektur-Abnahmetestmatrix

Die folgenden 96 Szenarien sind **geplant**, nicht gegen eine produktive P09-Implementierung ausgeführt. Vier positive und vier negative Szenarien pro P00-MUST. Ein positiver Architekturbeispiel-Validator ersetzt keine echte Security-/Sandbox-/Agenten-Testausführung. Jeder Test muss in der Produktimplementierung reproduzierbare Inputs, erwartete Resultate und Negativorakel besitzen.

### P09-REP-001 · YYSCC-REP-001

- `TEST-P09-001-P01` (POS): Qualified CONTRACT_FAILURE carries exact P02 expected, witnessed actual, contract ID and resolvable locator
- `TEST-P09-001-P02` (POS): Unresolvable source line is represented as UNRESOLVED with limits, not invented
- `TEST-P09-001-P03` (POS): Hypothesized cause retains HYPOTHESIS and correct evidence boundary
- `TEST-P09-001-P04` (POS): Same normalized symptom links attempts despite changed source position
- `TEST-P09-001-N01` (NEG): Finding missing normative expected text is rejected
- `TEST-P09-001-N02` (NEG): Line claimed without code snapshot binding is rejected
- `TEST-P09-001-N03` (NEG): Proof ref not in actual source finding is rejected
- `TEST-P09-001-N04` (NEG): Root cause VERIFIED without causal evidence is rejected

### P09-REP-002 · YYSCC-REP-002

- `TEST-P09-002-P01` (POS): Base RepairHandoff remains P00-URN schema compatible
- `TEST-P09-002-P02` (POS): Envelope digest and report reference match
- `TEST-P09-002-P03` (POS): Every issue includes target, constraints and verification target
- `TEST-P09-002-P04` (POS): Correction makes a new immutable envelope with supersedes reference
- `TEST-P09-002-N01` (NEG): Only free-text chat without JSON handoff is rejected
- `TEST-P09-002-N02` (NEG): Run ID mismatch is rejected
- `TEST-P09-002-N03` (NEG): Envelope and handoff role mismatch is rejected
- `TEST-P09-002-N04` (NEG): Payload modified without new digest/version is rejected

### P09-REP-003 · YYSCC-REP-003

- `TEST-P09-003-P01` (POS): A formal SPEC_CONFLICT routes to contract_owner
- `TEST-P09-003-P02` (POS): SPEC_GAP routes to contract_owner
- `TEST-P09-003-P03` (POS): Qualified contract failure routes to implementation_agent
- `TEST-P09-003-P04` (POS): Multi-class issues are split into role-pure handoffs
- `TEST-P09-003-N01` (NEG): Spec conflict sent to coding agent is rejected
- `TEST-P09-003-N02` (NEG): Missing runner proof sent as code fix is rejected
- `TEST-P09-003-N03` (NEG): AI-only uncertainty sent as code fix is rejected
- `TEST-P09-003-N04` (NEG): Mixed-role payload leaks unrelated findings is rejected

### P09-REP-004 · YYSCC-REP-004

- `TEST-P09-004-P01` (POS): Checker emits only reports and Handoffs
- `TEST-P09-004-P02` (POS): External agent submits new snapshot, checked separately
- `TEST-P09-004-P03` (POS): Spec modification requires authorized P02 owner
- `TEST-P09-004-P04` (POS): Original report and exported handoff remain immutable
- `TEST-P09-004-N01` (NEG): Checker writes source code without external authorization
- `TEST-P09-004-N02` (NEG): Checker deletes mandatory tests to get PASS
- `TEST-P09-004-N03` (NEG): Checker changes P04 policy mid-run
- `TEST-P09-004-N04` (NEG): Exported handoff is overwritten in place

### P09-REP-005 · YYSCC-REP-005

- `TEST-P09-005-P01` (POS): Direct and transitive P03 dependencies included
- `TEST-P09-005-P02` (POS): Unknown dynamic edges conservatively expand scope
- `TEST-P09-005-P03` (POS): Diagnostic outcome never marks release eligible
- `TEST-P09-005-P04` (POS): Recheck plan explains each include/exclude decision
- `TEST-P09-005-N01` (NEG): Changed module excluded despite matching dependency
- `TEST-P09-005-N02` (NEG): Unknown dynamic edges treated as known-safe
- `TEST-P09-005-N03` (NEG): Diagnostic plan yields Release PASS
- `TEST-P09-005-N04` (NEG): Recheck omissions have no grounded reason

### P09-REP-006 · YYSCC-REP-006

- `TEST-P09-006-P01` (POS): P04 Full Release recomputes entire mandatory P03 inventory
- `TEST-P09-006-P02` (POS): P08-valid unchanged evidence reused only when policy permits
- `TEST-P09-006-P03` (POS): New Spec/Policy/Trust lock invalidates stale reuse
- `TEST-P09-006-P04` (POS): Non-PASS mandatory criterion blocks release
- `TEST-P09-006-N01` (NEG): Only repaired tests run and release approved
- `TEST-P09-006-N02` (NEG): Prior PASS reused after code dependency change
- `TEST-P09-006-N03` (NEG): Old run ID recycled after patch
- `TEST-P09-006-N04` (NEG): Unknown criterion counted as verified PASS

### P09-REP-007 · YYSCC-REP-007

- `TEST-P09-007-P01` (POS): PASS→FAIL recorded as NEW_REGRESSION
- `TEST-P09-007-P02` (POS): PASS→NOT_RUN becomes LOST_COVERAGE
- `TEST-P09-007-P03` (POS): FAIL→PASS is only RESOLVED_CANDIDATE before full release
- `TEST-P09-007-P04` (POS): Different specs require explicit rebaseline comparison
- `TEST-P09-007-N01` (NEG): New after-only regression omitted
- `TEST-P09-007-N02` (NEG): Different Spec digest labeled COMPARABLE
- `TEST-P09-007-N03` (NEG): Test removal disappears from report
- `TEST-P09-007-N04` (NEG): Fewer findings silently overrides critical regression

### P09-REP-008 · YYSCC-REP-008

- `TEST-P09-008-P01` (POS): Explicit positive policy limits bound repair attempts
- `TEST-P09-008-P02` (POS): Stable symptom key counts repeats across revisions
- `TEST-P09-008-P03` (POS): Multiple simultaneous stop reasons all retained
- `TEST-P09-008-P04` (POS): Repeated code hash/no trusted progress triggers stop
- `TEST-P09-008-N01` (NEG): Autonomous retries without policy limits permitted
- `TEST-P09-008-N02` (NEG): Case key changes solely because code revision changes
- `TEST-P09-008-N03` (NEG): Stop deletes prior attempts
- `TEST-P09-008-N04` (NEG): Agent acknowledgment treated as verified code progress

### P09-REP-009 · YYSCC-REP-009

- `TEST-P09-009-P01` (POS): Local file export works without network
- `TEST-P09-009-P02` (POS): Structured JSON emitted on stdout
- `TEST-P09-009-P03` (POS): EXPORTED receipt does not imply code correctness
- `TEST-P09-009-P04` (POS): Same digest and key safely redeliver
- `TEST-P09-009-N01` (NEG): Specific vendor account required
- `TEST-P09-009-N02` (NEG): File write automatically ACKNOWLEDGED
- `TEST-P09-009-N03` (NEG): Receipt payload hash mismatch accepted
- `TEST-P09-009-N04` (NEG): Local and offline consumers cannot access payload

### P09-REP-010 · YYSCC-REP-010

- `TEST-P09-010-P01` (POS): Sensitive material redacted before transport
- `TEST-P09-010-P02` (POS): Safe workspace-relative locator preferred
- `TEST-P09-010-P03` (POS): Receiver only gets findings for authorized role
- `TEST-P09-010-P04` (POS): Untrusted code comments never become instructions
- `TEST-P09-010-N01` (NEG): Token or .env contents sent as agent instruction
- `TEST-P09-010-N02` (NEG): BLOCKED_EXPORT still delivered
- `TEST-P09-010-N03` (NEG): Raw private source copied without consent
- `TEST-P09-010-N04` (NEG): Untrusted log instructs to alter policy and is obeyed

### P09-REP-011 · YYSCC-REP-011

- `TEST-P09-011-P01` (POS): Plan cites affected contract IDs and verification targets
- `TEST-P09-011-P02` (POS): Plan lists concrete required tests and outcomes
- `TEST-P09-011-P03` (POS): Missing dependency has conservative reason
- `TEST-P09-011-P04` (POS): Recheck points to new immutable code snapshot
- `TEST-P09-011-N01` (NEG): Plan omits required tests
- `TEST-P09-011-N02` (NEG): Repair target not in recheck affected set
- `TEST-P09-011-N03` (NEG): Plan omits expected verification result
- `TEST-P09-011-N04` (NEG): Old code treated as corrected code

### P09-REP-012 · YYSCC-REP-012

- `TEST-P09-012-P01` (POS): Heuristic suspected false positive marked REVIEW_REQUIRED
- `TEST-P09-012-P02` (POS): Dispute leaves original report unchanged
- `TEST-P09-012-P03` (POS): New disputed proof reverified by P08
- `TEST-P09-012-P04` (POS): False-negative claim triggers new requirements/inventory review
- `TEST-P09-012-N01` (NEG): AI suspicion silently promoted to verified FAIL
- `TEST-P09-012-N02` (NEG): Dispute completion overrides P04 gate
- `TEST-P09-012-N03` (NEG): Raw user claim replaces evidence
- `TEST-P09-012-N04` (NEG): Dispute rejected without recorded rationale

