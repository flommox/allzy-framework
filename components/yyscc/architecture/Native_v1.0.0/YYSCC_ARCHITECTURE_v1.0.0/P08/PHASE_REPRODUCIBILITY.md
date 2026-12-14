# P08 – Reproducibility & Replay Contract

## Inhalt
ReproBundle speichert Scope/Run-Lock, referenzierte Specs/Code/Tests/Orakel/Tools, Dependency- und Environment-Fingerprints, reproduzierbare Befehls-Templates, autorisierte Ausführung, Netzwerkprofile, Fixture-/Seed-/Clock-Konfiguration und deklarierte Limitierungen. Es ist eine Beschreibung und kein Executable; Laufzeitberechtigung muss vom externen Runner erneut erteilt werden. Kein Auto-Execute beim Öffnen eines Reports.

## Wiederholungsgarantie
`DETERMINISTIC`: gleiche kontrollierte Inputs und definierte Umgebung sollen denselben Prüfresultattyp liefern; **nicht** zwingend identische Wall-Clock-Logs oder zufällige IDs. `CONDITIONAL`: nichtdeterministische Nebenbedingungen wurden deklariert, mit kontrollierbaren Mitigations. `NOT_REPLAYABLE`: zwingende Eingabe fehlt oder externe Voraussetzung ist nicht reproduzierbar; darf nicht als wiederholbar dargestellt werden. `replay_verified` darf erst nach tatsächlicher, nachweisbarer Wiederholung und `replay_result_ref` wahr sein.

## Sicherheits- und Datenschutzgrenzen
Roh-Keys/Passwörter/Tokens dürfen weder in Command-Args noch in Fixture-Arrays, Logs oder Bundle-Volltext erscheinen. `SecretRef` beschreibt lediglich ob ein Wert lokal benötigt, simuliert oder gar nicht replaybar ist. Geheimnisse niemals aus Env leaken, keine „einfach Platzhalter aus alter Logdatei übernehmen“-Semantik. Private Quellcodes werden nur mit ACL und geschütztem Storage referenziert. Exportierte Repropakete minimieren Nutzerdaten.

## Ressourcenlimits und Isolation
Die tatsächliche Runner-Isolation kommt aus P06 und P11: verfügbare Host-Capabilities, Netzwerkstandard DENY, CPU/RAM/Time/Files/Processes, Cleanup und Host-Side-Evidence. P08 darf keine Sandbox-Sicherheit aus einem Feld `isolation=true` ableiten, sondern verifizierbare Runner-Snapshots nur konsumieren. Offline-Replay ist nur ein unterstütztes Profil, nicht Verzicht auf Real-Time-/Remote-Tests, sofern diese für einen Contract unverzichtbar sind.

## Replay Drift
Änderungen an Toolchain, Dependency, Source, Clock-Annahme oder Test-Orakel erzwingen neues Revalidation-Binding. Eine erfolgreich wiederholte Teilprüfung darf keine finale Release-Freigabe ersetzen. Die Testpfade sind zunächst absichtlich generisch und legen keine konkrete Shell, IDE, CI oder Programmiersprache als Core fest.
