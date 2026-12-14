# P08 – Byteintegrität und Anti-Bypass

## Geschützte Elemente
Spezifikationsquelle samt Revision/Inventar, P03 Testdefinitionen und -Orakel, P04 Run-/Policy-Lock, P05 Analyzer-Version und Regeln, P06 Runner-Protokolle und Host-Beobachtung, P07 Witnesses, qualifizierende Signaturen, veröffentlichte Reports und Run-Event-Kette. Für jedes Evidence-Byte muss vor einer Qualifizierung klar sein, woher es stammt, ob es verlässlich beobachtet und ob es nach Erstellung verändert wurde.

## Verifikationssequenz
Gegeben `ArtifactRef`, sicher lesen und gegen Max-Bytes/Path-/Symlinkpolicy prüfen; Actual Digest selbst berechnen; Statement-/Subject-Hash prüfen; Authentizität des Statement-/Artifacts über getrennte Trust Root prüfen. Bei Lese- oder Parsingfehler keine Annahme, dass eine Byte-Lücke schon „überprüft“ sei. Hash-Auswahl ist im Bindingschema eindeutig: hier `sha256:<64 lower-case hex>`.

## Test-Gaming
Vor der Implementierung genehmigte Testdefinitionen und Orakel kommen aus einem separaten Authority-Stand, nicht aus veränderlichem Testordner des Coding-Agenten. Ein korrigierender Agent darf Testergebnisse ansehen, Code ändern und erneut einreichen, aber weder das Norminventar noch den Oracle-Digest so manipulieren, dass die eigene Implementierung plötzlich als richtig erscheint. **Negative Tests:** Nicht nur Exitcode, sondern erwartete explizite Zurückweisung und ihr Grund muss geprüft werden. Wegfall des Tests ist nicht `PASS`; `NOT_RUN` bleibt ungelöst.

## Report-/Log-Fälschung
CI-„grüne“ Flagge, JSON-Wert `PASS`, Screenshot oder LLM-Prosa sind keine authentifizierten Reports. Ein P00-Report wird an das Evidence Manifest und die P08 Qualification IDs gebunden; die spätere externe Durchsetzung (P10) muss tatsächliche Gate-Autorität erhalten. Ein Reportsystem, das den Exitcode ignoriert, kann vom Checker nicht zu korrekter Freigabe gezwungen werden; Integration ist eigener Kontrollvertrag.

## Konfliktmehrfachbelege
Zwei authentifizierte, baselinegleiche und methodisch zulässige Belege mit widersprüchlichen Ergebnissen erzeugen `CONFLICTING_EVIDENCE`; Mehrheitswahl oder „neuester gewinnt“ ist unzulässig, sofern nicht explizite vorgelagerte Norm/Policy das Beweiserfordernis neu festlegt. Nicht qualifizierte Findings verschwinden nicht still aus dem Report.
