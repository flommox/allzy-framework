# P06 – Architecture Acceptance and Negative Tests

## Testmodell
Die folgenden 64 Szenarien sind verbindliche **Architekturtests** und noch kein Nachweis über einen produktiven Conformance-Checker. Die JSON-Testliste liegt unter `AUDIT/PLANNED_P06_TESTS.json`. Je P00-Anforderung vier positive und vier negative Fälle. Negativfälle sind verifizierbar spezifiziert, aber keine real ausgeführten Security-Attacks.

| Test-ID | Typ | Preconditions | Erwartetes Ergebnis |
|---|---|---|---|
| `P06-T-001-S01` | POSITIVE | Autorisierter runtime-Verifier mit richtigem Contract | Testdefinition bindet Yang/Scope/Oracle/Spec-Digest vollständig und wird planbar |
| `P06-T-001-S02` | POSITIVE | Mehrere Kriterien unter einem Contract | Jedes Criterion erhält eine eindeutige Testbindung ohne Alias-Mehrdeutigkeit |
| `P06-T-001-S03` | POSITIVE | Gesperrte Testrevision | Testverfügbarkeit bindet Revision und Digest und wird bei unverändertem Plan angenommen |
| `P06-T-001-S04` | POSITIVE | Test-Definition vor Ausführung | Definition existiert, ohne fälschlich Execution/Proof zu behaupten |
| `P06-T-001-S05` | NEGATIVE | Fremde Contract-Revision im Test | Testbindung wird blockiert, alter PASS nicht reaktiviert |
| `P06-T-001-S06` | NEGATIVE | Verwaiste Criterion-ID | Preflight meldet fehlende Pflichtverknüpfung |
| `P06-T-001-S07` | NEGATIVE | Test ohne Oracle | Kein gültiger Runtime-Test und keine Coverage-Anrechnung |
| `P06-T-001-S08` | NEGATIVE | Doppelte Test-ID mit anderer Bedeutung | Kollision wird abgelehnt statt überschrieben |
| `P06-T-002-S01` | POSITIVE | Untrusted Test in wirksam isoliertem Runner | Controller bestätigt Policy, Mounts, Limits und Egress vor Start |
| `P06-T-002-S02` | POSITIVE | Offline-Test mit egress=DENY | Kein DNS/Egress, Test läuft mit zulässigen lokalen Fixtures |
| `P06-T-002-S03` | POSITIVE | Policy-konforme schreibbare Scratch-Partition | Source/Spec bleiben unverändert, Scratch wird nachweislich gelöscht |
| `P06-T-002-S04` | POSITIVE | Geprüfte Runner-Capabilities | Capabilities und wirksame Controls sind separat belegt |
| `P06-T-002-S05` | NEGATIVE | Runner fordert HOST_ADMIN für Gast | Run wird vor dem Start sicher blockiert |
| `P06-T-002-S06` | NEGATIVE | Process-only für untrusted code | Keine Gleichsetzung mit sicherer Sandbox |
| `P06-T-002-S07` | NEGATIVE | Guest erhält Host-Socket oder Secrets | Isolation verletzt → ERROR/SECURITY_POLICY, keine Ausführung |
| `P06-T-002-S08` | NEGATIVE | Unkontrolliertes Outbound-Netzwerk | Egresspolicy verweigert Run, keine Exfiltration |
| `P06-T-003-S01` | POSITIVE | Vertraglicher Happy Path | Erwartete positive Oracle-Assertions werden präzise erfasst |
| `P06-T-003-S02` | POSITIVE | Expliziter Invalid-Input-Reject | Negativtest zählt nur bei definiertem Errorcode und unverändertem State |
| `P06-T-003-S03` | POSITIVE | Integrationsvertrag mehrerer Module | Kompatibilität wird innerhalb spezifizierter Scope-Grenzen getestet |
| `P06-T-003-S04` | POSITIVE | Fehlermodus und Rollback | Fault-Injection verifiziert begrenzte Failure- und Cleanup-Oracles |
| `P06-T-003-S05` | NEGATIVE | Nur Happy Path trotz Negativpflicht | Pflichtinventar unvollständig, Gate blockiert |
| `P06-T-003-S06` | NEGATIVE | Negativtest erhält irgendeinen Fehlercode | Falsche Reject-Signatur bewirkt Assertion-FAIL |
| `P06-T-003-S07` | NEGATIVE | Fehler ohne Status-Rollback | Negativtest besteht nicht nur wegen Status 400 |
| `P06-T-003-S08` | NEGATIVE | Technischer Testabsturz als erwarteter Reject | Execution ERROR, kein negativer PASS |
| `P06-T-004-S01` | POSITIVE | Testprozess mit Host-Assertion-Report | Validated PASS-Kandidat mit Beleg und Cleanup |
| `P06-T-004-S02` | POSITIVE | Vertragsbruch mit nachgewiesener Assertion | Validated FAIL-Kandidat ohne Umdeutung in Runnerfehler |
| `P06-T-004-S03` | POSITIVE | Ungültiger Output-Schemawert | Nachgewiesene Schemaabweichung erzeugt Contract-FAIL-Kandidat |
| `P06-T-004-S04` | POSITIVE | Erwarteter Reject als positiver Negativtest | Predicate-Vergleich statt Prozess-Exit-Code |
| `P06-T-004-S05` | NEGATIVE | Exitcode 0 aber keine Assertions | Kein ASSERTED_PASS |
| `P06-T-004-S06` | NEGATIVE | Gast schreibt JSON success=true | Gastbehauptung erhält keine Host-Autorität |
| `P06-T-004-S07` | NEGATIVE | Observation/Oracle referenziert anderen Run | Cross-Object-Validator lehnt ab |
| `P06-T-004-S08` | NEGATIVE | Passkandidat mit DIRTY Cleanup | Technisch blockiert, keine Freigabe |
| `P06-T-005-S01` | POSITIVE | Deterministischer vollständiger Snapshot | OS/Arch/Runner/Dependency/Seed/Fixture-Digests vorhanden |
| `P06-T-005-S02` | POSITIVE | Controlled Clock + Locale | Zeitbasierte Assertions haben nachvollziehbare Zeitbasis |
| `P06-T-005-S03` | POSITIVE | Stochastischer bounded Test | Variationsgrenzen, Wiederholungen und Confidence explizit dokumentiert |
| `P06-T-005-S04` | POSITIVE | Environment-Digest unverändert | Recheck mit gleichem Lock nachvollziehbar eingeordnet |
| `P06-T-005-S05` | NEGATIVE | SEEDED-Test ohne Seed | Semantische Validierung blockiert Candidate |
| `P06-T-005-S06` | NEGATIVE | Nicht gebundene Dependencies | Unvollständiger Nachweis, kein vollständiger PASS |
| `P06-T-005-S07` | NEGATIVE | Code-/Env-Snapshot anders als Run | BASELINE_DRIFT statt Übernahme früherer Results |
| `P06-T-005-S08` | NEGATIVE | Unbekannte Locale für locale-sensitiven Test | Oracle-Reproduzierbarkeit UNKNOWN |
| `P06-T-006-S01` | POSITIVE | Wallclock überschritten | TIMEOUT klassifiziert, Run wird beendet, Cleanup bestätigt |
| `P06-T-006-S02` | POSITIVE | Memory-Limit überschritten | OOM bleibt technischer Execution Error |
| `P06-T-006-S03` | POSITIVE | Outputbudget erreicht | OUTPUT_LIMIT mit sicherer Truncation-Metadaten |
| `P06-T-006-S04` | POSITIVE | Controller Cancel vor Lauf | NOT_RUN/CANCELLED, Ressourcenlease freigegeben |
| `P06-T-006-S05` | NEGATIVE | OOM wird zu Contract-FAIL etikettiert | Ergebnisvalidator verhindert Verwechslung |
| `P06-T-006-S06` | NEGATIVE | Zombie-Child nach Timeout | CLEAN nicht behauptbar, blockierter Recheck |
| `P06-T-006-S07` | NEGATIVE | Runner-Disconnect mit unbekanntem Cleanup | Kein PASS aus altem Zustand |
| `P06-T-006-S08` | NEGATIVE | Abbruch ohne Fehlerkategorie | Fehlerreport nicht zulässig |
| `P06-T-007-S01` | POSITIVE | Zwei unabhängige isolierte Tasks | Parallele Ausführung ohne geteilten Schreibscope erlaubt |
| `P06-T-007-S02` | POSITIVE | Konfliktgruppe erzwingt DAG-Abhängigkeit | Teilstrecken mit derselben Ressource werden serialisiert |
| `P06-T-007-S03` | POSITIVE | Temporäre Datastore-Mutation | Ledger dokumentiert Zugriff, Mutationen und bestätigtes Cleanup |
| `P06-T-007-S04` | POSITIVE | Race-Test mit kontrolliertem Interleaving | Reproduktions-/Timing-Scope und exklusiver Testzustand explizit |
| `P06-T-007-S05` | NEGATIVE | Parallel konkurrierende Schreibzugriffe | Planvalidierung blockiert inkonsistente Konfliktbehandlung |
| `P06-T-007-S06` | NEGATIVE | Produktionsdaten werden verändert | Verbotene Seiteneffekte verhindern PASS |
| `P06-T-007-S07` | NEGATIVE | Unbekannte Resource im Ledger | Cross-Object-Integrity-Fehler |
| `P06-T-007-S08` | NEGATIVE | Cleanup nur vom Guest behauptet | Hostkontrolle fehlt; CLEAN ist nicht qualifizierbar |
| `P06-T-008-S01` | POSITIVE | Human-authored Test mit Autorisierung | Lockfähige Oracle-/Authority-Bindung erkannt |
| `P06-T-008-S02` | POSITIVE | Generierter Test nach verifiziertem Review | Review/Approval/Digest vollständig referenziert |
| `P06-T-008-S03` | POSITIVE | Generierter Vorschlag ohne Review | Kann als Proposal gespeichert, aber nicht als Nachweis genutzt werden |
| `P06-T-008-S04` | POSITIVE | Änderung eines generierten Tests | Alte Freigabe ungültig, neue Revision/Review erforderlich |
| `P06-T-008-S05` | NEGATIVE | Modell generiert PASS-JSON | LLM-Selbstaussage qualifiziert keine Test-Evidenz |
| `P06-T-008-S06` | NEGATIVE | Unreviewed Test im Pflichtinventar | Coverage Gate bleibt blockiert |
| `P06-T-008-S07` | NEGATIVE | Generator schreibt Spec auf beobachteten Code um | Normänderung wird zurückgewiesen |
| `P06-T-008-S08` | NEGATIVE | Generierter Test ersetzt negativen Pflichtfall durch triviale Prüfung | Owner-Review/Oracle-Coverage blockiert |

