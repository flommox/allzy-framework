---
phase: P09
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
owner_scope: REPAIR
normative_scope: normative_source_audit
---

# P09 – Authority-, Quellen- und Konfliktcrosswalk

## Normative Quellenreihenfolge

1. **Explizite Nutzerentscheidung** dieses Gesprächs: Framework ist strikt unabhängig von ALLZY und jedem proprietären Tool; Checker nach Codeerstellung, Fail-Closed, 100 % aller verpflichtenden nachweisbaren Checks, Feedback an externe Agenten, kein autonomes Codemodifizieren.
2. **P00** `registries/requirements.json`, `registries/phases.json`, `04_CONTRACT_AND_TRACE.md`, `05_VERIFICATION_AND_GATE.md`, `06_ADAPTERS_REPORTS_REPAIR.md`, `08_PHASES_AND_HANDOFF.md`.
3. **P01–P08 final eingefrorene Phasenverträge**, soweit sie im jeweiligen Fachbereich normative Source-Owner sind.
4. **Ursprüngliches Aufgaben-ZIP** als Hintergrundquelle, soweit nicht mit neueren autoritativen Framework-Entscheidungen unvereinbar.
5. Synthetische Examples, Testvorschläge, nicht autorisierte KI-Ausgaben: **nicht normativ**.

## Normative Schnittstellen und Konfliktvermeidung

| Quelle | Normativer Input | P09-Ergänzung | Keine P09-Kompetenz |
|---|---|---|---|
| P00 | RepairHandoff/Findings/Pipeline/Loop Guard | zusätzlichen Detail- und Feedback-Envelope definieren | P00 ändern |
| P02 | Contract-/Spec-Lock und Owner | ownergerechte Eskalation | Codebasierte Spec-Rebaseline |
| P03 | Trace, Coverage und Dependency-Graph | Impact-/Recheck-Kandidaten | neues Pflichtinventar erzeugen |
| P04 | GateReport, Failure-State und Release-Verifikation | präzise Reparatur-/Nachprüf-Handoffs | `PASS` berechnen |
| P05 | statische Befunde | nachvollziehbare Repair-Targets | statische Proofs vortäuschen |
| P06 | Runtime-/Oracle-Evidenz | kontrollierten Recheck anfordern | Code durch P09 ausführen |
| P07 | Spec-Konflikte, AI Advisory | Escalation/Review | AI-Hypothese beweisen |
| P08 | Trust, Repro, Revocation | qualification-aware Triage | `QUALIFIED` ohne Trust behaupten |

## Genannte Altbezüge

Historische ALLZY-spezifische Fidelity/Wire/Prism/Ownzy-Abhängigkeiten dürfen im Framework-Core nicht vorkommen. Keines dieser Produkte ist eine normative Quelle oder Pflichtimplementation. Selbst die verwendeten Dateinamen sind neutrale Architekturartefakte und erfordern keine ChatGPT Library als Runtime.

## Quellenintegrität

Alle neun Vorgängerarchivdateien sind unverändert mit ihren byteweisen SHA-256-Werten im Manifest aufgeführt. P09-Fachverträge haben ihren eigenen Owner; Änderungen an bisherigen Phasen sind vor dem Cross-Audit als Quellkonflikt zu melden, nicht stillschweigend zu patchen.
