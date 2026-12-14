# P12 – Beschluss-, Conflict- und Debt-Register

Die folgende Tabelle ist verbindliche Architekturentscheidungsdokumentation. `P12-DEC-CLI-001` ist im eigenen Dokument vollständig ausgearbeitet; andere Einträge erfinden keine ursprünglich nicht autorisierten Features.

| ID | Thema | Beobachtung | Status | Behandlung |
| --- | --- | --- | --- | --- |
| P12-DEC-CLI-001 | P00/P10 CLI 0-Konflikt | Ambiger Gültigkeitsbereich | RESOLVED_NORMATIVELY | Nur VERIFY_RELEASE-0 kann bei vollständigem P04/P08 Proof eine Freigabe stützen |
| P12-DEC-002 | Historical manifest closure | P02–P07 je 1 unmanifested validation result | ACCEPT_AS_HISTORICAL_QUIRK | Outer SHA-256 fixes bytes, JSON valid, no phase rewrites; new artifacts require full closure |
| P12-DEC-003 | Independent audit meaning | author validators vs second-pass | METHOD_INDEPENDENT | Separate new checker verifies source bytes, schemas and trace without trusting phase PASS reports; organizational external independence not claimed |
| P12-DEC-004 | Scope of 100% | finite MUST denominator | SCOPED_100_PERCENT | 122 IDs and planned tests; does not assert all possible software behavior correct |
| P12-DEC-005 | Documentation vs implementation | phase tests only planned | DOC_ONLY | All runtime, security, crypto and integration tests remain future implementation gates |
| P12-DEC-006 | Source hierarchy | legacy ALLZY task vs current universal scope | CURRENT_PRECEDENCE | Legacy proprietary mandates explicitly excluded by P00 |
| P12-DEC-007 | Nested source packaging | 11 original upstream ZIPs within P11 | BYTE_PRESERVING | P12 embeds P11 once and references P00–P10 originals nested, all hashes cross-checked |
| P12-DEC-008 | Evidence validation | qualified FAIL vs criterion FAIL/PASS | SEPARATE_PROOF_AND_OUTCOME | P08 qualifies evidence independently from P04 code conformance |
| P12-DEC-009 | Negative example semantics | schema-negative vs semantic-negative | TWO_LAYER | Schema-valid semantically hostile fixtures must be rejected by normative semantic rules; not product-level evidence |
| P12-DEC-010 | Non applicable | Owner authorized only | GATED_NA | Unknown applicability or blanket N/A causes BLOCKED |
| P12-DEC-011 | Future normative changes | immutable source archives | VERSIONED_CHANGE | new baseline/lock and cross-audit, no silent replacement of old ZIPs |
| P12-DEC-012 | P10 pycache | manifested bytecode | NON_NORMATIVE_BUILD_BYPRODUCT | P10 built artifact includes pycache, not executable or trusted source; cleanup only in future version |
| P12-DEC-013 | P12 external assessor | no independent external audit performed | DISCLOSED_LIMIT | Not represented as completed; downstream formal certification requires it separately if required |

### Nachweisgrenze
Die historischen Phasendateien sind nicht „nachgebessert“; dies wäre ein nachträglicher Hashbruch. Die P12-Entscheidungen sind als zusätzliche neuere, explizite normative Interpretationsschicht sichtbar. Eine spätere unabhängige Person kann anhand der unveränderten Originalquellen abweichende Interpretation beanstanden; dann wird der Freeze bewusst versioniert neu geöffnet.
