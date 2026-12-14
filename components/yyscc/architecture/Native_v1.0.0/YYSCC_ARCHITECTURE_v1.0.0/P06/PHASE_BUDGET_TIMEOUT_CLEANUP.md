# Budget Timeout Cleanup


## Ressourcen- und Zeitbudgets
Ein Run verlangt überprüfbare Grenzen für `wall_clock_ms`, `cpu_time_ms`, `memory_bytes`, `storage_bytes`, `io_bytes`, `processes`, `output_bytes` und `network_bytes`; bei nicht anwendbaren Limits nur nach dokumentierter Policyentscheidung, niemals stilles Unlimited für untrusted Runner. Backend muss mindestens alle tatsächlich verordneten Grenzen umsetzen und Enforcement-Belege ausstellen.

### Exakte Fehlerkategorien
`TIMEOUT`, `OOM`, `CPU_LIMIT`, `IO_LIMIT`, `OUTPUT_LIMIT`, `PROCESS_LIMIT`, `NETWORK_LIMIT`, `RUNNER_DISCONNECT`, `SANDBOX_POLICY`, `CLEANUP_FAILED`, `INPUT_INVALID`, `ORACLE_UNAVAILABLE`, `RUNNER_INTERNAL`. Technische Probleme erzeugen `EXECUTION_ERROR` und P04 Error-Klassifikation; sie sind **nicht** gleich Yang-Vertragsverletzung. Erst wenn bei vollständig funktionierendem Test-Setup ein in der Spec ausdrücklich spezifizierter Timeout/Reject vom System-under-test beobachtet wird, kann die erwartete Negativassertion bestanden sein.

### Kill/Cleanup-Protokoll
Graceful Stop (policy-bounded), forcierte Terminierung des gesamten Gast-Prozessbaums, Netzwerk-/Mount-Entzug, Scratch-Volume Cleanup, Child- und Lease-Reconciliation. Cleanup-Bericht mit `status=CLEAN`, `DIRTY`, `UNKNOWN`, Artefaktliste und Belegen. `DIRTY`/`UNKNOWN` verhindern `ASSERTED_PASS`, auch wenn Oracle-Assertions bestanden. Die Hostcontrol darf keine produktiven Volumes löschen; Cleanup ist auf autorisierte ephemeral Scope-IDs begrenzt.

### Recovery
Controller-Crash oder remote disconnect: niemals alten Run als erfolgreich übernehmen; `RUNNER_DISCONNECT`, Unknown Cleanup und neue sichere Provisionierung. Recovery nach einem gesperrten Baselinewechsel ist nicht derselbe Versuch. P04 steuert Task-DAG-Abbruch/Retry; P06 stellt nur zweifelsfrei gebundene Einzel-Results bereit.
