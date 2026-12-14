# P08 – Risiko- und Nichtzielregister

## Blockierende Risiken
| Risiko | Erkennung/Begrenzung | Folgephase |
|---|---|---|
| Self-attested Coding-Agent PASS | Trusted issuer/role, separate Root-Boundary | P08/P11 |
| Hashcorrect but malicious author | Hash ≠ Trust; registered root and method limits | P08 |
| Test removed / oracle changed | independent P03 inventory, definition + oracle digests | P08/P03 |
| Replay old signed report on new code | 5-digest baseline lock, run/scope nonce | P08/P04 |
| Key compromised after checkpoint | signed snapshot, revocation check, expiry/UNKNOWN | P08/P11 |
| Fake or untrusted timestamp | trusted clock/checkpoint and max skew | P08/P11 |
| Offline revocation gap | bound as-of window; UNKNOWN after expiry | P08/P10 |
| Event-log rewritten and rehashed | independent signed checkpoint and separate trust root | P08/P11 |
| Source code leak through detached report | refs/ACL/redaction; INCOMPLETE if bytes withheld | P08/P10 |
| Signed but methodologically invalid PASS | P05/P06/P07 method qualification + P03 denominator + P04 gate | P08/P04 |
| Non-replayable flaky test | disclose uncertainty, seeds/fixtures, no fake replay | P08/P06 |
| Inconsistent qualified PASS vs FAIL | explicit evidence conflict, gate block | P08/P04 |
| External verifier falsely advertises sandbox | P06 host-side capability check; do not infer host safety | P06/P11 |

## Nichtziele
- P08 schreibt keinen Code, erstellt keine eigene CI oder IDE und führt keine Runtime-/AST-Prüfung aus.
- P08 definiert keine neuen fachlichen Yin/Yang-Normen, erzwingt kein globales Pattern und bestimmt nicht den P03-Pflichtnenner.
- P08 ist keine universelle CA/PKI, kein Cloud-Signaturservice, kein kommerzieller Keyvault und kein Token-Provider.
- `QUALIFIED` ist niemals `gate_status=PASS`. Die einzige Release-Autorität liegt in P04.
- P08-Beschreibungen und JSON-Schema-Beispiele sind **keine** implementierte Kryptografie, keine erfolgreichen Sandboxtests und keine Sicherheitsevaluation.

## Governance
Open-Source-Lizenz, konkrete Kryptobibliotheken, unterstützte Runner und Plattform-Packages bleiben beim Framework-Repository-Owner und späteren Implementierungsplan. Keine implizite Bindung an ALLZY, OWNZY oder andere Anbieter. P08 darf keine privaten Legacy-Quellen in öffentliche Artefakte übernehmen.
