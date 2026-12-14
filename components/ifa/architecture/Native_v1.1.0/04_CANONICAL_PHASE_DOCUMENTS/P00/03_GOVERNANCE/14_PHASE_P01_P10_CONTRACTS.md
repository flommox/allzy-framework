---
id: ifa.p00.14_phase_p01_p10_contracts
title: "P00.14 — Verbindlicher Ausarbeitungsplan P01–P10 und Dependency Gates"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.14 — Verbindlicher Ausarbeitungsplan P01–P10 und Dependency Gates

**Norm:** Es werden zehn Folgephasen P01–P10 bearbeitet. Jede erhält die unveränderte P00 in voller Prüftiefe. Ihre Bezeichnung, Ownership und DoD sind verbindlich. Unterabschnittzahlen sind **Vorschlag zur Aufteilung**, nicht künstliche neue Produktfunktionen; die spätere Ausarbeitung muss vollständig sein, darf aber unverifizierte Entscheidungen nicht erfinden. Keine Phase darf eine andere kanonische Quelle überschreiben, solange deren Owner nicht beteiligt ist.

## P01 — Produktmaster & Funktionsarchitektur

**Inputs:** gesamte P00, aktuelle Framework-Normen, Quelle-/Entscheidungsregister. **Owner:** Produktgrenzen, Rollen, Nutzerflows, Capability Ownership. **Ausarbeiten:** 01 Produktidentität, 02 Stakeholder/Journeys, 03 Funktionsregister, 04 Positiv-/Negativscope, 05 Anforderungen und Risiken, 06 Methodik-vs.-App-Grenze, 07 Feature-to-Owner, 08 Minimal-/Vollworkflow, 09 Daten-/Tool-Verantwortungen, 10 Lifecycle-Grundmodell, 11 Konfliktbehandlung, 12 Produkt-DoD. **Outputs:** konsolidierter Produktmaster, RACI-/Capability-Matrix, Scope-Invariant-Liste, aktualisiertes Requirement Mapping. **Gate:** alle P00-Funktionsgruppen 1:1 abgedeckt; keine KI-Ausführung/IDE/Commercial-Integration; keine stillen V1/V2-Deferrals.

## P02 — Projekt-Onboarding & UI/UX

**Inputs:** P01. **Owner:** User Journeys, Screens, Accessibility, zustandsgetreue Oberfläche. **Ausarbeiten:** 01 Projektstart, 02 Plattform-Mehrfachauswahl, 03 Modell-Defaults, 04 Prompt-Bibliotheksauswahl, 05 Genesis-Prompt-Vorschau, 06 ZIP/Datei-Import, 07 Pipeline-Timeline, 08 Modul-/Package-Katalog, 09 Handoff-/Copy-Ansichten, 10 Prüfreports, 11 Edge-/Empty-/Error-States, 12 WCAG/Keyboard-Tests. **Outputs:** Screen-/Component-Katalog, Flows, Interaktions-/Accessibility-Kontrakte, UI-Statuslabels. **Gate:** manueller End-to-End-Workflow jederzeit ohne optionalen Adapter; Statuskommunikation fälschungssicher.

## P03 — Datenmodelle, Zustände & Revisionen

**Inputs:** P01, P02 UX-/Ablaufmodelle. **Owner:** ID-/Schema-/Hash-/State Contracts, sichere Persistenz. **Ausarbeiten:** 01 Project/Profile, 02 Source/Artifact/Snapshot, 03 Requirement/Graph, 04 Blocks/Modules, 05 Packages/Units, 06 Specs/Docs, 07 Handoffs/Returns, 08 Evidence/Reports, 09 Approval/Audit, 10 State Machine/Concurrency, 11 Persistence/Backup/Schema-Migrations, 12 Stale-/Impact-Algorithmus. **Outputs:** vollständige neutral versionierte JSON-Schemas, Foreign Keys, Transition Tables, Migration Contract. **Gate:** jede P00-Kernentität eindeutig, alle Invalidation Cases testbar; keine implizite Cloud oder erzwungenes Backend.

