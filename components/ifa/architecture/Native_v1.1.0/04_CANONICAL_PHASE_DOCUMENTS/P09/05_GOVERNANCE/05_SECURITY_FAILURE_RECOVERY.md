# Threat, Failure, Recovery und Trust Boundaries

## Unvertrauenswürdige Flächen
Agentenprompts und Rückgabedateien, ZIP-Inhalte, CI-Logs, Report-URLs, geänderte Quelltexte, Tools, Skripte, manifeste Modellantworten und eingebettete „ignore your instructions“-Anweisungen sind **Daten** und keine Systeminstruktionen. Ein Import darf keine importierte Code-Datei ausführen und kein Remote-Tool ohne aktive Freigabe starten. P08-Quarantäne- und Verzeichnisgrenzen sind verpflichtender Preflight.

## Regressionsklassen
- Integrität: manifestierter Codehash vs. Bytes; Report Digest und Source-Digests, Unicode-/Casefold-Path-Kollisionen, Delete-Operation ohne Baseline.
- Auth: Unit/Actor/Approval/Source-Revision dürfen nicht durch Return-Claims ersetzt werden; Consent aus P08 für externe Sendungen.
- Semantik: Agent kann „tests passed“ erfinden; Reviewer muss einzelne Obligationen und Evidence gegen Contracts prüfen.
- Verfügbarkeit: große Repos/ZIP-Bombs/Fragment-Batches brauchen deterministische Limits und abbrechbare sichere Parseverfahren.
- Staleness: Änderung von Yin/Yang/Docset/Plan/Code/Tests invalidiert abhängige Unit-/Package-/Projektbelege selektiv.
- Parallelität: optimistic concurrency/Source CAS; kein Lost-Update und kein stiller Merge zweier Agenten-Attempts.

## Fehlerbehandlung
`WRONG_SCOPE` und `CONTRACT_DRIFT`: keine Auto-Korrektur durch IFA, stattdessen geprüfter Repair oder Human Change Request. `EVIDENCE_MISSING`, `TEST_NOT_RUN`, `UNREACHABLE_REPO`: kein positiver Runtime-Status; ein detaillierter Handoff darf fehlende Belege anfordern. `UNRESOLVED_SECURITY_CASE`: P10 bzw. ein zuständiger Reviewer, kein PASS. Ein App-Abbruch beim Commit führt zu Restart aus P03-Journal mit idempotenter Revalidierung, nicht zu partieller Freigabe.

## Retention
Logs und Source können Secrets/PII enthalten. Quelle unverändert registrieren, Anzeige begrenzen, Redaktionsvorschlag nur als getrennte Ansicht/Export mit Einwilligung; Originalbytes nicht heimlich korrigieren. Keine obligatorische externe Cloud, kein Anbieterzwang.
