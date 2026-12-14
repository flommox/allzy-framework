# P11 – Operations, Observability, Reliability, Incident Response

## Zustands-/SLO-Modell
P11 spezifiziert keine universellen Millisekunden-SLOs, weil Hosts/Runtimes unterschiedlich sind. Der Operator muss **vor Run** finite Resource-Budgets, Ausfallfolgen, Queue-/Run-Lebensdauer, Cleanup-Budget und Storage-Limits dokumentieren. Zu überwachen sind Admission/Reject-Rate nach Grund, Sandbox-Probe-Versagen, vollständige Kill-/Cleanup-Receipt, unerwarteter Egress, Trust-/Evidence-Verfall, Crash/Retry-Raten, Blocking CI-Verletzungen, Eventchain-Fehler und Aufbewahrungs-/Lösch-Backlogs. Telemetrie ist standardmäßig **lokal**, abschaltbar und data-minimized; ein Remote-Monitoring-Account ist nicht erforderlich.

## Alarmierung ohne falsches PASS
Alarm-IDs (EN stable): `INPUT_SCOPE_VIOLATION`, `SANDBOX_POLICY_FAILURE`, `EGRESS_POLICY_BREACH`, `EVIDENCE_INTEGRITY_FAILURE`, `SECRET_DISCLOSURE`, `ATTESTATION_REVOKED`, `DATA_RETENTION_EXCEPTION`, `RECOVERY_CONFLICT`, `MIGRATION_BLOCKED`, `GATE_ENFORCEMENT_MISMATCH`. Ein Alarm ist operativer Status, kein eigenes Testoracle. Fehlende Eventchain- oder Monitoringdaten verhindern in kritischen Fällen die P08-Qualifikation und damit P04-PASS.

## Incident Handling
1. **Detect:** Minimalinformationen mit Impact/Run/Host/Policy-/Code-Digest erfassen, keine Secrets dumpen.
2. **Contain:** beteiligte Leases widerrufen, Runner isolieren, unerlaubte Egress-Flows blockieren, Exporte/CI-Gates zurückhalten.
3. **Preserve:** unveränderliche, klassifizierte Evidenz und Trust-Snapshot sichern; verdächtige Logs separat begrenzt halten.
4. **Recover:** betroffene Inputs erneut aus Trusted Store laden, Schlüssel-/Tool-/Policy-Revocation durch Owner, kontrollierte Neuqualifizierung und frischer vollständiger Release-Run.
5. **Postmortem:** Attack-/Failure-Chain, Falschmeldungen, Scope, P09-Handoff, P12-Risiko dokumentieren; keine stillen PASS-Overrides.

## Crash- und Outage-Szenarien
Bei OOM, cancel, Disk-full, Host-Neustart, interrupted fsync, temporärem Evidence-Store-Ausfall oder Netzausfall darf keine positive Gate-Finalisierung behauptet werden, bevor P08-Evidenz und P04-Gate erneut geprüft sind. Ein fehlender optionaler Remote-Provider ist nur dann nicht-blockierend, wenn die betreffende P02/P03-Pflichtmenge weiterhin vollständig mit qualifizierten lokalen Adaptern nachweisbar ist.

## Operational Acceptance
Spätere reale Tests müssen Crash-injection an Commit-Grenzen, Forced OOM, Deadlock, Timeout-child cleanup, symlink TOCTOU, redaction-before-export, egress bypass, resume races und offline CLI umfassen. Diese Phase enthält ausschließlich die Architektur-/synthetische Fixture-Abnahme. Kein Penetrationstest und kein echter Live-Host-Compliance-Audit wurde durchgeführt.