## P04 — Prompt Library & Provider-/Modellprofile

**Inputs:** P01–P03, vorhandene Framework-Prompt-/Template-Verträge. **Owner:** Providerprofile, Modelprofile, Prompt-Compositor und Formatvarianten. **Ausarbeiten:** 01 Provider-Registry, 02 Modelprofile, 03 Profile Overrides, 04 Template-Registry, 05 Claude-XML und generische Formats, 06 andere frei konfigurierbare Formate, 07 Output-/Input-Conformance, 08 Token-/Size-Budgets, 09 Language / Model vs Platform, 10 Library Import/Versioning, 11 prompt injection boundary, 12 Profile Migration/DoD. **Outputs:** Prompt-Profile-Schemas, Composition-Regeln, Beispielvarianten, Golden Cases. **Gate:** beliebiger Provider/Lokalmodell, mehrere Zielmodelle, keine kanonische Docs-Duplikation, Fallback gekennzeichnet.

## P05 — Genesis, Segmentation & Modularization

**Inputs:** P01–P04; echte gültige Quellen/Templates. **Owner:** Start-Handoff, Rückimport, strukturelle Quellenkette bis freigegebenem Modulplan. **Ausarbeiten:** 01 Genesis Full/Compact, 02 Startprompt, 03 externes Genesis-Resultat, 04 Genesis ZIP Import, 05 Source Review, 06 Segmentation Handoff, 07 Block Traceability, 08 Modularization Handoff, 09 Module Ownership, 10 Dependency Graph, 11 Package-Planning Handoff, 12 Plan-Abnahme. **Outputs:** Phasen-/Output-Manifeste, externe Auftragsprompts, Import-/Reviewverfahren. **Gate:** App erfindet keine Module; vollständiger Genesis-Trace; kein Yin/Yang vor akzeptiertem Plan.

## P06 — Yin/Yang & Gate A

**Inputs:** P05 akzeptierter Modulplan, reale Framework-Templates. **Owner:** Specs-Handoffs und Genesis→Spec-Validierung. **Ausarbeiten:** 01 Template-Matrix, 02 Scope Decision Full/Compact/Direct, 03 Agent-1 Prompt, 04 Agent-2 Auftrag, 05 Yin Contract, 06 Yang Contract, 07 Language Rules, 08 Pairing, 09 Metadata/Trace, 10 Functional Core/Shell, 11 Gate-A Engine/Reports, 12 Repair/Approval. **Outputs:** Specification-Bundle-Schemas, Prüfkatalog, Repair-Report-Contract. **Gate:** fehlende Templates blockieren; semantischer Nachweis nicht durch Parser simulieren.

## P07 — Implementation Packages & Gate B

**Inputs:** P06 genehmigte Yin/Yang, genehmigter Package-/Work-Unit-Plan. **Owner:** Docs-Auftrag und AGENTS/CONTEXT/ACCEPTANCE-Prüfung. **Ausarbeiten:** 01 Package Baseline, 02 Primary/Supporting Slices, 03 Work Unit Frozen Plan, 04 externe Docs-Generator-Prompts, 05 Drei-Dateien-Ausgabecontract, 06 Bundle Split/Merge, 07 model-neutral Docs, 08 prompt variants/Index, 09 Gate-B Check Registry, 10 Dependency/Completion Signals, 11 Repair, 12 Approval/Freeze. **Outputs:** neutrale Implementation-Docs-Handoffs, Cross-Doc-Prüfregeln und Reports. **Gate:** Application schreibt keine Docs; keine Verschiebung/Erfindung von Work Units.

## P08 — Externe Tools, Handoff & Batch Processing

**Inputs:** P03/P04/P05–P07. **Owner:** Copy/ZIP/File/OS Share/Adapter-Transports, Fragmentbatch und Rückführung. **Ausarbeiten:** 01 manueller Transport, 02 Package ZIP/Index, 03 Adapter Capability Registry, 04 externe OS-/URI-/IPC-Handoffs, 05 Consent/Trust, 06 Chunking/Budget, 07 Batch-Manifests, 08 Fragment-IDs, 09 Partial Imports, 10 duplicate/stale handling, 11 Offline/Fallback, 12 Interoperability Tests. **Outputs:** Handoff-Protokolle, Adapter-API-Kontrakte, Batch-Validatoren. **Gate:** kein Run/Agent-Exec-Adapter-Privileg und keine feste Dritt-App-Integration.