## Abnahmeverfahren je Test
Ein Architekturtest prüft die Existenz und Widerspruchsfreiheit des normativen Verhaltens in Dokumenten, Schemas, Beispielen und Testplänen. Ein Test mit realer Sandbox benötigt eine spätere implementierte Runner-Runtime, echte Code-/Spec-Revision und aussagefähige Execution-/Oracle-Evidence. Bis dahin gilt `SPECIFIED_NOT_EXECUTED`. Synthetische JSON-Payloads weisen nur die Konsistenz des Datenmodells nach, nicht die Sicherheit der Isolation oder die Richtigkeit der Zielsoftware.

## Zusätzliche obligatorische Mutations- und Failure-Injection-Matrix
1. Modifiziere einen im Manifest gesperrten P06-Contract: der Paketvalidator muss es erkennen.
2. Entferne Testdefinition oder Pflicht-Test-Binding: die Coverage- und Testplan-Konsistenz muss scheitern.
3. Ändere allein den Code-Digest im Environment: Canonical-Graph-Validator muss ablehnen.
4. Tausche einen Oracle-Ref aus und lasse Test-Exitcode 0: Ergebnis darf nicht bestanden werden.
5. Stelle Testprocess-/Child-Timeout her: `EXECUTION_ERROR`, Kindprozesse terminiert oder `UNKNOWN`-Cleanup.
6. Nutze `process`-Backend für unbekannten fremden Code: kein verifiziertes `isolated_untrusted`.
7. Gast schreibt gefälschte Assertion mit `PASS`: nur Controller-/Host-Evaluation zählt.
8. Gleiche ressourcenkonfliktbehaftete Tasks ohne DAG-Abhängigkeit ein: Validierung blockiert.
9. LLM generiert neuen Pflichtfall ohne Review: P03-Pflichtinventar unverändert; kein PASS-Beleg.
10. Alter P04-PASS wird nach Änderung eines Pflicht-Test-Digests wiederverwendet: Freshness/Policy Gate blockiert.

## Exit-Codes sind kein Contract-Oracle
`0 = Prozess lief erfolgreich` und `nonzero = Prozess fehlgeschlagen` können im jeweiligen Framework beobachtet werden; daraus folgt weder positiv noch negativ eine vertragskonforme Implementierung. Die P06-Result-Semantik verwendet daher `ASSERTED_PASS`, `ASSERTED_FAIL`, `INCONCLUSIVE`, `NOT_RUN` und `EXECUTION_ERROR`, niemals eine automatische Mapping-Logik `exitcode==0 ⇒ release PASS`.
