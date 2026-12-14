---
phase: P03
status: ARCHITECTURE_FINAL_FROZEN
version: 1.0.0
owner_scope: Traceability & Coverage Engine
artifact_type: architecture_documentation
---

# P03 – Architektur-Risiken, Missbrauchsfälle und dokumentierte Grenzen


## Architektur-Risikoanalyse
| Risiko | Wirkung | Verbindliche Gegenmaßnahme | Owner |
|---|---|---|---|
| Fehlende normative Source im Closure | falscher 100-%-Nenner | source-attested closed inventory; Preflight-BLOCKER | P02/P03 |
| Double Counting | 100 % bei weniger Pflichten | unique criterion IDs, Methodentrennung | P03 |
| Agent deklarierte N/A | Scope wird verkleinert | owner-approved revision-bound decisions | P02/P03 |
| Schein-PASS aus Testname | keine reale Prüfung | separate Definition/Run/Evidence/Trust | P03/P06/P08 |
| Veraltete positive Evidence | andere Code-/Spec-Revision | Snapshot-Digest / P08 Reuse Guard | P03/P08 |
| Graph-Resolver `latest` | Cross-Version-Divergenz | fixed ID+revision+scope Resolution | P03 |
| Verlorene Negativnorm | verdeckte Featureausweitung | MUST_NOT im R-Denominator + Negativoracle | P02/P03/P07 |
| Legitime Erweiterung als Bug | falsches FAIL | policy-basiert Pending Review / Expected Extension | P03 |
| Path traversal oder Symlink-Loops | Datenabfluss / DoS | P11 Parser Budget, read-only snapshots | P11 |
| KI macht unbestimmte Behauptung | Normmanipulation | Review ist untrusted; kein Source-of-Truth-Promote | P02/P03/P07 |
| Unbegrenzte Graphsuche | Ressourcenlast | bounded traversal, deterministic termination/error | P11 |
| Teilscan als Release | Scheinfreigabe | release_eligible false; vollständiger finaler Run P04 | P03/P04 |

## Explizite Non-Goals
P03 enthält **keine** Implementierung des künftigen Checkers, keine Quellcodepatches, kein Test-Runner-Framework, keine Cloud-Serverdienste, kein agentisches Coding, keine GUI/IDE, keine normative Git-/Graphdatenbank-/Docker-Anforderung und keine mathematisch uneingeschränkte Verifikation beliebiger Programme. Es werden keine neuen P02-Normen aus heuristischer Analyse generiert. Auch eine vollständige P03-Dokumentationsprüfung liefert keinen echten `PASS` für fremde Quellcode-Projekte.

## Versionierung und Formatgrenzen
Die Schemas sind Architekturformate `v1`, nicht bereits implementierte öffentliche stable SDKs. Die in P02 vorgeschriebene JSON-Schema-Draft-Version wird weiterverwendet. Unbekannte P02 Pflicht-Extensions blockieren; optionale Extensions brauchen explizit markierte Namespace-Provenienz. Die P08-Konformität zu RFC8785 ist nicht durch die simplen synthetischen SHA-Fixtures bewiesen.
