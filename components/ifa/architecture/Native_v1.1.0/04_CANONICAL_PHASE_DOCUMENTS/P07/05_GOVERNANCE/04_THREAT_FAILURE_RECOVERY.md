# P07 Governance 04 — Threat-/Failure-/Recovery-Matrix

| Situation | Erkennung | Reaktion | Recovery |
|---|---|---|---|
| Veralteter P06-Approval | Revision/Digest mismatch | BLOCKED/STALE | aktuelle P06 Freigabe neu beziehen |
| Unsichere ZIP-Pfade / Symlinks / Bomb | parser guard vor Extract | Quarantäne, kein Commit | sichere Rückgabe anfordern |
| Unterschiedliche Docs bei Providerwechsel | canonical docset digest differs | FAILED | erneut konsistenten Satz importieren |
| Zwei Concurrent Agents liefern abweichende Docs | distinct attempt hashes / CAS | getrennte Kandidaten | menschlicher Merge + neuer vollständiger Gate B |
| Nicht auflösbare Source-Ref | dangling ID / missing bytes | BLOCKED | echte Quelle nachliefern |
| Agent erfindet Testpflicht | Test-ID nicht im approved Source | FAILED | externer Korrektur-Handoff |
| Modell überschreitet Contextlimit | budget estimator | BLOCKED_PROFILE_OR_SIZE | erlaubte Teilübergabe gemäß Work Units |
| Semantik nicht verifizierbar | formal plausible but uncertain | NEEDS_REVIEW | verantwortlichen Reviewer mit Source-Belegen einbeziehen |
| Spätere Planänderung | P03 impact | mark affected APPROVED -> stale/revoked | erneuter Input+Gate B |
| Rücklauf mit fremden Textanweisungen | untrusted-data parsing | nie Runtime-/Systembefehl | neutral anzeigen oder quarantänisieren |
| User hakt Arbeit ab | work_status change | keine Verification/Approval Änderung | bei Bedarf normale Prüfung anstoßen |
| Ausfall beim Schreiben | atomic transaction | rollback | ursprüngliches immutable Candidate wieder laden |

Parser- und Rechte-Guards sind auch bei optionalen Tooladaptern zwingend. Nicht jeder Fehler ist ein semantischer Fehler: `BLOCKED` markiert fehlende Pflichtinputs, `FAILED` einen nachgewiesenen Vertragsverstoß, `NEEDS_REVIEW` nicht entscheidbare Bedeutung.
