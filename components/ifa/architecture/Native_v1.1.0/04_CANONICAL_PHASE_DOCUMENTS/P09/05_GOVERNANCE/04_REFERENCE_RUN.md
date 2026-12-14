# Referenzdurchlauf – vollständig synthetisches Szenario

**Keine echte Implementierung und keine wirkliche Testevidenz.** Die Szenariodateien in `03_FIXTURES` enthalten erfundene IDs, simulierte Code-/Testbytes und demonstrieren lediglich die Funktionsverträge.

1. Ein reales Produktprojekt hätte `prj-demo`, approved P05 Package `pkg-demo` mit Unit `unit-01` und aktuellem Source-Snapshot. P06 Gate A und P07 Gate B sind source-gebunden CURRENT. Die Fixture stellt diese Situation nur nach.
2. P09 erzeugt `valid_P09_CODING_WORK_ORDER.json` mit exakt `unit-01`, freigegebenem Docs-/Spec-Digest, allowed path `src/demo.txt`, one required test `test-01`. Der Anwender gibt den modellgerecht formatierten Handoff **extern** an einen Coding-Agenten.
3. P08 nimmt ein Return Candidate auf. P09 fordert `valid_P09_CODE_RETURN.json` und `valid_P09_CHANGED_FILE_MANIFEST.json` an; tatsächliche Bytes aus `sample_implementation.txt` bestätigen den angegebenen SHA-256.
4. Der externer hypothetischer Testreport `valid_P09_EXTERNAL_TEST_EVIDENCE.json` referenziert `sample_external_test_log.txt`; beide sind nur synthetische Fixtures und werden bei der Validatorprobe als Daten verglichen, nicht ausgeführt.
5. `valid_P09_TRACEABILITY_MAP.json` bindet `yang-01 → src/demo.txt → accept-01 → test-01 → evidence-01`. `valid_P09_SEMANTIC_REVIEW.json` dokumentiert eine hypothetische Review.
6. Gate C `valid_P09_GATE_C_REPORT.json` führt C01–C10 und hashbindet die Reportbytes; ein hypothetisches `PASSED` demonstriert Schema-/Semantikregeln. **Keines** dieser Fixture-PASSes ist ein aktueller Beweis, dass ein Projekt außerhalb der Testfixtures korrekt implementiert ist.
7. `valid_P09_WORK_UNIT_APPROVAL.json` referenziert ein positives Gate C und einen berechtigten Approver; `valid_P09_PACKAGE_CLOSURE.json` fordert exakte Unit-Abdeckung plus Package Evidence/Handovers. Für ein reales Package gilt die entsprechende P03-Ledgertransaktion.
8. `valid_P09_PROJECT_INTEGRATION_REPORT.json` zeigt zwei getrennte Zielplattformen (Desktop/Web) mit ihrer jeweiligen Evidenz. Selbst ein positiver projektweiter Bericht gibt maximal `INTEGRATION_VERIFIED_RELEASE_REVIEW_REQUIRED` aus, nicht den Release.
9. Bei Fehler `P09_REPAIR_HANDOFF` → externer Coding-Agent → neuer Return Attempt → alle betroffenen Checks neu. Bei fachlichem Vertragsänderungsbedarf `P09_CHANGE_REQUEST` zurück an den ursprünglichen Scope-Owner und die nötigen vorgelagerten Gates.

## Null-Unit-Beispiel
Ein Governance-Package mit 0 Work Units darf durch eine reale, konkret belegte Package-Governance-Review **ohne** Coding-Handoff abgeschlossen werden. Der getrennte synthetische Validierungsfall `valid_P09_ZERO_UNIT_PACKAGE_CLOSURE.json` demonstriert diesen Sonderfall; eine leere Work-Unit-Liste ohne Review wird im Negativtest abgewiesen.
