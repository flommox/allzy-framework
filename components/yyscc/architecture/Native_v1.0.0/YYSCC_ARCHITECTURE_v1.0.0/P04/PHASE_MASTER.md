---
phase: P04
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: GATE_ENGINE
---

# P04 – Master

## Auftrag und Stellung im Framework
P04 ist die **Conformance Engine & Decision Policies**-Architekturphase des unabhängigen Yin/Yang Spec-to-Code Conformance Checkers. Er prüft **nach** der Codeerstellung gegen eine autorisierte, fixierte Yin/Yang-Spezifikation. Sein Endergebnis ist ein eng gebundener Release-PASS oder BLOCKED samt Ursachen. Er implementiert weder die Spec noch patcht er Code, erstellt keine neuen Normen und erteilt keine externe Deployment-Freigabe aus eigener Macht.

Die Architektur ist allgemein, portable, lokal/offline-first ausführbar und unabhängig von Nutzersystemen: kein bestimmter Cloud-, IDE-, Compiler-, LLM-, Repository-, CI-, Betriebssystem-, SDK- oder Identitätsanbieter ist zwingend. Alle Framework-Nutzenden dürfen eigene Adapter mitbringen; austauschbare Prüfmechanismen ändern das normative Prüfkriterium nicht. Optionaler Remotebetrieb und optionale Modelle sind Consumer-Verantwortung. Der Prüfkern kennt keine proprietäre Produktimplementierung.

## Vorgegebener Authority-Stack
1. Benutzerentscheidungen dieses Vorhabens: unabhängiges Framework, striktes 100-%-Gate, getrennte Agentenimplementierung, maschinenlesbare Repair-Handoffs.
2. Unveränderte P00-Baseline mit Requirement-/Phasenregister, genau 13 Owner-Requirements in P04.
3. P01 Product Master und Boundary-Regeln.
4. P02 kanonisches Yin/Yang Source-/Lock-/Change-Modell, unverändert.
5. P03 Coverage-/Trace-/Applicability-Modell, unverändert.
6. P04 konkretisiert ausschließlich Orchestrierung, Aggregation, Run-/Policy-Zustand und externe Gate-Übergabe.
Kollidierende neue Ableitungen werden als Konflikt dokumentiert und nicht still zu einem neuen Upstream-Vertrag erklärt. P04 darf P05–P11 fachlich nicht vorwegimplementieren.

## Systemgrenze und Eigentümer
- P02 owns Spec-Inventar, Policy-Source und Revisionen; P04 liest autorisierte Lock-Referenzen.
- P03 owns vollständigen Pflichtnenner, Geltung, Trace, methodische Abdeckung; P04 konsumiert geschlossene Sets.
- P04 owns Task-Plan, Run-State, Übergänge, Statusaggregation, deterministic strict Decision und Gate-Handoff.
- P05 owns AST/static Verifier; P06 owns Sandbox/runtime Runner; P07 owns Semantik-/Cross-Contract-Review; P08 owns Trust/Evidence-Verifikation; P09 owns Repair-Loop; P10 owns CLI/CI/Exports; P11 owns Security Operations; P12 führt abschließenden Cross-Audit durch.

## Hauptablauf
`request => preflight => immutable baseline lock => closed inventory and DAG plan => scoped verification => evidence validation => deterministic aggregation => PASS | BLOCKED`. Vorzeitiger Blocker ist zulässig. Ein kompletter Blocked-Report weist fehlende/ungeprüfte Criteria nachvollziehbar aus; er darf sie nicht still verlieren. Laufzustände und logische Prüfstufen sind verschieden.

## Release-Geltung
`100 %` bedeutet: **100 % der anwendbaren, verpflichtenden und prüfbaren Kriterien in einer geschlossenen, autorisierten Scope-Baseline** sind mit gültigen Methoden, Revisionsbindungen und qualifizierter Evidence gedeckt. Das ist keine mathematische Behauptung globaler Programmfehlerfreiheit. Freigaben gelten nur für das angegebene Scope-/Digest-Tupel und eine vertrauenswürdige Policy. Beim Wechsel von Code, Spec, Policy, Toolchain, Umgebung, Prüffähigkeit oder Trust ist ein neuer Run bzw. eine regelkonform bewiesene Wiederverwendung notwendig. Die Entscheidung gilt nicht automatisch für neue Repositories, Deployments oder andere Umgebungen.

## Artefakte dieser Phase
Normative Contracts (13), detaillierte Zustands-/Preflight-/DAG-/Policy-/Aggregator-/Evidence-/Enforcement-Dokumente; acht lokale JSON-Schemas mit Positiv- und Negativfixtures; 104 geplante fachliche Szenarien (nicht auf Produktcode ausgeführt); vollständige P00–P03 Referenzarchive mit Hashpins; internes Cross-Audit plus archivinterner Selbsttest.
