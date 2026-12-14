---
id: ifa.p01.14
document_type: product_architecture
phase: P01
status: P01_DOCUMENTED_ARCHITECTURE
version: 1.0.0
p00_baseline_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
source_authority: P00_ARCHITECTURE_BASELINE_FROZEN
language: de
---

# P01.14 — P02–P10 Product-Contract-Handoffs und Non-Ownership

## P01 → P02: Onboarding und UI

**Must preserve:** Projektname, flexible Plattform-Mehrfachauswahl ohne Mobilepflicht, beliebige Modellprofile/Defaults, ein manueller vollwertiger Workflow, fünf Framework-Stufen + separate Gates, Fortschritt/Evidence/Approval getrennt. **Must deliver:** Screen-/View-Katalog, Keyboard-/Accessibility-/Error-State-Flows und UI-Statuslabels. **Must not decide:** agentenautomatische Ausführung oder fachliche Genesis-Bearbeitung.

## P01 → P03: Daten, IDs, Revision und State

**Must preserve:** Source bleibt unverändert; Approval/Verification/Delivery sind verschiedene Zustandsachsen; Stale-Impact anhand nachweisbarer Kanten; sichere atomare lokale Exporte. **Must deliver:** ID-/Ref-/Hash-/FK-Schemas, State Transition Tables, Persistenz-/Migration-/Restore-Verträge und Actor-Evidence. **Must not decide:** eine verpflichtende Cloud oder zentrale Identity-Plattform.

## P01 → P04: Provider/Modell/Prompt

**Must preserve:** beliebige selbst konfigurierbare Modelle/Provider, lokale Profile, Model- und Zielplattformtrennung, Default-Hierarchie, keine erneute Autorenschaft durch Promptformat. **Must deliver:** Versions-/Schema-Kontrakte, Claude-XML- und generische Formatprofile, sichere Escaping- und Token-/Size-Fallback-Regeln. **Must not decide:** Existenz eines Modells bloß aus Anzeigelabel.

## P01 → P05: Genesis bis Modulplan

**Must preserve:** fachliche Arbeit vollständig extern, autoritativer Genesis-Rückimport, erst Segmentation dann Modularization, explizite Modul-/Package-/Work-Unit-Ownership. **Must deliver:** Handoff-/Review-/Source-Link-Kontrakte bis zum genehmigten Plan. **Must not decide:** automatische fachliche Zerlegung durch Parser.

## P01 → P06: Yin/Yang und Gate A

**Must preserve:** echte Quellen-/Frameworktemplates, Full/Compact/Direct nach Risiko, separate Yin/Yang-Authority, semantischer Review. **Must deliver:** Spec-Pairing, Scope-/Language-/Trace-Regeln, Gate-A-Evidence und Repair. **Must not decide:** fachlichen PASS allein aufgrund formaler Dateien.

## P01 → P07: drei Implementation-Docs und Gate B

**Must preserve:** externe Erstellung von genau `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md` als modellneutrale authoritative Arbeitsunterlagen, ein Agentenaufruf pro Work Unit, Scope-/Owner-Boundaries. **Must deliver:** Drei-Dateien-Bundle- und Gate-B-Vertrag plus Promptvarianten/Index. **Must not decide:** pro Modell andere kanonische Documents.

## P01 → P08: Transporte und externe Tooladapter

**Must preserve:** Copy/ZIP/Einzeldateien vollständig, optionaler generischer Adapter und Batch-Handoff, expliziter Consent, Source-/Fragment-IDs. **Must deliver:** Transport-/Capability-/Consent-/Batch-/Partial-Return-Verträge. **Must not decide:** direkte Agentenjob- oder Build-Ausführung; keine Marken-/Providerpflicht.

## P01 → P09: Spec-to-Code und Package Close

**Must preserve:** externe Code-/Testausführung, nur vorhandene Evidence, genaue Unit-Autorisierung, getrennte Unit-/Package-/Project-Reports. **Must deliver:** statische Code-/Test-Evidenzformate, Gate C, Completion Signals, Integrationsnachweisgrenzen. **Must not decide:** „Test passed“ ohne tatsächlich vorhandene passende Evidenz.

## P01 → P10: Security und Gesamt-Cross-Audit

**Must preserve:** Quarantäne, Untrusted Input, ZIP-Schutz, Datenschutz/Consent, Offline, no-exec, Source-Hash, Anforderungen zu Tests. **Must deliver:** Threat Model, negative Tests, Accessibility-/Recovery-/Schema-/Lifecycle-Cross-Audit. **Must not decide:** allgemeine Produktionsreife aus Dokumentations-Audit.

## Freigabekette

`P00 -> P01 -> P02 -> P03 -> P04 -> P05 -> P06 -> P07` und `P08` nach konsistenten P03/P04/P05–P07, `P09` nach P03/P06/P07/P08, `P10` nach P01–P09. Fachlich unabhängige Teile können entworfen werden, dürfen aber fehlende normative Inputs nicht als fertig ausgeben. Keine späteren Phase wird durch dieses P01-Paket bereits erstellt.
