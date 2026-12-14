---
phase: P09
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
owner_scope: REPAIR
normative_scope: normative_public_data_shapes
---

# P09 – Schema Registry, Normativität und Prüfschichten

## Vertragsschemas

Alle P09-Schemas nutzen JSON Schema Draft 2020-12. Die drei relevanten P00-Anker bleiben **byteidentisch** unter `UPSTREAM_SCHEMA_SNAPSHOTS/P00/` erhalten und werden über ihre unveränderten URN-IDs für lokale Validierung registriert. P09 referenziert in `repair-envelope` den P00-RepairHandoff und definiert keine konkurrierende, still veränderte Nachfolgespezifikation.

- `finding-detail` — `urn:yy:scc:p09:finding-detail:v1`: P09 diagnostic metadata; P00 Finding remains unmodified
- `recheck-plan` — `urn:yy:scc:p09:recheck-plan:v1`: Diagnostic versus full release plans; P04 retains gate authority
- `repair-envelope` — `urn:yy:scc:p09:repair-envelope:v1`: P09 immutable companion of unmodified P00 RepairHandoff
- `repair-attempt` — `urn:yy:scc:p09:repair-attempt:v1`: Immutable record of one external repair episode step
- `loop-policy` — `urn:yy:scc:p09:loop-policy:v1`: Explicit authorized finite loop budgets
- `loop-state` — `urn:yy:scc:p09:loop-state:v1`: Append-only derived repair loop state (no release decision)
- `regression-diff` — `urn:yy:scc:p09:regression-diff:v1`: Complete Before/After finding comparison with snapshot alignment
- `dispute-record` — `urn:yy:scc:p09:dispute-record:v1`: Review of possible false positives/negatives without gate bypass
- `delivery-receipt` — `urn:yy:scc:p09:delivery-receipt:v1`: Transport receipt does not prove a repaired implementation
- `agent-response` — `urn:yy:scc:p09:agent-response:v1`: Untrusted external agent claims; never gate status
- `redaction-record` — `urn:yy:scc:p09:redaction-record:v1`: Records sanitation without storing original secret values
- `triage-batch` — `urn:yy:scc:p09:triage-batch:v1`: Triage readiness including hard-blocking preflight errors

## Mehrstufige Prüfung

1. **JSON-Syntax**: vollständig lesbar, UTF-8, wohldefinierte Felder und Typen.
2. **Schema**: jedes P09-Objekt erfüllt das eigene Schema, P00-Teile zusätzlich die eingebundenen unveränderten P00-URNs. `additionalProperties:false` in normativen Austauschobjekten verhindert stilles Einschleusen von Autoritätsfeldern.
3. **Semantik / Cross-Object**: Report-/Handoff-Run und Baseline identisch; Rollen und Klassifikation korrekt; fehlende Evidence nicht als qualifiziert; diagnostischer Recheck niemals PASS; loop terminal bei Limits; alle echten Findings und Recheck-Targets rückverfolgbar.
4. **Trust / Runtime**: echte Quellbytes, Schlüssel-/Revocation-Checks, Empfängerberechtigungen, externe Agentenaktionen und Laufzeit-Tests sind außerhalb des reinen Architekturvalidators und verbleiben bei P04/P08/P10/P11.

JSON Schema kann beispielsweise `payload_digest == sha256(canonical_payload)` oder Report-/Finding-Referenzgleichheit nicht garantieren. Diese Regeln werden semantisch geprüft und als eigenständige Testfälle spezifiziert. Synthetische Daten sind kein realer Evidence-Beweis.
