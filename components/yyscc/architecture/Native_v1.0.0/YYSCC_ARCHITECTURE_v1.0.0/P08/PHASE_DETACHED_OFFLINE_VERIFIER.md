# P08 – Detached Audit, Offline-Reverification und Assurance-Grenzen

## Ziel
Ein Auditpaket wird unabhängig vom ursprünglichen Runner und ohne permanente Service-Verbindung lesbar und kontrollierbar. Es ist ein Verifikationsbeleg für einen definierten Run und Policy-/Trust-Stand, keine zweite Freigabeinstanz.

## Mindestinhalt und Prüfsequenz
1. Manifest, report_ref, evidence/qualification_refs, test inventory und atomarer Baseline-Lock vorhanden. Fehlende Required-Bytes: `INCOMPLETE`.
2. Safe Parsing und Größenbegrenzung; jedes mitgelieferte Artifact anhand tatsächlicher Bytes neu hashen. `artifact.available=true` ist nur ein Datensignal und wird zur Laufzeit überprüft; Path-/Symlink-/Archive-Escapes verhindern.
3. Trust-Policy-/Root-Fingerprint und Signed Snapshot aus dem Paket auf Authentizität und passende Laufzeit-/Zeitbindung prüfen. Eine nicht signierte `root_fingerprints`-Liste hat keine unabhängige Trust-Garantie.
4. Attestation-Signaturen anhand kontextgebundener Subject-/Statement-Bytes tatsächlich verifizieren; Key Usage, Issuer, Rolle, Algorithmusprofil, Uniqueness und Widerruf prüfen.
5. Testinventar und Nachweise mit Must-Contract-/Oracle-Siegel vergleichen. Kein Neubilden des Pflichtnenners aus im Paket vorhandenen Tests allein.
6. Run-Event-Kette neu prüfen und Checkpoint separat verifizieren. Den Unterschied „Hash-Kette konsistent“ versus „Checkpoint trusted“ ausweisen.
7. Exakte Ausgabe `VERIFIED_AT_SNAPSHOT | INVALID | INCOMPLETE | UNKNOWN` mit As-Of, Revalidation-Deadline und Limitation. Ist aktuelle Revocation nicht feststellbar, maximal historische Snapshot-Aussage.

## Was die Offline-Prüfung nicht beweist
Sie beweist keine Live-Release-Konformität, keine Unveränderlichkeit eines externen aktuellen Code-Branches, keinen bis heute ungeänderten Revocation-Zustand und keinen vollständigen fachlichen Codeproof ohne die gewählten P05/P06/P07-Verfahren. `P04_ONLY` bleibt das Release-Gate. `VERIFIED_AT_SNAPSHOT` muss als historisches Trust-Fenster verstanden werden, kein perma-PASS.

## Sicherheitsrisiken
Angreifer können ein scheinbar vollständiges ZIP mit gefälschten Hashes, Keylisten oder Zeitstempeln herstellen. Der Offlineprüfer muss deshalb vorab hostseitig vertrauenswürdige Root-Metadaten besitzen und seine eigenen Code-/Dependency-Hashes prüfen. Signierte Checkpoints dienen nur dann als unabhängige Evidenz, wenn die Signaturkette authentisch ist.