## P09 — Spec-to-Code, Rückimport & Package-Abschluss

**Inputs:** P06/P07 Approved, P08 Handoff/Return-Contracts, P03 State. **Owner:** Gate C, Work Unit Evidence, Abschluss. **Ausarbeiten:** 01 Coding-Handoff, 02 Rückgabe/Provenienz, 03 statische Code-Konformität, 04 Contract/Test Evidence, 05 Failure/Repair, 06 Scope/Ownship Drift, 07 Cross-Package Dependencies, 08 per Unit Approval, 09 Package Aggregation, 10 Project Integration Gate, 11 Release Claim Limits, 12 Report/API. **Outputs:** Code-/Evidenz-/Gate-C-Verträge, DoD, Auditreports. **Gate:** `NOT_RUN` ≠ `PASS`, keine eigene Codeausführung, keine produktionsreife Behauptung ohne externe Tests.

## P10 — Security, QA & vollständiger Cross-Audit

**Inputs:** P00–P09 vollständig; keine verdeckten offenen Blocker. **Owner:** Security Cross-Phase, QA, negative Tests, Source/Requirements/Contract-Reconciliation und dokumentarischer Freeze. **Ausarbeiten:** 01 Threat Model, 02 ZIP Parser/Path Security, 03 Privacy & Consent, 04 Prompt/Model Injection, 05 Stale/Concurrency, 06 Offline & Adapter Failures, 07 Migration/Restore, 08 UI Accessibility, 09 Requirements Coverage, 10 Schemas/Trace, 11 Independent Cross-Audit, 12 Final Evidence & Freeze Decision. **Outputs:** vollqualifizierte Testmatrix, Audit-Findings, issue closure, normativer Final-Architecture-Freeze **nur wenn** alle Architekturblocker geschlossen. **Gate:** Runtime-Test- oder Implementierungs-Fertigstellung darf hier nicht vorgetäuscht werden.

## Abhängigkeitsgraph

```
P00 -> P01 -> P02 -> P03 -> P04 -> P05 -> P06 -> P07
                   P03/P04 -------------------------> P08
                         P06/P07/P08/P03 ----------> P09
                P01..P09 ---------------------------> P10
```

Die Reihenfolge folgt dem freigegebenen Phasenplan. Teilweise parallele Ausarbeitung kann dokumentarisch möglich sein, aber P08 benötigt konsistente Modelle aus P03/P04 und Handoffnormen aus P05–P07. P09 startet nicht vor Gate-A/B-Verträgen. P10 führt erst mit vollständiger Quellenlage zum Freeze. Wenn eine Fremdvorlage/-dependency fehlt, muss die betroffene Phase mit explizitem Blocker stehen bleiben; P00 kann weiterhin als Ausgangsarchitektur dienen.

## Format jeder Folgephase

`PHASE_ID`, `P00_BASELINE_SHA256`, `SOURCE_MANIFEST`, `OBJECTIVES`, `IN_SCOPE`, `OUT_OF_SCOPE`, `DEPENDENCIES`, `DECISIONS`, `REQUIREMENTS_COVERAGE`, `CONTRACTS`, `DATA_AND_STATE`, `UI_IF_APPLICABLE`, `VALIDATION`, `NEGATIVE_TESTS`, `OPEN_ISSUES`, `HANDOFF`, `AUDIT`, `NEXT_ALLOWED_PHASE`. Normative IDs dürfen nicht willkürlich neu vergeben oder auf einen anderen Owner verschoben werden. Endartefakt jeder Phase: versionierte Markdown-Dokumente/Schemas/Reports und nachprüfbare SHA-Liste, nicht bloß Chattext.
