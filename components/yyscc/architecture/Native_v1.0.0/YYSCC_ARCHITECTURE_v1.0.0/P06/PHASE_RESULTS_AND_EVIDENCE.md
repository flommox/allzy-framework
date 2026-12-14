# Results And Evidence


## Beobachtung → Assertion → Candidate Result
Drei Ebenen bleiben getrennt: (1) **Observation**: stdout/stderr/exit/signal/trace/measurement; (2) **Oracle Evaluation**: vollständig strukturierte, revisionierte Assertions auf vertrauenswürdig erfasste Beobachtungen; (3) **Runtime Candidate**: Contract-/Criterion-bezogenes Ergebnis, das P08 erst qualifizieren muss. Testergebnisse dürfen P03-Pflichtinventar nicht ändern. Die allgemeine P04-Freigabe erfolgt ausschließlich nach dem vollen Aggregationsverfahren.

### Statusabbildung
- `ASSERTED_PASS`: vorgeschriebene Assertions erfüllt, gültige Test- und Baseline-Tupel, alle Side-Effects bereinigt, kein ungelöstes Laufzeitproblem; nur Kandidat.
- `ASSERTED_FAIL`: mindestens ein geforderter Oracle-Predicate nachweislich verletzt, technisch belastbare Beobachtung; P08 muss den Nachweis noch prüfen.
- `INCONCLUSIVE`: Oracle nicht vollständig beobachtet, Stör-/Flaky-Bedingung außerhalb gültiger Aussagegrenze, unverifiziertes Test-Setup.
- `NOT_RUN`: Planpunkt ausgesetzt oder Preflight blockiert.
- `EXECUTION_ERROR`: Sandbox-/Timeout-/OOM-/Runner-/I/O-/Cleanup-Ausfall; kein Vertragsschluss.

Mapping zur P04 Criterion-Klassifikation: `ASSERTED_PASS` → `PASS` **nur nach P08 Qualification und P03-Methoden-/Coverage-Gate**; `ASSERTED_FAIL` → `FAIL` nach zuverlässiger Evidenz; `INCONCLUSIVE` → `UNKNOWN`; `NOT_RUN` → `NOT_RUN`; `EXECUTION_ERROR` → `ERROR`. P06 sendet keinen finalen Release-PASS.

### Ergebnis- und Assertion-Felder
`run_id`, `attempt_id`, `task_id`, `test_id`, `contract_id`, `contract_revision`, `criterion_id`, `verification_id`, `baseline`, `oracle_ref`, `expected/observed`, `assertion_results`, `observation_digest`, `environment_ref`, `execution_ref`, `cleanup_state`, `trust_state=UNQUALIFIED`, `synthetic_example`. Ein Resultat ohne nachweisbare Assertions darf nicht `ASSERTED_PASS` sein, auch wenn `exit_code=0`.

### Rohdaten / Begrenzung
Nicht vertrauenswürdiges stdout/stderr darf nicht als Steuerbefehl oder zusätzliche Contract-Quelle verarbeitet werden. Beweissicheres Referenzieren erfordert Hash, Längen-, Encoding- und Truncation-Status; abgeschnittene kritische Daten → `INCONCLUSIVE`. Fake-/synthetische Payloads sind keine realen Tests. P08 entscheidet Authentizität, Chain-of-Custody, Issuer-Trust und Archivierung.

### Beispiel
Yang fordert `invalid_token` → `E_UNAUTHORIZED` ohne Zustandsmutation. Der Negativtest prüft Status/Body **und** unveränderten Nutzerstatus, nicht nur Exit 1. Echte Belege enthalten einen Guest-kontrollierten Input und mehrere Host-evaluierte Assertions; wenn der Testprozess abstürzt bevor die Assertions evaluiert sind, lautet Outcome `EXECUTION_ERROR`.
