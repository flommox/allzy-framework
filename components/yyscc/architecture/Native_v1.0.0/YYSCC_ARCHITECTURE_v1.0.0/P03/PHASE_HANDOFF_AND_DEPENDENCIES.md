---
phase: P03
status: ARCHITECTURE_FINAL_FROZEN
version: 1.0.0
owner_scope: Traceability & Coverage Engine
artifact_type: architecture_documentation
---

# P03 – Upstream- und Downstream-Handoff


## 1. Eingefrorene Quellen
P00 SHA-256 `e4870728abd5979e7eb738ed1808da5b2ab0392a53c2b09a80f79c47542faa78`;
P01 SHA-256 `33493c0da42e1e102f93829a1a38409d3f647d14135ed7c18b52f9a9e3e889b0`;
P02 SHA-256 `6c7229d07c374c4d290e5bb7059e563585ec6c3dc693f0c30bdfe0e1d0816db0`.
Alle drei Dateien sind byteidentisch im `P0X_REFERENCE/` eingebettet. P02 ist der direkte HARD-Vorgänger, P01 transitiv HARD, P00 immer HARD. Keine einzige Eltern-Datei wird in dieser Phase überschrieben.

## 2. Start-Gates
Prüfen, dass jede Parent-ZIP vorhanden, CRC/Manifest vollständig, SHA identisch, `ARCHITECTURE_FINAL_FROZEN` bzw. P00-Baseline-Freeze dokumentiert und P02 keine `BLOCKED_DEPENDENCY` hat. Fehlendes oder nur nominell vorhandenes Artefakt stoppt die Phase. `Final` im Namen allein ist kein Freigabenachweis.

## 3. P04 – obligatorischer direkter Consumer
Die P04 Gate Engine erhält `CoveragePlan`, `CoverageReport`, `ApplicabilityDecision`, `CapabilityMap`, `InventoryClosure`, `TraceGraph`, `TraceDiff` und `UnreferencedCodeFinding`. Sie muss folgende Blocker konsistent behandeln: SPEC_GAP/CONFLICT, unresolved applicability, invalid baseline, unsupported capabilities, missing mandatory Evidence, UNKNOWN, NOT_RUN, ERROR, FAIL, NO_APPLICABLE_CHECKS. P04 ist der einzige Owner für finale Run-State-Machine und Gate-PASS; P03 beansprucht nur Coverage-Teilberechnung.

## 4. P05–P08, P09, P10, P11
P05 (statisch), P06 (Runtime), P07 (Semantik) beantworten einzelne Prüfmethoden und liefern Evidence-Claims. P08 prüft deren Integrität, Provenienz, Reuse, Retention und Trust; erst danach darf P03 Coverage für ein reales Release mit `VERIFIED_PASS` rechnen. P09 erstellt reparierbare Findings und Repair-Handoffs, ändert nicht die Spec. P10 serialisiert Exporte/CLI/CI ohne zusätzlichen Normowner. P11 legt die Ausführungs-/Isolation-Sicherheitsbudgets fest. P12 darf nur auf reale FINAL-Phasen aller Vorgänger aufbauen.

## 5. Nicht definierte Vereinbarungen
Keine spezifische Programmiersprache/Graph-Engine, CI, LLM, SDK, Cloud, Identitäts- oder Storage-Plattform wird auferlegt. Das logische Schema ist die Norm; Implementierungstransports sind austauschbar. Spezifikationsänderungen erfolgen außerhalb von P03 in einem autorisierten P02-Revisionsprozess.

## 6. Nächste Phase
P04 – Conformance Engine & Decision Policies; erwarteter Name `YYSCC_P04_GATE_ENGINE_ARCHITECTURE_FINAL_v1.0.0.zip`. HARD: P00, P02, P03; P01 transitiv. Vor P04 werden aktuelle P00–P03 Pakete byte- und manifest-validiert; kein angenommener Abschluss ohne echte Artefakte.
