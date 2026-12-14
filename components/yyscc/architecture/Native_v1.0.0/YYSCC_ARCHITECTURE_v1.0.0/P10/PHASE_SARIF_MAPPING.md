---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---


# P10 – SARIF 2.1.0 projection (YYSCC-INT-003)

## Contract P10-INT-003
SARIF ist ein **optionaler** statischer Findings-Export im öffentlich definierten SARIF-2.1.0-Format, niemals vollständige Verifikation. Der JSON-Report und sein Manifest bleiben maßgeblich. P10 spezifiziert nur Mapping, nicht die Testung des SARIF-Standards durch eine produktive Engine.

### Mapping table
| P00/P04/P09 Quelle | SARIF Ziel | Pflichtbehandlung |
|---|---|---|
| Finding `contract_id` / stable rule | `runs[].tool.driver.rules[].id` und `results[].ruleId` | stable ID, collisions reject |
| Finding `classification`, `severity` | `results[].level`, `properties.classification` | dokumentierte Severity-Umrechnung, keine loss-free Behauptung |
| `expected`, `observed`, `limitations` | `message.text` / `properties` | kürzen nur mit Loss-Markern, escaping und Redaction |
| `source_locations` | `physicalLocation.artifactLocation.uri`, `region.startLine/startColumn` | nur echte lokalisierte, workspacegebundene Positionen; sonst `locations=[]` und loss |
| `finding_id`, `run_id`, `baseline`, `evidence_refs` | `properties.yyscc.*` + Companion JSON | sekundärer Pointer, kein Ersatz für Original |
| `gate_status`, Coverage, Trust, no-evidence reasons | Companion Manifest + ProjectionRecord.losses | nie nur aus `results.length` ableiten |

### Normative rules
- SARIF `result.kind` und `level` dürfen `UNKNOWN`/`REVIEW_REQUIRED` nicht in bewiesene Fehler umbenennen. Advisory Findings klar als `note` + `properties.proof_tier=advisory`; die originale Klassifikation bleibt unberührt.
- URI-Normalisierung verhindert Traversal, Host-Dateienexfiltration, absolute private Pfade, referenzierte Remote-Locations und gefährliche URI-Schemata. Relative Locations sind nur im freigegebenen Workspace interpretierbar; source map enthält Lock-Digest.
- Duplikate: Eindeutiger Rule-Key (`contract_id` + revision + finding-kind) und stable `finding_id`; mehrere Beobachtungen dürfen nicht fälschlich zusammengefasst werden.
- Fehlende Sourcepositionen werden nicht erfunden. Incomplete/unsupported Mapping benötigt `losses[]`, `partial=true` und einen pointer auf das Canonical JSON. Format `sarif` ist nur dann erfolgreich exportiert, wenn Encoding, referenzierte Rule-IDs und referenzierte Original-Digests validiert wurden.
- SARIF-Resultate unterdrücken keine `BLOCKED`-Gründe und dürfen nie Branch-Gates allein durch „0 Results“ grün schalten.

### Negative cases
SARIF ohne Companion bei fehlender Gate-Semantik, `UNKNOWN` → `error` als formal proven, ungesicherte absolute Source-URI, fehlende `baseline`-Bindung, UI-SARIF-Reimport als canonical gate, unaufgelöster Contract als gültiger Rule-ID.
