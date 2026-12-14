# P11 – Vollständiges Threat Model und Kontrollenregister

## 1. Assets / Angreifer / Trust boundaries
**Assets:** Yin/Yang-Baseline, Contract Registry, Host Policy, Tool-/Adapter-Binaries, Quellcode, Tests, runtime sandbox, Credentials, qualifizierte Evidence, Reportartefakte, Gate-Entscheidungen und Auditprotokolle.

**Angreifer:** manipulierter Repository-/Dependency-Autor; bösartiges Test-Binary; kompromittierter Plugin-Adapter/Provider; manipuliertes AI-Toolresult; fehlerhaftes CI-Setup; fremde lokale Prozessidentität; neugieriger Report-Empfänger; Fehler im Parser/Renderer; Host Crash/Race; kompromittierter oder nicht ausreichend abgesicherter Host.

**Trust-Grenzen:** Source/Repository→Parser; Source→Runner; Test→Host; Plugin→Core; AI Advisory→Operator; Evidence→Gate; Operator→Policy; Report→CI; Export→remote recipient; Local Storage→Backup; Resume→event-store; Update→Toolchain. **Sicherheitsinvarianten über alle Grenzen:** explicit allow + minimal scope + immutable binding + auditable block + no release without P04/P08.

## 2. Threat-to-control Matrix
| ID | Attack / failure | Entry / violated boundary | Mandatory prevention/detection | Blocking consequence | Owner |
|---|---|---|---|---|---|
| T11-01 | Test extrahiert Host-Credentials | runner→host | secret-free namespace, no shared home, mount probe | `SANDBOX_UNAVAILABLE`/`SECURITY_POLICY` | P11/P06 |
| T11-02 | Source-Kommentar befiehlt Shell-Write | source→AI/control | data-only prompt boundary, no elevated tool | advisory rejected | P11/P07 |
| T11-03 | Plugin meldet erfundenes PASS | adapter→P04 | P08 qualification, capability binding, evidence verification | `EVIDENCE_INVALID` | P11/P08 |
| T11-04 | ZIP Traversal / Link-Swap | archive→filesystem | canonical/handle-bound paths + no-follow | `INPUT_REJECTED` | P11 |
| T11-05 | ZIP bomb / parser OOM | archive→parser | streaming decompression + cumulative budgets | `INPUT_LIMIT`/`ERROR` | P11 |
| T11-06 | XXE, XML entity amplification | JUnit/XML→parser | DTD/entities disabled, size limits | `INVALID_XML` | P11/P10 |
| T11-07 | XSS via Report | source→renderer | HTML escape / CSP / no remote assets | `EXPORT_REJECTED` | P11/P10 |
| T11-08 | Secret in Log/Handoff | runtime→export | classification/redaction/output quarantine | `PRIVACY_BLOCKED` | P11/P08/P09 |
| T11-09 | Remote Telemetry ohne Consent | plugin→network | host egress deny + audited allowlist | `EGRESS_DENIED` | P11 |
| T11-10 | Consent-Redirect zu Internal IP | network→host | DNS/IP/redirect recheck, SSRF deny | `EGRESS_DENIED` | P11 |
| T11-11 | Falsches Signature/Trust root | artifact→verifier | crypto verify+P08 trust policy | `UNQUALIFIED_ISSUER` | P11/P08 |
| T11-12 | alter PASS nach Tool-Update | update→gate | hash/version lock, new full verify | `INTEGRITY_DRIFT` | P11/P04/P08 |
| T11-13 | Timeout mit laufendem Kind | runner→lifecycle | process group teardown+bounded cleanup | `CLEANUP_FAILED` | P11/P06 |
| T11-14 | Race beim Report-Commit | output→source | output ACL, handle-root, atomic commit | `PATH_SCOPE_VIOLATION` | P11/P10 |
| T11-15 | verlorene Evidence nach Löschung | retention→audit | purge trace + downgrade historical trust | `EVIDENCE_MISSING` | P11/P08 |
| T11-16 | Double Gate nach Resume | recovery→P04 | idempotency key + fencing + commit receipts | `IDEMPOTENCY_CONFLICT` | P11/P04 |
| T11-17 | CI interpretiert Utility Exit0 als PASS | CLI→CI | command_kind/verified-gate-binding | `CI_GATE_BLOCKED` | P11/P10 |
| T11-18 | User ohne GUI kann Fehler nicht lesen | UI→user | headless accessible CLI/json, message codes | `ACCESSIBILITY_GAP` | P11/P10 |
| T11-19 | Toolchain Substitute ohne Audit | supply chain→runner | pinned digest + version + trust probe | `INTEGRITY_DRIFT` | P11/P08 |
| T11-20 | Host garantiert Sandbox nur per Flag | host→runner | active host capability probe; fail closed | `UNSUPPORTED_CAPABILITY` | P11 |

## 3. Residual risks / Unprovability
Kein einzelner Prozess kann sich selbst unabhängig gegen einen bösartigen Kernel, kompromittierten Hypervisor oder manipulierenden Administrator beweisen. Host-Isolation ist nicht absolut; Mitigation erfordert getrennte Trust-Roots, optionale externe Attestation und Restrisiko-Dokumentation. Nichtdeterministische Races, DoS und Side-Channels werden reduziert, nicht als mathematisch ausgeschlossen behauptet. Ein Prüf-PASS ist immer an den exakt spezifizierten Scope der gültigen Normen und Trust-Policies gebunden.

## 4. Threat-assessment workflow
Dokumentierter Security-Review-Loop: threat discovery → owner mapping → exploit preconditions → mitigation contract → negative test case → evidence qualification → risk acceptance by authorized owner → full P04 recheck. Eine Risikofreigabe ersetzt nicht Yin/Yang-MUST-Kriterien und darf P04 strict nicht umgehen. Abweichungen gehen als versioniertes P09-Triage-/P12-Audit-Issue an den Owner.
