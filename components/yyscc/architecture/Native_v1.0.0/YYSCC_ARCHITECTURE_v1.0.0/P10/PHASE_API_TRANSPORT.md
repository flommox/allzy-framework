---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---


# P10 – Optional API, IPC & Transport-Neutrality (YYSCC-INT-009)

## Contract P10-INT-009
REST, gRPC, local sockets, stdin/stdout, Message Bus, OS-IPC und HTTP callbacks sind **optionale Hüllen** derselben maschinenlesbaren P00/P04/P08/P09-Operationen. Der Checker-Core definiert semantische Verben; ein Transport darf keine neue Pflichtauthentifizierung, proprietäre Feldnamen oder unterschiedliche Gate-Regeln etablieren.

### Public logical operations
- `ValidateRequest`: Input `VerificationRequest` + Policy-Ref; Output `OperationEnvelope` mit preflight status `VALID_INPUT | INVALID_INPUT | INDETERMINATE` und **kein** Gate-PASS.
- `Verify`: Input gesperrte Request-/Policy-Refs; Output Report-/GateDecision-/Evidence-Refs; synchrone Antwort oder persistierbarer Job-Handle, identische Statusmodellsemantik.
- `GetReport`, `GetArtifact`, `RenderReport`, `InspectContract`: read-only; Autorisierung und sensitive field-level Redaction durch Host.
- `ExportHandoff`, `SubmitExternalResponse`, `StartRecheck`: P09 Handoff-/Response- und Recheck-Payloads; keine behauptete Agentenreparatur.
- `ProbeAdapter`: P00-Descriptor + P10 Probe Result; ohne versteckte privilegierte Nebenwirkungen.

### Envelope & idempotency
Jede Operation enthält `schema_version`, `operation_id`, `operation_kind`, `idempotency_key`, `request_digest`, `caller_scope_ref`, `input_refs`, `expected_baseline`, `auth_context_ref` (nullable), `deadline`, `max_response_bytes`. Response enthält `status`, `result_refs`, `error_code`, `retryable`, `observed_at`, `run_id` (nullable), `gate_status` optional und `limitations[]`. Idempotency-Key wird mit Caller-Scope/Operation/Digest gebunden; gleicher Key mit anderem Digest ⇒ `IDEMPOTENCY_CONFLICT`, keine Doppelausführung; Replay von verändertem Handoff verboten.

### Host trust boundary
- Authn/Authz ist externe Host-Verantwortung. Keine globale eigene Nutzer-DB; `auth_context_ref` wird vom Transporthost auf vertrauenswürdige Claims geprüft, nicht aus einem frei wählbaren Payload-String autorisiert.
- Alle remote transports benötigen explizites Host-Opt-in, Transportverschlüsselung, Timeout-, Rate-/Size-Limits, Redaction-, Logging- und Egress-Policy. Die genaue kryptografische Operationalisierung gehört P11.
- Gleiches semantisches Fehlerinventar für lokale und Remote-Verwendung: `INVALID_REQUEST`, `VERSION_UNSUPPORTED`, `NOT_AUTHORIZED`, `IDEMPOTENCY_CONFLICT`, `BASELINE_MISMATCH`, `CAPABILITY_MISSING`, `TIMEOUT`, `TRUST_UNQUALIFIED`, `INTERNAL_ERROR`.
- `202 Accepted` oder RPC `OK` ist **Operation-Accepted**, kein `PASS`. Async completion muss den finalen P04-Bericht liefern; stale events werden nicht als aktuelle Prüfung interpretiert.

### Negative cases
API-`OK` wird Release-PASS, falsche Auth-Claims aus Userbody, wiederverwendeter Key mit anderem Payload, harte Vendor-/Cloud-Anmeldung, Retry-Doppelausführung, hostlose Remote-API mit offenem Egress, Timeout zu PASS.
