---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---


# P10 – Abhängigkeiten und Übergaben

## Harte Voraussetzungen / Authority
Direkte: P04 (authoritative `GateDecision` und `enforcement-handoff`), P08 (Evidence-Qualifikation, Trust, Offline-/Repro-Bundle), P09 (Repair-Handoff, Agent-/Transport-Quittungen). P00 ist ebenfalls HARD-Frozen-Baseline. P01–P03 und P05–P07 sind **transitiv**; P10 enthält alle zehn FINAL-Quellarchive physisch mit SHA-256. Bloße Dateinamen oder Fremdbehauptungen gelten nie als Quellenmaterial.

| Owner | Quelle / Verbrauch | P10 darf / darf nicht |
|---|---|---|
| P00 | VerificationRequest/Report, AdapterDescriptor, RepairHandoff, Phasenplan | 1:1 referenzieren / keine Norm ändern |
| P01 | Rahmen/Independence/Offline | Adapterportabilität umsetzen / keine Produktintegration erzwingen |
| P02 | Norm-ID, ContractSet, Versionen | unverändert weitergeben / keine stillen Migrationen |
| P03 | Trace, Denominator, Applicability | referenzieren / keine Coverage neu rechnen |
| P04 | GateDecision, Policy, Criterion | signalisieren / keinen zweiten PASS erfinden |
| P05 | StaticEvidence, Finder-Position | auf SARIF abbilden / keine Proof-Upgrades |
| P06 | Runtime Cases/Oracle | auf JUnit abbilden / keinen Runner implizieren |
| P07 | SpecConflict, KI Advisory | als Advisory sichtbar halten / keinen AI-PASS erzeugen |
| P08 | Evidence Qualification, Revocation, Detached Audit | verifizieren / keinen Import-Trust schenken |
| P09 | RepairEnvelope, Delivery, Recheck/Loop | transportieren / Code nicht verändern |
| **P10** | CLI, API/IPC, adapter probe, reports, formats, offline bundle | public contract ownership |
| P11 | Security/Reliability/Operational | benötigt sämtliche P10-Interfaces und Negativfälle |
| P12 | vollständige Endkonsolidierung | benötigt echte P01–P11 FINALs, nicht nur Handoff |

## Verbindliche Übergabe an P11
P11 erhält alle P10-Schemas, CLI-/API-Exit- und Transportsemantik, Export-/Import-Trust-Grenzen, Renderer-escaping und Pfad-Policies, Plugin-Lifecycle, CI-gate-bypass-Risiken und `SOURCE_CROSSWALK` samt Architekturtestplan. P11 darf P10-Owner-Normen nicht verdeckt revidieren. Die P10-Ambiguitätsauflösung zur Trennung von Utility-Return und Release-Exit ist explizit als Reviewpunkt an P11/P12 übergeben.

## P12-Gate
P12 darf erst beginnen, nachdem P11 sowie alle anderen P01–P10-FINAL-Pakete tatsächlich vorliegen und geprüft sind. P10 beansprucht ausdrücklich weder implementierte CLI/API noch reale CI-/Report-Interoperabilitätstests oder unabhängigen finalen Architektur-Gesamtaudit.
