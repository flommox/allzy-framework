---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---


# P10 – Mandatory local/offline core path (YYSCC-INT-008)

## Contract P10-INT-008
Ein vollständig nutzbarer **lokaler Dateien-/stdio-Prozessweg** ist verpflichtend. Der YYSCC-Core muss Architektur-seitig weder eine zentrale Datenbank noch eine bestimmte Cloud noch ein Konto benötigen. Das heißt nicht, dass jede Prüfung überall offline ausführbar ist: bei fehlenden lokalen Toolchains/Runnern oder erforderlichen externen Testumgebungen lautet das Ergebnis ehrlich `UNSUPPORTED`/`UNKNOWN`/`BLOCKED`, nicht synthetischer `PASS`.

### Local execution reference
`spec_dir/` + `source_dir/` + `request.json` + `policy.json` + lokale Adapter → `cli-result.json`, unveränderter `verification-report.json`, `evidence-manifest.json`, optional Rendered Reports und Repair Envelope. Alle Ressourcenpfade bleiben workspacegebunden. `RunStore` kann vollständig im Arbeitsspeicher oder in einem lokalen freigegebenen Verzeichnis arbeiten; Reports können später exportiert werden.

### Zero default network & no login
- Outbound=DENY by default, kein Auto-Update, keine Telemetrie, kein erzwungener OAuth- oder SSO-Login, keine automatische Repo-/Log-Übertragung.
- Remote-Aktionen müssen separat und explizit opt-in unter Host-Autorisierung und P11-Privacy-Policy aktiviert werden. `network_required=true` Adapter darf ohne Freigabe nicht selektiert werden.
- Secret-Referenzen können lokal aufgelöst werden, aber Secrets selbst dürfen nicht in Report, stdout, stderr, SARIF, XML, HTML oder Bundle exportiert werden.
- Ein abrufbares Upstream-Dokument ist bei Offline-Betrieb nur dann nutzbar, wenn dessen vollständiger normativer Inhalt im lokalen Snapshot vorhanden und integritätsgeprüft ist; ein toter Link ist kein Beweis.

### Failure behavior
Unzureichendes RAM, kein AST-Adapter, fehlende Sandbox, fehlende Trust-Zeitquelle, verlorene Dateiberechtigungen, Read-only-Artefakte, unerreichbarer Netzwerkdienst oder Disk-full sind **explizite** Block- bzw. Utility-Fehler; kein Implizit-Fallback auf unsichere Cloud.

### Negative cases
Vendor-Account zum Start, hosted mandatory RunStore, automatische Source-Uploads, fehlende Unsupported-Reason, fehlerhafte lokale Dateipfade, Lazy-Download als scheinbar offline-ready.
