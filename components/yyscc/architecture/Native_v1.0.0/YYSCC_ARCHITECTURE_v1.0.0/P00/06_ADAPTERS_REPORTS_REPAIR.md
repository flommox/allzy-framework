---
id: yy.scc.p00.adapters-repair
kind: public-interface-baseline
status: P00_BASELINE_FROZEN
version: 1.0.0
---

# P00 – Öffentliche Schnittstellen, Exporte, Agenten-Feedback und Repair Loop

## 1. Unabhängige Ports statt proprietärer Systeme
Die Architektur trennt einen deterministischen, generischen Conformance-Kern von verschiedenen austauschbaren Ports. Die Namen bezeichnen **öffentliche logische Verträge**, keine verbindlichen Klassen in einer festgelegten Sprache:

| Port | Ein-/Ausgabe | Trust-/Failure-Verhalten |
|---|---|---|
| `SpecificationReader` | `SpecSourceRef → CanonicalContractSet` | unbekannte/inkonsistente Normen → `SPEC_GAP` |
| `ArtifactSnapshotReader` | `ImplementationRef → CodeSnapshotManifest` | keine unerkannten Moving Targets |
| `TraceResolver` | Contract-/Code-/Test-Refs → typisierte Kanten | fehlende Pflichtkante → Blocker |
| `CapabilityRegistry` | Adapter-Manifest + Probe → deklarierte Verifierfähigkeit | kein Upgrade von `unsupported` zu PASS |
| `StaticVerifier` | Snapshot + Contract-Scope → Evidence/Findings | Befunde mit reproduzierbarem Proof |
| `RuntimeExecutor` | explizit genehmigter Testplan → Execution Attestation | Isolation/Egress/Timeout/Runner-Error |
| `SemanticReviewer` | redigierter, bewusst gewählter Kontext → Advisory Findings | kein autonomer Gate-PASS |
| `EvidenceVerifier` | Artefakte/Claims/Trust roots → validierte Evidence | unbestätigte Claims nicht entscheidend |
| `GateReducer` | Pflichtinventory + Criterion Results → `PASS/BLOCKED` | möglichst pure/deterministisch |
| `ReportRenderer` | gültiger Report → JSON/SARIF/JUnit/MD/HTML | verlustbehaftete Views kenntlich machen |
| `HandoffTransport` | `RepairHandoff` → Datei/stdout/API/Callback | kein Agent oder Transport zwingend |
| `RunStore` | Run-ID, Artefaktrefs, History → Persistenz oder in-memory | keine verpflichtende Cloud/DB |

Eine konkrete Implementierung kann mehrere Ports in einem Prozess bündeln. Ein Adapter kann eine oder mehrere `capabilities` anbieten, darf aber keine unerklärten zusätzlichen Normen hinzufügen.

## 2. Adapter-Manifest und Capability-Selection
`schemas/adapter-descriptor.schema.json` definiert: `adapter_id`, `adapter_version`, `schema_version`, `kind`, `capabilities[]`, `supported_languages[]`, `input_formats[]`, `output_formats[]`, `execution_mode`, `trust_tier`, `isolation_requirements`, `network_required`, `supported_schema_versions[]`, `side_effects[]`, `timeout_policy`.

- **Capability Probe:** tatsächliche Funktionen, Environment-Kompatibilität, Plattformversionen und erforderliche Credentials (nur als Existenzreferenzen) prüfen; fehlende Credentials werden weder geloggt noch automatisch beschafft.
- **Selection:** Priorität zuerst erforderliche Capability/Vertrauen/Compatibility, dann Policy-Präferenz, dann deterministischer Tie-Breaker; der bloße Adaptername ist kein Qualitätsbeleg.
- **Trust:** lokale Tools sind nicht automatisch vertrauenswürdig, Cloudprovider nicht automatisch unzulässig; Trust entsteht durch Policy/Attestation/Isolation und autorisierte Datenfreigabe.
- **Unsupported:** Keine andere Sprache in AST vortäuschen, sondern `UNKNOWN` mit `missing_capabilities` zurückmelden.
- **Lifecycle:** Installation/Update/Remove sind Host-Aufgaben, keine Checker-Core-Berechtigung; Versionswechsel invalidiert reusability, falls Semantik/Trust betroffen.

