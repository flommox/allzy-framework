# P08 – Privacy, Data Minimization, ACL, Exports und Retention

## Datenklassen
`PUBLIC` enthält ausschließlich eigens freigegebene generische Framework-Metadaten. `PROJECT_INTERNAL` enthält z. B. Contract-Namen, Teststatus, Hashes und Code-Locations. `CONFIDENTIAL` enthält private Source-, Build- oder Test-Details. `SECRET_REF_ONLY` enthält nur einen Secret-Bezeichner, niemals Credentialbytes. Hashes vertraulicher Low-Entropy-Daten können selbst Informationen offenlegen; öffentliche Reports sollen sie bei Bedarf durch projektdefinierte beschränkte Referenzen ersetzen.

## Storage-Verträge
Die Datenmodelle spezifizieren referenzierten Storage, nicht einen zwingenden Cloud-Dienst. Der Betreiber kann lokale verschlüsselte Files, gesicherten Object Store oder ein internes DMS wählen. `artifact_ref` ist **keine** erteilte Zugriffsberechtigung; Signatur-/Trust-Validator löst nur ausdrücklich autorisierte lokale oder policy-allowlist ResourceRefs auf. Kein Pfad traversal, unsichere Symlinks, Local-IP SSRF, Remote-Fetch ohne Consent oder unkontrollierte ZIP-Extraktion.

## Exportregeln
Beim Detached-Audit müssen Report, Test-Definitions-Metadaten und Trustmaterial vollständig genug für Offline-Audit sein; sie dürfen nicht zwangsweise vollständige fremde Quellcodes oder Credentials enthalten. Wenn ein erforderlicher Byte-Inhalt aus Datenschutzgründen fehlt, wird `INCOMPLETE/UNKNOWN` ausgewiesen; keinesfalls fiktiv vollständige Auditfähigkeit behaupten. Redaction darf einen validierten Artefakt-Digest nicht stillschweigend ersetzen: neue redigierte Bytes erhalten neuen Digest und einen expliziten Link auf die ursprüngliche gesicherte Quelle.

## Retention und Löschung
`retention_class` und konkrete Zeiten werden vom Host-Owner autorisiert; kein Framework-Zwang zu 30, 90 oder 365 Tagen. Berücksichtigt werden Testartefakte, Logs, Snapshots, Temp-Verzeichnisse, Checkpoint-Metadaten, exportierte Auditarchive, Backups und externe Speicher. Löschung kann spätere Replay-/Auditfähigkeit vermindern – das wird als explizite Limitierung protokolliert. Bei erkannten Secrets: Report blockieren, redigierte Kopie erzeugen, potenziell kompromittierte Credentials außerhalb des Checkers rotieren.

## Keine stille Telemetrie
Standardnetzwerkzugriff bleibt aus; keine automatischen Uploads von Source/Evidence an LLM, SaaS oder Framework-Hersteller. Remote-Verifier und Cloud-Storage sind austauschbare, consentpflichtige optionale Adapter.
