---
phase: P11
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: normative_architecture_documentation
contract_id: P11-SEC-012
requirement_id: YYSCC-SEC-012
---

# P11-SEC-012 – Recovery, Replay & Idempotency

**Owner:** P11 / `SECURITY` · **Normative Quelle:** P00 `YYSCC-SEC-012` · **Status:** Architektur spezifiziert, nicht produktiv implementiert.

## Ziel
Ein Run darf nach Crash/Host-Neustart fortgesetzt oder kontrolliert neu gestartet werden, ohne doppelte Gate-Entscheidung, unautorisierte Quellenmutation oder verschwundene Fehler. P04 besitzt den kanonischen Gate-Zustand, P08 die Event-/Evidence-Integrität, P09 die Repair-Retry-Autorität, P11 den Betriebs- und Recovery-Prozess.

## Transactional Workflow
Jeder Versuch hat `run_id`, `attempt_id`, `idempotency_key`, `request_digest`, `baseline_digest`, `policy_digest`, `code_digest`, `runner_digest`, `checkpoint_ref`, `event_chain_head`, `state`, `artifact_commit_refs` und `lease`. Ein Request mit identischem Key und **abweichendem** Digest ist `IDEMPOTENCY_CONFLICT`, nie ein zweiter frei ausführbarer Auftrag.

**Vor Commit:** Staged Artifacts in isoliertem Transaktions-Temp, Checksums, Schemavalidierung, P08-Qualification, vollständige P04-Gate-Vorbedingungen. **Commit:** atomischer Übergang für das authoritative Gate-Record; nur eine autorisierte Terminalentscheidung pro `(run_id, baseline, policy, code)`; Wiederholung gibt das gleiche nachweisbare Record zurück. **Nach Commit:** Reportexport/Delivery sind wiederholbar, müssen aber neue Attempt-IDs/Receipts verwenden, nicht neue Gate-Statements. Event- und Artifact-Provenienz bleibt append-only.

## Recovery-Algorithmus
Beim Neustart werden laufende Leases widerrufen, Kindprozesse und Temp geprüft, event-chain integrity und das letzte commitierte Checkpoint validiert, dann entweder *read-only replay* eines terminalen Ergebnisses oder neuer Attempt mit vollständig gesperrten Eingaben. Bei Drift oder fehlenden Events: `RECOVERY_BLOCKED`, vollständiger frischer Lauf nach autorisiertem Init; niemals den alten PASS übernehmen. Bei unklarem atomarem Commit muss zuerst der authoritative Store geprüft werden, nicht blind erneut unterschrieben.

## Concurrency/Fault Tolerance
Resource locks und leases haben einen klaren Owner, TTL, epoch/fencing token und Cleanup-Receipt. Race zwischen zwei Resume-Prozessen darf nur einen Sieger haben; der andere wird rejected oder liefert den bereits committen Zustand. Host-Kernel-/Filesystem-Durability wird nicht als absolut angenommen; fsync/rename und transaktionale Speicherimplementierung erfordern reale Integrationstests.

## Negativ- und Positivtests
Double submit, Crash nach Evidence-Commit vor Gate-Commit, Replay alter Schlüssel bei neuer Baseline, fehlendes Checkpoint, Timeout ohne Kill, überlappende Worker und stale fencing tokens müssen blockieren. Positiv ist ein deterministischer Wiederanlauf mit gleichem autoritativen Ergebnis und nachvollziehbarem Attempt-Verlauf.


## Owner-/Gate-Grenze
Das Dokument normiert ausschließlich die P11-Betriebs- und Sicherheitsgrenze. P02/P03 definieren Baseline/Abdeckung, P04 entscheidet das Release-Gate, P05/P06 liefern Prüfkandidaten, P07 KI-Advisories, P08 qualifiziert Evidenz, P09 übergibt Reparaturen, P10 stellt Exporte und Integrationsports bereit. Keine P11-Kontrolle darf eine positive Release-Entscheidung allein erzeugen. Unbekannte Hostfähigkeiten bleiben blockierende Unsicherheit.