## 3. CLI (öffentlicher Vertrag, nicht Implementierungssprache)
Eine konforme CLI **muss** semantisch folgende Befehle abdecken; Flag-Schreibweisen sind im öffentlichen v1.0.0 CLI-Contract zu fixieren:
```
yyscc validate --request <request.json> --policy <policy.json>
yyscc verify   --request <request.json> --policy <policy.json> --report <report.json>
yyscc report   --input <report.json> --format json|sarif|junit|md|html --output <path>
yyscc handoff  --input <report.json> --output <handoff.json>
yyscc inspect  --input <report.json> --explain <contract-id>
```
Dies sind **Spezifikationsbeispiele**, keine Behauptung über existierende Executables. Die CLI kann zu Beginn ohne Server laufen. Kein impliziter `push`, `upload`, `deploy`, `apply`, `fix`-Befehl.

**Exitcode-Konvention (v1-Ausgangsvertrag):** `0` ausschließlich `gate_status=PASS`; `1` `BLOCKED` durch Contract-Fail/Coverage/Spec-Konflikt; `2` `BLOCKED` durch Preflight/Schema/Policy/Trust-Fehler; `3` `BLOCKED` durch Ausführungsfehler/Timeout/Cancel; `4` CLI-Bedienungsfehler. Container-/Shell-Abbruchcodes außerhalb dieser Werte dürfen von CI nicht als PASS behandelt werden. Begleitender JSON-Report ist authoritative, wenn kompatibel und validiert.

## 4. JSON als kanonischer Export
`VerificationReport` ist das normative Maschinenformat. Er enthält mindestens:
- `schema_version`, `report_id`, `run_id`, `parent_run_id` optional, `created_at`, `gate_status`, `block_reasons[]`, `mode` (`release` vs `diagnostic`);
- `baseline` mit `spec_digest`, `code_digest`, `policy_digest`, `tool_digest`, `environment_digest`;
- `counts` und `criterion_results[]` einschließlich aller anwendbaren Pflichtkriterien, Trace-Refs, Evidence-Refs und Status;
- `findings[]` mit `contract_id`, Klasse, Nachweisstärke, Erwartung/Ist/Limitations und relevanter Source-Position;
- `coverage` mit Denominator, Anwendbarkeit und Statusgründen;
- `evidence_manifest_ref` und `limitations[]`.

Eine Reportdatei gilt erst dann als **prüfbar**, wenn ihr Schema valide, ihr vollständiger Pflichtumfang rekonstruierbar und ihre Evidence-Referenzen überprüfbar sind. Jede exportierte View muss maschinenlesbar auf den JSON-Ursprung und seine Fingerprints zurückverweisen.

## 5. Ergänzende Exporte
**SARIF:** Positionen/Findings/Severity/Rule-ID in standardisierte Static-Analysis-Darstellung mappen. SARIF kann nicht allein die ganze Trace-/Evidence-/Gate-Algebra garantieren; `properties` oder companion JSON referenzieren die übrigen Felder. Nicht ausdrückbare Felder offen ausweisen.

**JUnit XML:** Test-Suites und Testcases inklusive Failure/Error/Skipped mappen; Report-Gate-/Spec-Digest muss als Companion Manifest verfügbar sein. `skipped` ist nicht `PASS`.

**Markdown:** lesbare Management- und Developer-Sicht mit Status, Blockern, Findings, Source-Verknüpfung und Wiederholungsschritten. **HTML:** gleichwertige sichere Darstellung, grundsätzlich statisch, ohne remote Skripte und mit escaptem Source-/Agententext. Visuelle UI ist optional; die CLI + maschinenlesbaren Reports sind die unverzichtbare Baseline.

**Export-Policy:** standardmäßig lokal; kein ungefragter Upload, keine unbekannte Telemetrie, keine Weitergabe sensibler Sourceinhalte; optionales Teilen ausschließlich über vom Nutzer/Host aktiv konfigurierte Adapter und Redaction.

