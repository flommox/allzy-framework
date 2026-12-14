---
id: ifa.p09.12
phase: P09
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07_P08
requirement_anchors: [IFA-COD-006, IFA-COD-010, IFA-COD-012]
language: de
---

# P09.12 — Prüfzentrum, Abnahme-UX & P10-Handoff

**Normstatus:** Dies ist ein normativer P09-Architekturvertrag. Keine IFA-Implementierung, KI-Inferenz, Build-, Test- oder Fremdcodeausführung ist nachgewiesen. P00 bleibt höchste Baseline, P01–P08 bleiben unveränderte fachliche Owner. Unbelegte semantische Aussagen sind nicht automatisch verifizierbar; fehlende Pflichtbelege blockieren einen positiven Gate-C-Befund.

## Bedienablauf
Nutzer wählt Projekt → Package → Work Unit → aktuelles Gate-A-/Gate-B-gebundenes Coding-Handoff → Export/Kopieren/optional Tooladapter → Return importieren → Prüfbericht lesen → Korrektur oder expliziter Approval → nächste freigegebene Unit. Bei leerem Governance-Package: keine Unit-Auswahl erzwingen; Package-Abnahme-Workflow ohne Codehülle.

## UI-Statusgrenzen
Separat anzeigen: `Handoff ready`, `copied/exported`, `return candidate`, `bound/partial/stale`, `static checks`, `external runtime evidence`, `human semantic review`, `Gate C result`, `unit approved`, `package accepted`, `project integration`, `release review`. Ein grüner Transportbeleg ist kein Gate-C-Pass. `NOT_RUN`/`UNVERIFIED_ASSERTION` müssen visuell und als Export eindeutig sein, nicht hinter einer Gesamtprozentzahl versteckt.

## Evidenz-Details
Pro Befund: Prüfid, Schweregrad, Quell-/Byte-Revision, konkret betroffene Datei oder Obligation, erwarteter Contract, tatsächlicher Zustand, Evidence-Refs, verantwortlicher Owner, zulässige nächstfolgende Aktion. Für Menschen verständlich und maschinenlesbar exportierbar. Screenreader, Keyboard, Fokusrückführung, kontrastreiche Statusbezeichnung und nicht ausschließlich farbige Signale aus P02 erhalten.

## Projektabschluss und P10
P09 liefert vollständigen `P09_GATE_C_REPORT`, Unit Approval, Package Closure, Project Integration Report, Risk/Open-Points/Decision Register, Schema-/Negativbelege und die unveränderten P00–P08-Pakete. P10 hat eigene Security-/Privacy-/QA-/Cross-Audit-Verantwortung und darf nicht durch P09 „vorweggenommen“ werden. Alte P08-Rechte-/Consent-Probleme bleiben offen und werden weitergereicht. Auch nach P09 gibt es keine implementierte IFA, wenn lediglich Markdown/Validator geprüft wurden.

## Definition of Done P09
Zwölf P00-Owner-Requirements und drei Owner-Entscheidungen 1:1 rückverfolgbar; alle 132 P00-Requirement-Owner und 40 Entscheidungen unverändert. 12 normative P09-Dokumente, Schema- und Positiv-/Negativ-Fixtures, reproduzierbarer Dokumentationsaudit, aktuelle byteidentische P00–P08-Archive, checksummiertes ZIP, P10-Handoff. Keine Behauptung ausgeführter Produkt-Tests oder universell beweisbarer semantischer Codekonformität.
