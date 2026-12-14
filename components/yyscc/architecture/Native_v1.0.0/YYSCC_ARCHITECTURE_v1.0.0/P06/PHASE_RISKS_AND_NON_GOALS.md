# Risks And Non Goals


## Risikoregister
| ID | Risiko | Kontrollprinzip | Verbleibende Aufgabe |
|---|---|---|---|
| RUN-RISK-01 | Gast-Code exfiltriert Host-Geheimnisse | deny-by-default, isolierter Runner, kein Host-Socket, gepufferte Artefakte | P11 Backend-spezifische Sicherheitsabnahme |
| RUN-RISK-02 | Exitcode 0 statt Oracle-Assertion | getrenntes Result-/Assertion-Modell und Hostseitige Verifikation | P08 Qualifikation der Oracle-Evidenz |
| RUN-RISK-03 | Testdaten verändern Produktionszustand | Resource Policy und Side-Effect-Ledger | P11 Recovery-/Isolationstest |
| RUN-RISK-04 | Endloser/fremder Prozess | harte Budgets/Prozesstree-Termination und Cleanup | P08 Tamper-/Failure-Evidence |
| RUN-RISK-05 | Flaky Test → zufälliger PASS | Attempt-Historie, Confidence-/Oraclegültigkeit, keine Cherry-Picking-Abkürzung | P09 Loop Guard, P04 Aggregate |
| RUN-RISK-06 | Generated Test schließt Spec-Pflicht | bound approval + digest + locked test revision | P08 Authority Attestation |
| RUN-RISK-07 | `container` als automatische Sicherheit | tier-specific effective enforcement statt backend-name | P11 Escape-Testmatrix |
| RUN-RISK-08 | Unterschiedliche Tool-/Arch-/Env-Stände | digest-gebundene Snapshots/Fixture-/Dependency-Versionen | P08 Freshness/Provenienz |
| RUN-RISK-09 | High-cost Sandbox als Corepflicht | optionale austauschbare Port-Adapter; nicht erfüllbare Policy blockiert | P10 Portabilitätschecks |
| RUN-RISK-10 | Unentscheidbare Universalabdeckung | klarer Scope + begrenzte methodenspezifische Aussage | P12 Claim-Vollständigkeits-Audit |

## Abgrenzung gegen Code-Änderung
Keine automatische Reparatur, autonome LLM-Korrektur, Qualitäts-Marketing-Scores, versteckte Cloud-Test-Uploads, persistente Host-Agent-Installation oder normative Programmierstilvorgabe. Spätere Implementierungen können unterschiedliche Runner-Treiber verwenden, müssen aber alle P06-Verträge erfüllen oder dokumentiert `UNSUPPORTED`/`UNKNOWN` liefern.
