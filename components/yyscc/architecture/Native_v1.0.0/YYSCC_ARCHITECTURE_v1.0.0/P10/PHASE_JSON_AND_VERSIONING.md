---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---


# P10 – JSON Canonical Contract & Versioning (YYSCC-INT-002)

## Contract P10-INT-002
Die **vollständigen unveränderten** P00-Schemas `schemas/verification-report.schema.json`, `.../verification-request.schema.json` und `schemas/evidence-manifest.schema.json` sind normative Austauschquellen. P10 führt die *Envelope*-Familie `cli-result`, `report-projection`, `export-bundle` ein, ohne Quellfelder umzubenennen, zurechtzustutzen oder die P04-/P08-Autorität zu duplizieren. Ein P04-GateDecision ist eine eigene prüfbare, referenzierte Ressource, die nicht aus SARIF oder JUnit zurückgerechnet werden darf.

### Canonical source / snapshot
- Voller `VerificationReport` wird anhand seiner `schema_version`, `report_id`, `run_id`, `baseline` und `evidence_manifest_ref` gegen P00 und P08 geprüft; Referenzen nur auf qualifizierte belegte Artefakte. Fehlende Pflichtkriterien oder leere Findungslisten mit blockierendem Gate ergeben keinen automatisch rekonstruierten PASS.
- JSON ist UTF-8, keine JSON5-Kommentare, NaN/Infinity, duplicate keys, implizite Python-/JavaScript-Null-Koerzierung oder unendliche Zahlen. Canonicalization für Hashes muss gemäß explizit versionierter Canonicalization-Policy erfolgen (nicht willkürliches `json.dumps`). Die P02/P08 Bindungen bleiben Normquelle.
- `source_digest` bezeichnet Hash der qualifizierten kanonischen **Quellbytes**, `source_baseline` die Spezifikations-/Code-/Policy-/Environment-Digests; jeder Adapter muss exact source binding beweisen.
- Jede Projektion bekommt `projection_id`, `output_format`, `report_ref`, `source_sha256`, `source_schema_version`, `baseline`, `losses`, `companions[]`, `redaction_status`, `is_authoritative=false`.

### Schema lifecycle
`schema_version` = SemVer in `major.minor.patch`. Gleiche Major erlaubt nur additive optionale Felder oder ausdrücklich versionierte Extensions; Umbenennung/Entfernung, Änderung von Enumsemantik, veränderte Gate-Bedeutung oder Default-/NULL-Semantik = Breaking und neue Major. Consumer müssen bekannte Felder und Extensions unterscheiden, unbekannte kritische Contractfelder fail-closed behandeln. Downgrade braucht explizite unabhängige Kompatibilitäts- und Nachweisprüfung; es gibt kein stilles Fallthrough auf ältere Formate. P10 darf keine P00-`schema_version` hochsetzen.

### Migration / unknown fields
Für echte Migration wird Source-Digest, Zielversion, Migrationskennung, feldweiser Loss-/Semantic-Diff, Revalidate-Status, Original-Ref und verantwortliche Autorität gespeichert. Ein nicht migrierbares Pflichtfeld blockiert. `extensions` sind nur mit offenem Namespace und deklariertem Degrade-Verhalten zulässig. Unbekannte `gate_status`, `trust_status` oder Criterion-Statuswerte gelten als `UNKNOWN/BLOCKED`, selbst wenn Parser sie intern akzeptieren könnte.

### Authority separation
- `command_status=SUCCESS` bestätigt höchstens den Erfolg einer Utility-Operation.
- `projection_status=RENDERED` belegt höchstens fertige Ausgabe.
- `verification.gate_status=PASS` wird ausschließlich aus P04/P08 akzeptiert und darf nur bei `mode=release`, gültiger Binding-Closure und vollständiger Pflicht-Coverage weitergegeben werden.

### Negative contract tests
Unknown Major ohne Migration, frischer Report mit alten Evidence-Refs, JSON-Duplicate-Key, Verlust von Baseline, Print-View zu canonical-source umetikettieren, fehlendes `losses`-Inventar, Downcast von `UNKNOWN` auf `PASS`, `string PASS` ohne Gate-Signatur.
