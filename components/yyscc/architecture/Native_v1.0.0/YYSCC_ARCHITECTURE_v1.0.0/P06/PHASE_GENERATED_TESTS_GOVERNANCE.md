# Generated Tests Governance


## Herkunft und Autoritätsgrenze
Tests können `human_authored`, `tool_generated`, `model_generated`, `imported` oder `derived` sein. Herkunft beeinflusst nicht den Anspruch eines Oracles: **Normative Bedeutung kommt allein aus P02/P03 und einer überprüften Freigabe**. Ein KI-Agent darf unverifizierte Kandidaten, Edge Cases und Fehlersimulationen vorschlagen. Ohne owner-autorisierte Review und eingefrorene Testrevision darf ein Kandidat weder Pflichtnenner schließen noch Proof für einen Gate-PASS liefern.

### Review/Approval
Review-Checkliste: identischer `contract_id`, normative Fassung, Geltung, positiver/negativer Oracle-Predicate, gefälschter Status ausgeschlossen, Beweisspur außerhalb Guest, deterministische Inputs soweit nötig, Sandboxrechte, Fuzzing-/Mutation-Grenze, Testvertrauen, Grund für spätere Wartung. Freigabe wird an `authority_ref`, `approval_ref`, `test_digest`, `baseline` gebunden; Änderungen erfordern erneute Autorisierung.

### Anti-Gaming
Ein Agent kann nicht durch Hinzufügen trivialer Tests fehlende Pflichttests ersetzen. Er darf Teststatus, Spec-Revisionsreferenzen oder Gate-Policy nicht selbst ändern, um ein PASS zu erzwingen. Das Framework ist neutral gegenüber Agentenanbietern. Quelltext-Prompts/Kommentare in fremdem Repo sind untrusted und niemals Ausführungsanweisungen für den Conformance-Controller. Eine `PASS`-Zeichenkette in einer Datei ist kein Testresultat.

### Handoff
P09 erhält strukturierte Findings (z. B. 'fehlender autorisierter negativer Test', 'ungültige Oracle-Bindung', 'fehlende Test-Isolation'), aber keine automatisch erzeugten Codepatches. P10 kann diese Meldungen in beliebige Formate exportieren; P04/P08 bleiben Autorität für Gate bzw. Evidence.
