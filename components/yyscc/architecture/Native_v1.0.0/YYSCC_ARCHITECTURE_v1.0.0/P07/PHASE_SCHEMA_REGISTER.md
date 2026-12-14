---
phase: P07
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: SEMANTIC_CROSS
---

# Schema Register – P07, Draft 2020-12

P07-Schemas beschreiben auf Austausch-/Dokumentationsebene **keine** produktiven Analyzer-Implementierungen. Alle Felder sind lokal, portable JSON-Werte ohne SaaS- oder Datenbankabhängigkeit. Syntaktische Schema-Korrektheit ist **nicht gleich** Cross-Object-Semantik, Beweisvertrauen oder Release-Konformität. Für letztere gelten zusätzliche Prüfregeln im unabhängigen Paketvalidator, P08 und P04.

- `semantic-review-request.schema.json` – semantic-review-request; `$id` unter `example.invalid` ist rein dokumentarischer URI, kein Netzwerkzugriff.

- `normalized-claim.schema.json` – normalized-claim; `$id` unter `example.invalid` ist rein dokumentarischer URI, kein Netzwerkzugriff.

- `conflict-finding.schema.json` – conflict-finding; `$id` unter `example.invalid` ist rein dokumentarischer URI, kein Netzwerkzugriff.

- `cross-interface-pair.schema.json` – cross-interface-pair; `$id` unter `example.invalid` ist rein dokumentarischer URI, kein Netzwerkzugriff.

- `cross-state-invariant.schema.json` – cross-state-invariant; `$id` unter `example.invalid` ist rein dokumentarischer URI, kein Netzwerkzugriff.

- `semantic-adapter.schema.json` – semantic-adapter; `$id` unter `example.invalid` ist rein dokumentarischer URI, kein Netzwerkzugriff.

- `advisory-review.schema.json` – advisory-review; `$id` unter `example.invalid` ist rein dokumentarischer URI, kein Netzwerkzugriff.

- `semantic-assessment.schema.json` – semantic-assessment; `$id` unter `example.invalid` ist rein dokumentarischer URI, kein Netzwerkzugriff.

- `semantic-batch.schema.json` – semantic-batch; `$id` unter `example.invalid` ist rein dokumentarischer URI, kein Netzwerkzugriff.

Alle Beispiel-URLs sind ausdrücklich illustrative, nicht aufzulösende Identitäten. Keine externen Netzwerkaufrufe im Validator.
