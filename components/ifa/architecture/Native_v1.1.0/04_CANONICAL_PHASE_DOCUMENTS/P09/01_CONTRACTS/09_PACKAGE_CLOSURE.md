---
id: ifa.p09.09
phase: P09
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07_P08
requirement_anchors: [IFA-COD-008, IFA-COD-009]
language: de
---

# P09.09 — Package-Closure, Work-Unit Aggregation & Handovers

**Normstatus:** Dies ist ein normativer P09-Architekturvertrag. Keine IFA-Implementierung, KI-Inferenz, Build-, Test- oder Fremdcodeausführung ist nachgewiesen. P00 bleibt höchste Baseline, P01–P08 bleiben unveränderte fachliche Owner. Unbelegte semantische Aussagen sind nicht automatisch verifizierbar; fehlende Pflichtbelege blockieren einen positiven Gate-C-Befund.

## Einziges Aggregationsprinzip
Das genehmigte P05-Package liefert die **exakte** `expected_work_unit_ids[]`-Menge, Package-Invarianten, Voraussetzungen, Handovers und Abschlussbedingungen. `P09_PACKAGE_CLOSURE` darf `PACKAGE_ACCEPTED` nur abbilden, wenn alle vorgesehenen Units jeweils einen `CURRENT`-Unit-Approval für den aktuellen Source-/Plan-/Code-Stand besitzen und alle geforderten Package-Level-Evidenzen und Handovers unabhängig geprüft sind.

## Null-Unit-Governance
`expected_work_unit_ids=[]` ist im P05-Muster zulässig. P09 darf keinen Coding-Handoff und keinen Unit-Test erfinden. Ein Package mit null Units darf nur nach **expliziter, source-backed, positiv geprüfter Package-Governance-Abnahme** geschlossen werden. Eine leere Menge darf keinen automatischen `all([])=true`-Kurzschluss zum grünen Haken erzeugen.

## Exact-set und Set-Identity
Die beobachteten Accepted-Unit-IDs müssen **genau** die erwartete Menge bilden. Missing, extra, duplicate oder stale → `BLOCKED/FAILED`. Acceptance-/Test-/Handoff-Belege dürfen nicht von fremden Packages geliehen werden, außer das genehmigte Supporting-Contract explizit eine konsumierbare Referenz erlaubt. Package-Level-Endpunkt-/Integrationsprüfungen können über die einzelnen Unit-Tests hinausgehen und sind eigenständig nötig.

## Reportstatus
`CLOSURE_ELIGIBLE` ist ein belegter Prüfstatus, aber noch nicht `PACKAGE_ACCEPTED`; benötigt manuellen berechtigten Approval-Commit im P03-Ledger. Der Report bindet Package-Revision, Owner, eine vollständige Unit Map, Handovers, Testmatrix, offene Findings und Actor. Fehlende Evidence/Report-Bytes sind blockierend; pure Checkbox ist nur Arbeitsfortschritt.

## Nachgelagerter Zustand
Akzeptierte Packages werden dem Projekt-Integrationsverfahren gemeldet, sie erklären das Gesamtprojekt nicht für bereitstellungsfähig. Bei Source- oder Codeänderung entlang einer Abhängigkeitskante wird betroffene Package-Abnahme im P03-Graphen erneut prüfpflichtig.