## 6. Repair Handoff: externer Agent bekommt präzise, falsifizierbare Aufgaben
`schemas/repair-handoff.schema.json` spezifiziert einen transportneutralen Handoff:
- `handoff_id`, `source_report_id`, `run_id`, `baseline`, `target_role` (`implementation_agent` | `contract_owner` | `infrastructure_operator` | `human_reviewer`), `status`, `issues[]`, `constraints[]`, `recheck_plan`.
- Pro Issue: `finding_id`, `contract_id`, `classification`, `severity`, `expected`, `observed`, `evidence_refs`, `source_locations`, `repair_guidance` und `verification_after_fix` (konkrete Test-/Contract-IDs).
- Ein Reparaturtext beschreibt das Ziel und die Verletzung, nicht blind eine möglicherweise unsichere Codeänderung. Falls nur Heuristik oder AI-Vermutung vorliegt, steht `classification=REVIEW_REQUIRED` statt einer erfundenen Root Cause.
- Für `SPEC_CONFLICT`/`SPEC_GAP` ist `target_role=contract_owner`; kein Coding-Agent erhält den Auftrag, den Normkonflikt durch Spekulation im Code „zu beheben“.
- Für Runner-/Trust-Probleme ist `target_role=infrastructure_operator`; nicht jede Blockade ist ein Implementierungsbug.

### Beispiel (illustrativ, nicht real geprüft)
> Vertrag `auth.lockout` fordert eine 15-Minuten-Sperre nach fünf Fehlversuchen; ein vertrauenswürdiger statischer+Runtime-Test belegt einen Zehn-Versuche-Schwellenwert. Das Finding enthält Originalkontrakt, tatsächliche Code/Runtime-Proof-Referenz, exakte Regressionstests und `repair_guidance`. Nur bei realer Evidence ist `FAIL` gerechtfertigt. Ein erfundener Dateiname/Zeile darf nicht als Finding-Proof ausgegeben werden.

## 7. Repair-Lifecycle
```
BLOCKED report → CLASSIFY → PREPARE_HANDOFF → SENT/EXPORTED
→ EXTERNAL_FIX → NEW_CODE_REVISION → DIAGNOSTIC_RECHECK
→ [NEW_FAILURES | STILL_BLOCKED | READY_FOR_FULL_VERIFICATION]
→ FULL_RELEASE_VERIFICATION → PASS or BLOCKED
```
`RepairHandoff` ist append-only nach Export; spätere Korrekturen erzeugen eine neue Payload-Version mit `supersedes`. Der Checker darf ein Feedback transportieren und Recheck anstoßen, aber keine Agentenaktion als Erfolg behaupten, bevor ein neuer gültiger Report vorliegt.

### Loop Guard
Verschiedene Konflikttypen separat zählen: `same_finding_fingerprint`, `new_regression`, `no_progress`, `flaky_evidence`, `spec_drift`. Abbruch bei Budgetüberschreitung und Übergabe an Reviewer. Die Standardlimits sind per Projektpolicy explizit, nicht aufgrund von Werktarifen oder verdeckter Cloudquota festgelegt. Ein bewusstes neues Vertragsrelease setzt den Scope nachvollziehbar zurück, nicht den Auditlog.

## 8. API/IPC und CI/CD
REST, gRPC, lokale IPC, stdin/stdout, Dateien, Unix-Sockets oder Hooks sind **optionale Transportadapter**. Das normative Datenmodell bleibt identisch. Jede optional implementierte API braucht versionierte Felder, Authn/Authz des Hosts, Idempotency-Key, Input-Limits, Timeouts, Eventtypen und Retry-Semantik; keine neue zentrale Identity-Datenbank als Voraussetzung. Ein CI-Anbieter erhält Status, Artifact-Refs und Exitcode; er entscheidet selbst über Branch-/Merge-/Release-Blocking. Ein CI-Bypass außerhalb des Checkers ist im Audit als Integrationsrisiko auszuweisen.

## 9. Sichere Fehlerbehandlung
CLI- und Report-Felder sind nicht vertrauenswürdig. Source-Snippets, Agententext, YAML/JSON-Payloads, Dateinamen, XML und HTML werden begrenzt, geescaped und niemals direkt als Shell-Args oder ausführbare Templates interpoliert. Path-/URI-Referenzen bleiben an den geprüften Workspace-Root gebunden; Binär-/PII-Inhalte werden nur per Hash/Pointer referenziert.
