# P06 Governance 06 — Requirements-to-Contract-Trace und Acceptance

**12/12 P06 owner requirements:** Die Original-Datensätze sind vollständig bytebasiert aus P00 gespiegelt in `P06_REQUIREMENT_TRACE.json`, zusammen mit den **132** Gesamtanforderungen. Die Original-Owner-Phasen bleiben unverändert; P06 darf nur `IFA-YYA-001` bis `IFA-YYA-012` ausarbeiten. Der Validator prüft dazu ID-Gleichheit und das Vorkommen in den P06-Owner-Verträgen. Die P00-Tests `T-031` bis `T-047` bleiben ihr normativer Bezug.

## Dokumentbesitz
| ID | Normativer P06-Vertrag | Ergänzende Owner-Verträge |
|---|---|---|
| IFA-YYA-001 | Yin/Yang von externem Specification-Agenten schreiben lassen | siehe Frontmatter der zwölf Verträge |
| IFA-YYA-002 | Original-Templates als reale Inhalte bereitstellen | siehe Frontmatter der zwölf Verträge |
| IFA-YYA-003 | Template fehlt: keine Spec-Freigabe | siehe Frontmatter der zwölf Verträge |
| IFA-YYA-004 | Full/Compact/Direct nach Risiko wählen | siehe Frontmatter der zwölf Verträge |
| IFA-YYA-005 | Kein Compact Yang als eigener Dokumenttyp | siehe Frontmatter der zwölf Verträge |
| IFA-YYA-006 | Konfigurierbare Yin-Sprache, Yang Englisch | siehe Frontmatter der zwölf Verträge |
| IFA-YYA-007 | Yin/Yang IDs und Paarbeziehungen validieren | siehe Frontmatter der zwölf Verträge |
| IFA-YYA-008 | Quellen- und Requirement-Abdeckung nachvollziehen | siehe Frontmatter der zwölf Verträge |
| IFA-YYA-009 | Verträge und Modul-Owner auf Konflikte prüfen | siehe Frontmatter der zwölf Verträge |
| IFA-YYA-010 | Functional Core/Imperative Shell und Actions berücksichtigen | siehe Frontmatter der zwölf Verträge |
| IFA-YYA-011 | Semantische Lücken als Review markieren | siehe Frontmatter der zwölf Verträge |
| IFA-YYA-012 | Gate A Revision/Approval/Evidence einfrieren | siehe Frontmatter der zwölf Verträge |
## Acceptance-Katalog
`P06_ACCEPTANCE_SCENARIOS.json` definiert **53** zukünftige fachliche UI-/Validator-/Handoff-Testfälle; Status `DEFINED_NOT_RUN_ON_IFA`. Die Schema-/Semantic-Fixtures in `03_FIXTURES/` werden separat über den mitgelieferten Python-Dokumentationsvalidator ausgeführt. Ein bestandener Fixture-Validator beweist weder reale YAML/Yin/Yang-Semantik noch Runtime- oder KI-Funktion.

## Beweismittel
Original-Archiv- und Template-SHA256 aus `P06_UPSTREAM_ARCHIVES.json`, `P06_TEMPLATE_EVIDENCE.json`, Report-Golden-Case-Hash und jede Prüfmethode im Cross-Audit. Bei Negativtest müssen ungültige Fixturefälle tatsächlich von der zugehörigen Prüfmethode abgelehnt werden, ansonsten Dokumentationsaudit FAIL.
