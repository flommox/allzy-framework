---
project: Yin/Yang Spec-to-Code Conformance Checker
phase: P01
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
language: de
machine_keys: en
P00_version: 1.0.0
P00_sha256: e4870728abd5979e7eb738ed1808da5b2ab0392a53c2b09a80f79c47542faa78
---

# P01 – Source & Decision Crosswalk

## Tatsächlich konsumierte normative Referenzen
- **P00-FINAL**, eingebettet, SHA-256 exakt im `PHASE_DEPENDENCIES.json`.
- P00 `01_P00_MASTER.md`: Rolle in der Framework-Prozesskette, definierte Core Capabilities, fünf Nutzerjourneys, Verbot falscher Vollständigkeit.
- P00 `02_AUFGABEN_UND_AUTHORITY.md`: Vorrang der vom Nutzer bestätigten Framework-Unabhängigkeit gegenüber historischen proprietären Annahmen.
- P00 `03_REQUIREMENTS_AND_SCOPE.md` + `registries/requirements.json`: zwölf P01-FND-MUST-Requirements mit je einer P00-Positiv-/Negativforderung.
- P00 `04_CONTRACT_AND_TRACE.md`: Mindestbezüge Spec, Code, Requirement, Evidence und Revision; Detailmodelle verbleiben P02/P03/P08.
- P00 `05_VERIFICATION_AND_GATE.md`: 100-%-Anwendbarkeit, fail-closed, `UNKNOWN`/`ERROR`/`NOT_RUN` blockieren; Detailzustände verbleiben P04.
- P00 `06_ADAPTERS_REPORTS_REPAIR.md`: generischer Adapter-/Report-/Agent-Handoff; Detailverträge verbleiben P09/P10.
- P00 `07_SECURITY_OPERATIONS.md`: untrusted Source, isolierte Testausführung, offline und keine impliziten Uploads; Detailverträge verbleiben P11.
- P00 `08_PHASES_AND_HANDOFF.md` + `registries/phases.json`: P01-Owner und fixed FINAL filename, nächste P02.
- P00 `09_TEST_AND_ACCEPTANCE.md`: static architecture audit versus spätere echte Runtime-/End-to-End-Beweise.
- P00 `10_PORTABILITY_RISKS_AND_PUBLICATION.md`: Portabilität, No Contract Theater, Open-Source-Governance separat.

## Entscheidungen aus der aktuellen Unterhaltung, erhalten in P00
1. Das gesamte Yin/Yang-Framework ist ein **unabhängiges Open-Source-Projekt**, keine Teilkomponente eines proprietären Ökosystems. Abhängigkeitsrichtung nur vom Consumer zum Framework.
2. Der Conformance Checker arbeitet **nach** Yin/Yang und nach der Implementierung; er verifiziert nicht, wie man Yin/Yang selbst erzeugt.
3. Freigabe nur bei vollständiger nachgewiesener Pflichtabdeckung; unbewiesene Kriterien blockieren und dürfen nicht zur statistischen 100-%-Quote umgerechnet werden.
4. Fehler und fehlende Beweise werden als strukturierte Handoffs an externe Menschen/Agenten zurückgegeben; Checker ändert Code niemals selbst.
5. Universelle Exporte/Integrationen, Repair Loop, Incremental Recheck mit vollständiger Final-Verifikation, Test-Integrity, reproduzierbare Evidence, Cross-Contracts, sichere Runtime und Loop Guards gehören zum bestätigten Gesamtumfang.
6. 13 Architektur-/Dokumentationsphasen P00–P12 wurden angenommen; P01 spezifiziert ausschließlich Produktmaster und Grenzen. Die P00 ist bereits eingefroren und wird nicht überschrieben.

## Nicht als normative Quelle importiert
Historische Produkt-SSoT und organisationsinterne Integrationen, Domainnamen, Credentials, Tarife, Harness-/IDE-Interaktionen, spezifische Infrastruktur und Toolnamen. Historische Aussagen belegen nur die Entstehung der Problemstellung. Es wurden keine fremden Archivdokumente als Core-Dependencies oder Quellcode übernommen.

## Bewusste Aussagegrenzen
Die P01-Architekturdokumente beweisen keine produktive Checker-Implementierung; es liegen weder aktuelle Compiler-/Language-Adapter-Tests noch tatsächlich ausgeführte Cross-Contract-Checks des späteren Produkts vor. Die statische P01-Abnahme prüft ausschließlich Artefaktkonsistenz, Eigentümerschaft und Konzeptabdeckung.
