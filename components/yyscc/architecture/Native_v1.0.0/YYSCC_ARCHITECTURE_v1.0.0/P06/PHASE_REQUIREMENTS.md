# P06 – Requirement Ownership & Acceptance

P00 bindet exakt **acht** Anforderungen an P06. Die folgende Tabelle verweist auf sämtliche Owner-Verträge und ihre maschinenlesbaren Testmatrizen. Anforderungen aus P07–P12 werden **nicht** normativ übernommen.

| P00-ID | P06 Norm | Unterlagen | Pflicht | Architekturtests |
|---|---|---|---|---|
| `YYSCC-RUN-001` | `P06-RUN-001` | `PHASE_TEST_DEFINITIONS_AND_ORACLES.md` · `runtime-test-definition` | MUST | 8 |
| `YYSCC-RUN-002` | `P06-RUN-002` | `PHASE_ISOLATION_AND_TRUST.md` · `isolation-policy` | MUST | 8 |
| `YYSCC-RUN-003` | `P06-RUN-003` | `PHASE_TEST_DEFINITIONS_AND_ORACLES.md` · `runtime-test-plan` | MUST | 8 |
| `YYSCC-RUN-004` | `P06-RUN-004` | `PHASE_RESULTS_AND_EVIDENCE.md` · `runtime-test-result` | MUST | 8 |
| `YYSCC-RUN-005` | `P06-RUN-005` | `PHASE_ENVIRONMENT_REPRODUCIBILITY.md` · `runtime-environment` | MUST | 8 |
| `YYSCC-RUN-006` | `P06-RUN-006` | `PHASE_BUDGET_TIMEOUT_CLEANUP.md` · `runtime-execution-record` | MUST | 8 |
| `YYSCC-RUN-007` | `P06-RUN-007` | `PHASE_CONCURRENCY_AND_SIDE_EFFECTS.md` · `runtime-side-effect-ledger` | MUST | 8 |
| `YYSCC-RUN-008` | `P06-RUN-008` | `PHASE_GENERATED_TESTS_GOVERNANCE.md` · `runtime-test-definition` | MUST | 8 |

## Vollständiger P00-Text

**YYSCC-RUN-001**: Testfall- und Acceptance-Nachweise explizit  
**P00-Abnahme:** Test-ID auf gültige Contract-ID referenziert  
**P00-Negativfall:** Test für falsche Spec-Revision  
**Authority:** USER_AND_P00.

**YYSCC-RUN-002**: Isolierte, autorisierte Testausführung  
**P00-Abnahme:** Sandbox-Rechte, Limits, Egress, Cleanup dokumentiert  
**P00-Negativfall:** Untrusted Tests mit Host-Adminrechten  
**Authority:** USER_AND_P00.

**YYSCC-RUN-003**: Positive und negative Testfälle  
**P00-Abnahme:** Vorgegebene Fehler-/Reject-Pfade nachgewiesen  
**P00-Negativfall:** Nur Happy-Path-Test vorhanden  
**Authority:** USER_AND_P00.

**YYSCC-RUN-004**: Schema-/Contract-Validierung von Testresultaten  
**P00-Abnahme:** Verdict nicht ungeprüft aus Exitcode abgeleitet  
**P00-Negativfall:** 0 Exit ohne korrekte Assertions  
**Authority:** USER_AND_P00.

**YYSCC-RUN-005**: Reproduzierbare Environment-Details  
**P00-Abnahme:** Runner-Version, OS/Arch, Inputs, Seed wenn relevant  
**P00-Negativfall:** Unvollständige Environment-Evidenz als PASS  
**Authority:** USER_AND_P00.

**YYSCC-RUN-006**: Test-Timeouts und Ressourcenüberschreitung  
**P00-Abnahme:** Explizite ERROR und Cleanup  
**P00-Negativfall:** OOM wird als failed Contract interpretiert  
**Authority:** USER_AND_P00.

**YYSCC-RUN-007**: Parallelität und Nebenwirkungen kontrollieren  
**P00-Abnahme:** Race/Isolation und Seiteneffekte definiert  
**P00-Negativfall:** Tests ändern Produktionsdaten  
**Authority:** USER_AND_P00.

**YYSCC-RUN-008**: Generated Tests nicht automatisch autoritativ  
**P00-Abnahme:** Neue Tests erst nach Contract-Review als Evidenz  
**P00-Negativfall:** LLM generierter Test schreibt PASS  
**Authority:** USER_AND_P00.
