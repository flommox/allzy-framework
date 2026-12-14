# P07 Governance 03 — vollständiges synthetisches Beispiel

**Dieses Beispiel ist fiktiv.** Die JSON-Fixtures enthalten formale `APPROVED`/`PASSED`-Werte ausschließlich zum Testen von Parsern; kein Benutzer hat diese Dokumente in einer IFA freigegeben.

1. `project-demo` hat einen P05-Plan `package-access`, Revision 1, Work Unit `unit-access` und Primary Scope `slice-permission`.
2. Ein hypothetischer P06-Approval bindet den aktuellen Spec-Snapshot. Die DOCS_TASK-Fixture verweist auf diesen Anspruch, ersetzt aber keinen echten P06 Approval-Record.
3. Ein externer Docs-Agent produziert die in `03_FIXTURES/SYNTHETIC_RETURN/` gezeigten drei Markdown-Dateien. Keine IFA-Textgenerierung.
4. Importer prüft die drei SHA-Hashes, path mapping, Work-Unit-IDs und Source-Referenzen. Coverage-Map verweist auf Test `test-access` und Completion Signal `signal-access`.
5. Nur unter tatsächlicher semantischer Review und aktueller P03-Approval wäre Docs-Freigabe möglich. Unsere synthetische APPROVAL-Datei ist lediglich ein Positivfall für JSON-Schema, keine Aussage über tatsächliche Abnahme.
6. Der spätere Coding-Handoff darf `unit-access` **als einzige** Unit wählen. Der Code-Agent schreibt extern; die IFA führt keinen Build oder Test aus.
7. Eine korrigierte Acceptance-Datei erzeugt neuen Docs-Attempt und erneuten B-Report. Modellwechsel allein ändert die drei Docs nicht.

Negative Gegenbeispiele sind in `03_FIXTURES/INVALID_CASE_REGISTRY.json` aufgeführt und werden beim Dokumentationsaudit explizit negativ getestet.
