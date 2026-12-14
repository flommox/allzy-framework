---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---


# P10 – JUnit XML projection (YYSCC-INT-004)

## Contract P10-INT-004
JUnit XML ist **optional** und dient ausschließlich der Testansicht. Da es kein universell einheitliches vollständiges JUnit-Schema gibt, muss der Exporter sein konkretes Kompatibilitätsprofil dokumentieren. P06 test cases, Runtime-Oracle-Ergebnisse und P08-Qualifikationen werden als nachvollziehbare Testcase-Sichten abgebildet. P04-Gate und P03-Coverage bleiben in einem Companion-Manifest und werden weder aus `tests` noch `failures/errors/skipped` allein errechnet.

### Mapping rules
- Jeder physisch ausgeführte normativ erforderliche Test → ein `testcase` mit stabilem Test-ID, `classname` = neutraler Contract-/Scope-Pfad, `name` = Test-ID; kein lossy merging.
- Nachgewiesener Verstoß → `failure`; Runner-/Infra-/Trust-Fehler → `error`; `NOT_RUN`, `UNKNOWN`, nicht anwendbarer Test oder Capability-Lücke → `skipped` mit eindeutiger `reason_code`, niemals `success`. Nicht anwendbare Tests zählen nicht heimlich zum Pflichtumfang.
- Ein erfolgreicher Test ohne qualifizierte Evidenz darf nicht als positives Testcase ohne Kennzeichnung erscheinen: kennzeichne `error`/`skipped` entsprechend fehlender Attestation und Companion-Limitations.
- Attributes `tests`, `failures`, `errors`, `skipped`, `time` müssen aus den tatsächlich ausgegebenen Testcases konsistent berechnet werden; nicht durch vom fremden Runner angelieferte inkonsistente Counts.
- Messages und `system-out`/`system-err` werden escaped, redigiert, begrenzt. DTD, externe Entities, XInclude und ungeprüfte XML-Metadaten sind verboten. Negative Lesewege dürfen keine SSRF-/XXE-Aktionen auslösen.
- `properties` / companion enthalten `source_report_id`, Report-Digest, `run_id`, `baseline`, P08 EvidenceBatch-Refs, Export-Profil, Loss-Register und `gate_status` als **read-only** Copy mit Link zum Original.
- Nur Testprojektion; ein JUnit-Suite mit 100 % Tests `passed` kann dennoch `BLOCKED` sein, weil Coverage/Invariants/Spec-Konflikte fehlen.

### Negative cases
`skipped` als PASS behandelt; Report-PASS aus JUnit-0-Failures; fehlender companion; XML-injection mit Source-Snippets; Count-Inkonsistenz; importierte Test-XML als vertrauenswürdiger P08-Beleg ohne Qualifizierung.
