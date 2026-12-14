# Runner Protocol


## Adapter-Port und Capability-Verhandlung
Ein Runner unterstützt eine **optionale** ausführbare Schnittstelle hinter dem neutralen `RuntimeVerifier`-Adapter: `describe_capabilities`, `prepare`, `authorize`, `run`, `observe`, `cancel`, `cleanup`, `close`. Diese Operationen beschreiben logische Ports, nicht bindende HTTP-Endpunkte oder eine konkrete Programmiersprache. Ein CLI/CI-Adapter folgt erst in P10. Capability-Deklaration enthält Runner-Identität/Version, unterstützte OS/Architecture/Runtime/Isolation-Tiers, Ressourcen- und Netzsteuerung, Snapshot-/Fixture-Unterstützung sowie Oracle-Arten. Die Angabe ist ein Claim; die tatsächliche Policy-Durchsetzung ist vor Ausführung gesondert zu attestieren.

### Capability-/Policy-Match
`requested.required_capabilities ⊆ runner.proven_capabilities`, `requested.isolation_tier ≤ effective_enforced_tier` (eigentlich Typ-/Eigenschaftsmatch, keine naive Ordinalannahme), Budgetlimits sind durchsetzbar, benötigte Dateisystem-/Netz-/Zeitkontrollen verfügbar. Unterstützter Host ist nicht gleich vertraute Gastumgebung. Unklare Capability `UNSUPPORTED` → blocking `UNKNOWN` / P04 `UNSUPPORTED_CAPABILITY`. Defekte Runner-/Attestation-Protokolle → `ERROR`.

### Idempotenz und Wiederholung
Run-Task-IDs sind einzigartig pro P04 `run_id`, Versuche erhalten `attempt_id`, Retry ist nach P04-Policy autorisiert und darf fehlgeschlagene Testbeobachtungen nicht überschreiben. Eine Wiederholung ist ein neuer Attempt mit eigener Evidence; ein flakiger grüner Endversuch löscht vorherige Fehler nicht. Bei `cancel` wird sicher terminiert; `cleanup` ist ein expliziter Pflichtzustand.

### State Machine
`CREATED → PREFLIGHTED → AUTHORIZED → PROVISIONED → RUNNING → CAPTURED → ASSERTED → CLEANED → FINALIZED`. Jeder Übergang ist revisions- und identitätsgebunden. Abbruchpfade `BLOCKED_PRECHECK`, `ABORTED_ERROR`, `CANCELLED`, `CLEANUP_FAILED` dürfen nicht in `FINALIZED_PASS_CANDIDATE` konvertiert werden, wenn die erforderlichen Assertion- oder Cleanup-Nachweise fehlen. Wiederanlauf aus unknown Hostzustand verlangt frische Provisionierung.

### Trust
Fremde Testprogramme werden nur im Guest ausgeführt; die Beobachtung und Erfassung vertrauenswürdiger Runner-Events erfolgen auf dem Host-/Controller-Boundary. Ein Testergebnis, das lediglich eine Gastdatei mit `success:true` liest, ist kein Oracle-Beweis. Signaturen/Trust-Gewichtung werden P08 übergeben.
