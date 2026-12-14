# P06 – Schema & Protocol Register

## Drahtformat und Auswertungsregeln
Alle P06-JSON-Objekte sind Beispiele für das neutrale, sprachunabhängige öffentliche Schema. Die Schemas nutzen JSON Schema 2020-12 und sind nur **syntaktisch** abschließend; Cross-Object-Konformität muss zusätzlich semantisch verifiziert werden. `additionalProperties=false` gilt für alle normativen Payloads, damit Sicherheitsparameter nicht still ignoriert werden. Erweitern via versionierte Schemas, nicht unbekannte Felder.

## Schemafamilien
- **`runner-capability`** — Runner capability handshake: Ein deklarierter Capability-Claim ist weder Controller-Autorisierung noch eine reale Sicherheitsgarantie.
- **`isolation-policy`** — Sandbox policy / effective controls: Host/Gast, Egress, Isolationstier, Privilegien, Limits, Cleanup und Autorität vollständig.
- **`runtime-test-definition`** — Contract-bound test definition: Contract/Criterion/Verification/Oracle sind genau versioniert; generated tests bleiben zunächst Proposal.
- **`runtime-test-plan`** — Inventory and scheduling: Pflichtinventar gegen eingeplante Tests, positiv/negativ, Konfliktgruppen und DAG.
- **`runtime-authorization`** — Controller authorization: Keine Ausführung ohne tatsächlich verifizierte Vorbedingungen.
- **`runtime-environment`** — Reproduction profile: OS/Arch/Runner/Build/Dependency/Inputs/Seed/Clock/Locale/Variationsgrenzen.
- **`runtime-execution-record`** — Guest/Host execution record: Exit/Signal/Output/Resources/Error und Cleanup vom Oracle getrennt.
- **`runtime-side-effect-ledger`** — Ephemeral effects and cleanup: Nur isolierte Ressourcen und Hostbestätigung.
- **`runtime-test-result`** — Oracle evaluation candidate: Fünf Candidate-Zustände, kein P04 Release.
- **`runtime-evidence-batch`** — Candidate batch to P08: Vollständig referenzierte Ergebnisse; `integrity_stage=PENDING_P08`, `gate_decision_claim=NONE`.

## Referenzen und ABI
- `schema_version=1.0.0`, `run_id`, `task_id`, `attempt_id`, `test_id` und `baseline` sind exakt gebundene Identitäten; lesbare Strings sind keine Trust-Beweise.
- `baseline` referenziert fünf Digest-Dimensionen `spec/code/policy/tool/environment`, analog zum bereits existierenden P04-/P05-Kontext. Die formale Versionierung von P02 wird nicht überschrieben.
- Bei jeder Schema-Versionserhöhung muss der Caller unbekannte Versionen blockieren, statt sie permissiv zu interpretieren.
- `test_digest` bindet den vollständigen Test und seine Autorität, nicht bloß den Testnamen; `input_fixture_digests` stehen für unveränderliche Artefaktbytes.
- Unbekannte Test-/Runner-/Policy-Kombination bleibt unqualifiziert. Pläne dürfen nie aus der Menge der **vorhandenen** Tests den gesamten Pflichtnenner neu berechnen.
- Das Schema `runtime-test-result` ist ausschließlich **Candidate-Level**. Es ist nicht identisch mit dem finalen P00 `verification-report` oder P04 `gate-decision`.
- Synthetische Beispiele tragen `synthetic_example: true`; dieses Feld ist ausschließlich zur Verhinderung falscher Nachweisclaims in diesem Dokumentationspaket vorhanden und wird in produktiven Integrationen nicht als Beweisklasse akzeptiert.

## Status und Fehlertaxonomie
`ASSERTED_PASS` → P04 `PASS` erst bei P08-Evidence-Qualifizierung und P03-Vollständigkeit; `ASSERTED_FAIL` → P04 `FAIL` nur bei qualifizierter Verletzung; `INCONCLUSIVE` → `UNKNOWN`; `NOT_RUN` → `NOT_RUN`; `EXECUTION_ERROR` → `ERROR`. Ein Laufzeitfehler im Runner wird der P04-Klasse `RUNTIME_ERROR` oder `SECURITY_POLICY` zugeordnet, nicht `CONTRACT_FAILURE`. Nicht alle P06 Candidate-Zustände sind durch einen Testframework-Exitcode unterscheidbar.

## Sicherheit bei optionalen Transportadaptern
Keine extern verpflichtenden Dienste. P10 entscheidet, wie diese neutralen Strukturen später über CLI, Datei, lokale API, CI oder generische Ports übertragen werden. In P06 gibt es keine versteckte Cloud-, Datenbank-, Container- oder IDE-Pflicht.
