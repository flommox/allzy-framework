---
id: ifa.p00.08_implementation_documents_and_gate_b
title: "P00.08 — Implementation-Docs-Handoff, AGENTS / CONTEXT / ACCEPTANCE und Gate B"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.08 — Implementation-Docs-Handoff, AGENTS / CONTEXT / ACCEPTANCE und Gate B

## Autorenschaft und Scope

**Verbindlich:** `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md` werden inhaltlich **von einem externen KI-Agenten** aus den bereits freigegebenen Yin/Yang-Verträgen, Work-Unit-/Package-Planung und Referenzpaketen erstellt. Die Application schreibt diese drei Dokumente nicht, auch nicht „automatisch“ aus Mustern. Sie bereitet nur ZIP/Copy-Prompt, Template-/Quellanhänge, Ausgabecontract und Modellvarianten vor; sie importiert, normalisiert zulässige Transporthüllen und prüft die Ergebnisse.

Ein älteres, praktisch erprobtes Muster erstellte je Package ein Bundle mit **genau drei logischen Nutzlasten in folgender Reihenfolge**: `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md`. Ein Container `.md` mit `## FILE:`-Abschnitten ist zulässiger **Transport**, sofern die einzelnen Inhalte verlustlos extrahiert werden können. Nicht jeder Package-Bundle muss technisch drei separate Dateien im Agent-Rücklauf sein; logische Trennung und Validierbarkeit sind Pflicht. Keine vierte fachliche kanonische Nutzlast in diesem dreiteiligen Container; Handoff-Index und Manifest sind äußere Transportartefakte.

## AGENTS.md — festes Execution-Manifest

Mindestens: Package-ID/Name/Wave/Rolle, unveränderliche Scope-/Guard-Grenzen, Primary/Supporting Ownership, Prerequisites, Work-Unit-IDs/Namen/Order/Parallel Groups, `Consumes`, `Provides`, `Must Not Change`, Quellautorität, zulässige/unerlaubte Aktionen, Testkategorien, Completion Signals, Integration Boundary, Abbruch-/Blockerregeln. Normative Regel aus dem wiedergefundenen Package-Kontrakt: **Ein Implementierungsaufruf wählt exakt eine ausdrücklich benannte Work Unit**. Keine implizite Ausführung anderer Units. Kein eigener Scope-Rewrite.

## CONTEXT.md — minimal kompletter Kontext

Mindestens: Authority- und Phase-Boundary, Package-Zweck, Primary-/Guard-/Supporting-Contracts, Consumption-Only-Grenzen, relevante Yin Domain-Intention und Yang Technical Contract Slices, Invarianten, relevante Failure-/Recovery-/Security-/Offline-/Sync-Regeln, Quelle+Revision+Hash, Dependency/Handoff-Map, Work-Unit-Context-Map, unresolved references. Es ist **kein Dump des gesamten Projektarchivs**, aber darf keine für das Package zwingende Vertragspassage weglassen. Supporting-Contract bleibt konsumiert, nicht sekundärer Owner. Keine neue Produktbedeutung erfinden.

## ACCEPTANCE.md — prüfbare Definition of Done

Mindestens: `PACKAGE_ACCEPTANCE`, für **jede** Work Unit Completion Signal, Required Test Categories, Pre-Conditions, Input-/Output- und Handoff-Checks, `Must Not Change`, Ownership-Boundary, Security/Failure-/Recovery-/Compatibility-Testpflichten aus Quellen, Cross-Package-Prerequisite- und Integrationssignale, Final Gate. Kriterien müssen aus Source und bereits freigegebenen Verträgen abgeleitet werden; keine willkürlichen neuen Funktionen oder unerfüllbaren Nachweise.

## Modelldarstellung

Alle drei Kanon-Dateien sind **modellunabhängig**. Für ein Package mit zwei bevorzugten Agenten entstehen z. B. `prompts/profile-a.md` und `prompts/profile-b.md` plus `HANDOFF_INDEX.md`, der passende Promptvariante und Inhalt benennt. **Nicht** zwei inhaltlich divergente AGENTS-/CONTEXT-/ACCEPTANCE-Sätze. Format und Sprache der Agenten-Anweisung dürfen je Provider variieren; fachliche Regeln, Work-Unit-IDs, Akzeptanzwerte und Quellrevision bleiben gleich.

## Gate B: Prüfung vor Implementation

B1: erwartete drei logische Dateien vollständig und parsebar. B2: Package-ID, Work-Unit-ID-Liste und Count mit genehmigtem Plan identisch; keine neue/gelöschte/verschobene Work Unit. B3: Scope/Ownership/Grenzen und Vererbungsbeziehungen stimmen mit Yin/Yang überein. B4: AGENTS enthält alle verbindlichen Prerequisites, Work-Unit-Coverage und `Must Not Change`. B5: CONTEXT enthält alle referenzierten Primary-Slices und ausschließlich notwendigen Supporting-Slices mit hashes. B6: ACCEPTANCE deckt alle Completion Signals, Testkategorien und Handoff-Grenzen ab, ohne Quellenlosen Inhalt zu erfinden. B7: Modellprofile wirken ausschließlich auf Prompt-/Handoffvarianten, nicht auf kanonische Dateien. B8: unresolved/open Source-Fakten klar markiert. B9: menschlicher Review, wo fachliche Semantik nicht deterministisch belegbar.

## Gate-B-Ausgänge

`DOCS_APPROVED` nur bei Prüfergebnis `pass` + freigegebener Source-Revision + vollständiger Work-Unit-Liste + geklärten Pflichtfragen. `DOCS_NEEDS_REVIEW` für semantische Ungewissheit. `DOCS_FAILED` für objektive Lücken und Konflikte. `DOCS_BLOCKED` für unvollständige Yin/Yang/Plan-/Template-Quellen. Eine bestandene B-Prüfung ist **keine** Code-, Release- oder Integrationsfreigabe.

## Post-Approval

Nach Freigabe der drei Docs erzeugt App aus ihnen und Yin/Yang einen **Code-Agenten-Handoff** für genau eine Work Unit. Der externe Agent kann später mit anderem Modell arbeiten, ohne dieses DOCS-Gate neu zu schreiben; falls sich jedoch fachliche Quelle/Work-Unit-Grenze ändert, wird B revisionsabhängig `STALE`, und ein neuer Review erforderlich.
