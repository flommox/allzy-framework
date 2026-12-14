---
phase: P11
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: normative_architecture_documentation
contract_id: P11-SEC-006
requirement_id: YYSCC-SEC-006
---

# P11-SEC-006 – Resource Budget & Deterministic Errors

**Owner:** P11 / `SECURITY` · **Normative Quelle:** P00 `YYSCC-SEC-006` · **Status:** Architektur spezifiziert, nicht produktiv implementiert.

## Prozess-Lifecycle
Run-Zustände: `NEW -> PRECHECK -> ADMITTED -> RUNNING -> DRAINING -> (COMMITTED | FAILED | CANCELED)`; Recovery ist eigener Pfad, kein rückwirkendes Umschreiben terminaler Ergebnisse. Deadlocks, unendliche Worker, OOM, CPU-/File-/Output-Quota und Wartezeiten müssen eine gebundene, nachvollziehbare Endbedingung besitzen. Die P04-State-Machine bleibt alleinige Gate-Autorität; die P11-Lifecycle-Namen beschreiben Hostoperationen.

## Normative Budgetmatrix
Ein konformes Hostprofil definiert positive, endliche Limits für `wall_ms`, `cpu_ms`, `memory_bytes`, `pids`, `fd_count`, `output_bytes`, `temp_bytes`, `archive_entries`, `nesting_depth`, `network_bytes` (Default 0), `queue_wait_ms` und `cleanup_ms`. Budgetreduktion darf nicht zum stillen Weglassen von Muss-Prüfungen führen. Effektive Budgets werden vor Run-Admission digestgebunden protokolliert. Fehlende Hostunterstützung für erforderliche Limits blockiert den Run oder eine speziell genehmigte, separat ausgewiesene Sandbox-Variante.

## Failure-Semantik
- `TIMEOUT`, `OOM`, `CANCELED`, `DEADLOCK`, `INPUT_LIMIT`, `WORKER_CRASH`, `CLEANUP_FAILED` und `DISK_FULL` sind technische Zustände: `ERROR/BLOCKED`, kein bewiesener Produkt-FAIL allein.
- `ASSERTION_FAILED` ist nur dann ein Produktfehler, wenn ein zulässiges P06-Oracle mit geeigneter P08-Evidenz ihn nachweist.
- Keine automatische Retries, die P04-Commit oder P08-Attestation duplizieren. Retries erhalten neue Attempt-IDs und beziehen sich auf denselben kanonischen Idempotency-Key.
- Beendigungssequenz: Admission stoppen, Prozesse canceln, Child-Tree kill, Streams/Artifacts drainen oder verwerfen, Audit-Event committen, Temp cleanup, finalen Zustand festhalten.

## Scheduling und Fairness
Semaphore und resource locks verhindern parallelen Zugriff auf gemeinsam genutzte Ports/Dateien, testweise Uhr/Cache/DB-Fixtures und report outputs. Queue starvation und priority inversion sind durch Policies und Bound-Retries zu begrenzen, ohne neue globale Serverpflicht. Nichtdeterministische Laufzeiten werden erfasst; bitidentische Reproduktion ist für nichtdeterministische Tests kein pauschales Leistungsversprechen.

## Tests
Erzwungener OOM, Timeout mit Enkelprozess, abgebrochener Run, Disk-full während Manifest-Commit, gecancelte Queue und wiederholte Recovery ohne Duplikat sind verpflichtende Negativfälle. Ein sauber abgeschlossener Run erzeugt prüfbare Operationsevents, ohne behauptete Code-Konformität.


## Owner-/Gate-Grenze
Das Dokument normiert ausschließlich die P11-Betriebs- und Sicherheitsgrenze. P02/P03 definieren Baseline/Abdeckung, P04 entscheidet das Release-Gate, P05/P06 liefern Prüfkandidaten, P07 KI-Advisories, P08 qualifiziert Evidenz, P09 übergibt Reparaturen, P10 stellt Exporte und Integrationsports bereit. Keine P11-Kontrolle darf eine positive Release-Entscheidung allein erzeugen. Unbekannte Hostfähigkeiten bleiben blockierende Unsicherheit.
