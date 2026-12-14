# P08 – Schemafamilien, Validierungsgrenzen und Versionierung

Alle Datenmodelle verwenden **JSON Schema Draft 2020-12** und `schema_version=1.0.0`. Die abstrakten Ausgabeschichten sind technologie- und anbieterneutral. Schema-Prüfung kontrolliert Form/Enum/Typen; sie beweist **weder** tatsächliche digitale Signaturen, reale Hash-Preimages noch unabhängige PKI-Garantien. Cross-Object-Referenzen und die P04-Gate-Integration benötigen eigene Checks.

| Schema | Verantwortung |
|---|---|
| `evidence-record` | Candidate Source + Byte-/Run-Bindung |
| `trust-policy` | Host-Root, Rollen, Attestation-Verfahren, Freshness |
| `attestation-verification` | Aussteller-/Statement-/Signature-Checks |
| `test-inventory-seal` | genehmigte Required Tests/Oracles und Drift |
| `freshness-revocation-snapshot` | zeitgebundene Trust-/Revocation-Fakten |
| `evidence-qualification` | qualifizierter/verworfener/unklarer Einzelbeleg |
| `reproducibility-bundle` | Inputs/Tools/Command Templates/Nondeterminism |
| `run-event` | versioniertes Einzel-Event |
| `run-history` | lückenlose Event-Kette / unabhängiger Checkpoint |
| `detached-audit-package` | auditierbares Offline-Paket ohne eigene Gate-Autorität |
| `evidence-batch` | Verknüpfung aller Qualifikationsobjekte |

Die Schemafamilien ergänzen P00 und ersetzen kein Upstream-Schema. Hashes sind in dieser Baseline als `sha256:<64 lower-case hex>` kodiert. Cryptographic Algorithm Agility benötigt kontrollierte spätere Registry-Revision mit Negativvektoren; nicht inoffiziell beliebige Verfahren zulassen.
