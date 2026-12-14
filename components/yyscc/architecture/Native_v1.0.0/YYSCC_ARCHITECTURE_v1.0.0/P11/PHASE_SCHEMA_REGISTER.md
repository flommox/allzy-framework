# P11 – Schemas, synthetische Beispiele und Prüfgrenzen

`REGISTRIES/schema_index.json` ordnet die zwölf P11-Schemafamilien je einem P00 Requirement, P11-Ownervertrag und einem gültigen Beispiel zu. Die 12 positiven Payloads sind **synthetisch**; insbesondere `host_probe_verified`, `signer_crypto_verified`, `issuer_policy_trusted`, `p08_qualification_ref`, `authorization_ref` und `p04_terminal_ref` sind Beispielbehauptungen, keine real verifizierten Host-/Krypto-/Trust-Nachweise. Sie werden ausschließlich auf Form und dokumentierte Semantik getestet.

Für jedes Schema existieren zwei absichtlich **Schema-invalid** Beispiele (`baseline_digest` fehlt, `schema_version` falsch) und drei formal **Schema-valid, semantisch invalid** Beispiele. Der eingebettete Validator prüft 24 Schema- und 36 semantische Negativfälle jeweils auf der erwarteten Schicht. Zusätzlich werden Cross-Object-IDs/Baseline/Policy und eine doppelte Gate-Commit-Falle kontrolliert. Keines dieser Beispiele ist ein produktiver Sandbox-, Netz-, Kernel- oder Credential-Test.

## Versionierungs-/Trust-Hinweise
- JSON Schema Draft 2020-12, `additionalProperties: false`, stabile EN keys und `schema_version = 1.0.0`.
- `record_id`, `run_id`, `baseline_digest`, `policy_digest` sind verpflichtend. Syntaktisch korrekte Hashstrings werden nicht mit echten Sourcebytes verglichen, außer bei Archivinhalten des Dokumentationspakets.
- Ein erfolgreiches `schema.validate()` sagt nichts über Owner-Autorität, tatsächliche Egress-Isolation oder Signaturgültigkeit.
- Umsetzung muss die P02/P04/P08/P10-Formate adaptieren und darf die P11-Schemas nicht als P08-Ersetzung nutzen. P12 prüft interphasige Schemakonflikte.
