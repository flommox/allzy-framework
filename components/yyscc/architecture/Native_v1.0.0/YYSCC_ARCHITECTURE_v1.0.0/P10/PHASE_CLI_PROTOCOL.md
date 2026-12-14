---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---


# P10 – Public CLI & stdio (YYSCC-INT-001)

## Contract P10-INT-001
Die öffentliche Referenz-CLI heißt `yyscc`. Eine konforme Implementierung muss die fünf P00-Verben und die expliziten Langflags stabil implementieren; weitere Aliasformen sind optional. Keine Bash-Abhängigkeit; die Prozesssignatur kann an native Plattformen portiert werden.

```text
yyscc validate --request <request.json> --policy <policy.json>
yyscc verify --request <request.json> --policy <policy.json> --report <report.json>
yyscc report --input <report.json> --format json|sarif|junit|md|html --output <path>
yyscc handoff --input <report.json> --output <handoff.json>
yyscc inspect --input <report.json> --explain <contract-id>
```

### Operational semantics
- `validate`: Parse/Schema- und Policy-Preflight unter unverändertem Baseline-Lock; keine Codeprüfung, Status `VALID_INPUT | INVALID_INPUT | INDETERMINATE`, `gate_status=NOT_EVALUATED`; bei nicht vorhandener Source oder nicht überwachbaren Symbolen keine erfundene Vollständigkeit.
- `verify`: führt P04-Pipeline unter festem Release- oder Diagnostic-Scope aus. Standardmodus `release` nur bei vollständiger Freigabeanfrage; Host muss `mode` aus Request übernehmen; `--report` atomar an erlaubtem lokalen Pfad schreiben. `--mode` als optionale explizite Überschreibung ist nur bei autorisierter Policy und protokollierter Scopeänderung erlaubt.
- `report`: liest einen gültigen vorhandenen Originalreport; rendert nur nach erfolgreicher Herkunft-/Schema-/Baseline-Prüfung. Optionaler `--companion`-Pfad darf nicht auf fremde unbekannte Artefakte verweisen.
- `handoff`: verwendet normativen P09-Handoff als bereits erstellten Payload oder einen explizit autorisierten P09-Builder; Ausgabe selbst bewirkt weder Zustellung noch Ausführung.
- `inspect`: zeigt wortgetreu aus Reports/Source-Locks abgeleitete Diagnose; bei unbekannter Contract-ID Fehlermeldung, keine heuristische Erfindung.

### Prozessausgabe und Kanäle
- Standardmäßig: stdout ist eine **einzelne UTF-8 JSON-Response** gemäß `cli-result` (keine Fortschrittszeilen, keine Terminalfarben, kein Statusbanner); stderr enthält begrenzte, redigierte Diagnosehinweise ohne Gate-Autorität. Optional `--output-format human` nur als expliziter Modus und nicht für maschinelle CI-Auswertung.
- Jede Response: `schema_version`, `invocation_id`, `command`, `command_status`, `gate_status`, `exit_class`, `artifact_refs[]`, `message_code`, `baseline_ref` nullable, `warnings[]`. Keine Credentials, kein Base64-Source-Dump.
- stdin-Source `-` nur als **explizite** Eingabe bei einzelnen JSON-Streams; stdin/Datei dürfen nicht zusammen ungeprüft gemischt werden. UTF-8 strikt, Size-/Nesting-Limits. Ausgabe nie auf denselben Quellpfad oder dessen Elternverzeichnis überschreiben.
- Subprocess-Signale, Cancel/Timeout, Disk-full, ACL/PermissionError, Partial Writes und Broker-Crashes: kein 0-PASS, kein unvollständiger `PASS`-Report; Artifact-Commit atomar und prüfbar.
- Alle Pfade relativ zu einem autorisierten Workspace-Root oder expliziten Ausgabe-Root; Symlinks, `..`, Device-Files, UNC-/Drive-Roots und TOCTOU müssen unter P11-Security-Policy kontrolliert werden.

### Gate- / Utility Exit-Tabelle
| command_kind | kind / result | exitcode | release meaning |
|---|---|---:|---|
| VERIFY_RELEASE | `PASS` + P04-validiert | 0 | eligible for host gate |
| VERIFY_RELEASE | Contract/Spec/Coverage BLOCKED | 1 | no-go |
| VERIFY_RELEASE | schema/preflight/policy/trust BLOCKED | 2 | no-go |
| VERIFY_RELEASE | runtime/timeout/cancel BLOCKED | 3 | no-go |
| any | CLI-usage / unknown verb | 4 | no-go |
| UTILITY | successful validate/report/handoff/inspect | 0 | **not a release verdict** |
| UTILITY | semantically invalid input | 2 | no-go |
| UTILITY | I/O/runner fatal | 3 | no-go |

P00s `0 ⇔ Release-PASS` gilt **für Release-Verify-Ergebnisse**; Utility-0 darf nie als Konformität interpretiert werden. `command_kind` und `gate_status` sind daher zwingend für CI. Diagnose-Verify gibt auch bei erfolgreichen Einzeltests kein Release-PASS und kein `eligible_for_release=true` zurück.

### Negative contract tests
Unbekanntes Flag, leere Datei, fehlendes Policy-Lock, schreiben außerhalb Root, stdout mit ANSI-Logs, fehlendes Report-Artifact trotz Exit0, CLI-Alias-Only, `inspect` mit Phantom-Contract, falsches `--mode`, diagnostic Zero als Release-Freigabe, Vendor-Login-Pflicht.
