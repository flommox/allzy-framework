# P12-DEC-CLI-001 – Normative Auflösung der CLI-Exitcode-Spannung

## Ausgangslage und wörtlich erhaltene Belegstellen
- P00 `06_ADAPTERS_REPORTS_REPAIR.md`, Abschnitt 3: „0 ausschließlich gate_status=PASS“ als v1-Ausgangsvertrag.
- P10 `PHASE_CLI_PROTOCOL.md`, Abschnitt „Gate-/Utility Exit-Tabelle“: erfolgreiche `validate`, `report`, `handoff`, `inspect`-Hilfsoperationen liefern ebenfalls Exitcode 0 mit `gate_status=NOT_EVALUATED`.
- P10 `PHASE_CI_ENFORCEMENT.md`: ein CI-Consumer darf Exitcode 0 nur in Verbindung mit `VERIFY_RELEASE`, `mode=release`, `gate_status=PASS` und gültigem P04-/P08-Beweis als Release-Freigabe behandeln.

## Normativer P12-Beschluss (präzisierender Scope, v1.0.0)
`Exitcode 0 ⇒ gate_status=PASS` **gilt ausschließlich bei als `VERIFY_RELEASE` deklarierten Release-Verify-Aufrufen**. Für ein generisches Utility-Kommando steht 0 nur für einen fehlerfrei abgeschlossenen Hilfsvorgang, der ausdrücklich `gate_status=NOT_EVALUATED`, `eligible_for_release=false` und `command_kind=UTILITY` tragen muss. Die maschinenlesbare strukturierte Antwort, die Original-P04-GateDecision, die fünf Digest-Locks und der Produkt-Commit-Snapshot müssen gemeinsam konsistent sein. Ein bloßer Exitcode, HTML-/JUnit-/SARIF-Report oder CI-Grünstatus ist niemals ein Release-PASS.

### Verbindliche CI-Entscheidungsfunktion
```text
can_release(input) :=
    input.command_kind == "VERIFY_RELEASE"
 && input.mode == "release"
 && input.exit_code == 0
 && input.gate_status == "PASS"
 && input.eligible_for_release == true
 && input.gate_decision_verified == true
 && input.evidence_qualified == true
 && input.baseline_lock_verified == true
 && input.commit_digest_matches == true
 && input.policy_allows_release == true
```
Alle anderen Fälle sind `BLOCK`. Ein diagnostisches Verify oder ein erfolgreicher Hilfsbefehl hat keinen Release-Gate-Status; das Verhalten eines diagnostischen Prozess-Exitcodes ist kein Freigabesignal.

## Versions- und Änderungsstatus
Die eingefrorene P00 wird nicht verändert; dieses explizite P12-Entscheidungsdokument ist eine **normative kontextuelle Präzisierung** der noch undifferenzierten P00-Formulierung innerhalb des an P10 delegierten öffentlichen CLI-Scope. Der konkrete Gegenfall ist im P12-Negativtest `FIN-003-N02` und `FIN-005-N02` enthalten. Die Entscheidung darf künftig nur durch einen versionierten P12+-Normwechsel geändert werden.

## Nicht ableitbar
Diese Entscheidung macht keine extern konfigurierte CI-Pipeline tatsächlich durchsetzungssicher. Ein inkompatibler oder falsch konfigurierter Consumer bleibt externes Deployment-Risiko und muss fail-closed verweigert bzw. als ungesicherte Integration dokumentiert werden.
