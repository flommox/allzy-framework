---
phase: P08
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
---
# P08 – Verbindliche Abhängigkeiten und Folgephasen

## Source Gates
Vor Start müssen P00 als Baseline und die direkten HARD-Owner **P03, P04, P05, P06, P07** physisch und revisionsgenau vorhanden sein. P01 und P02 sind transitive Voraussetzungen und werden deshalb ebenfalls als unveränderte Archive referenziert und bytevalidiert. `PHASE_DEPENDENCIES.json` enthält die konkreten Hashes und verifiziert diese bei paketinternem Audit. `PHASE_DEPENDENCIES` und P00-Phasenregister dürfen nicht still erweitert oder durch Dateinamensheuristik ersetzt werden.

## Übergabe aus den vorgelagerten Ownern
- **P02:** atomare Norm-/Policy-Baseline, Contract-ID, Revision, Approved Test Definition/Oracle und Source Authority.
- **P03:** vollständiger Pflichtnenner, Geltung, Testinventar, Traceability und Capability Coverage; P08 darf keine Geltung ändern.
- **P04:** Run-/Scope-/Policy-Lock, Preflight, Gate-Statussemantik, Fehler-/Retry-Klassen. Nur P04 darf ein Release-PASS ausgeben.
- **P05:** statische Candidate Records, Analyzer Identity, Trace/Source Evidence und Limits.
- **P06:** Hostbeobachtung, Testdefinitions-Oracle, Runner Permission, Environment/Timeout/Side Effect, Candidate Runtime Records.
- **P07:** deterministische Konflikt-/Cross-State-Witnesses, Advisory-Review-Referenzen und reine Unsicherheits-/Conflict-Stati; keine AI-only PASS-Authority.

## Eigene normative Outputs
`evidence-record`, `trust-policy`, `attestation-verification`, `test-inventory-seal`, `freshness-revocation-snapshot`, `evidence-qualification`, `reproducibility-bundle`, `run-event`, `run-history`, `detached-audit-package`, `evidence-batch`; strukturierte Trust-/Expiry-/Revocation-Handoffs an P04 und P09; Hash-gebundene Reports an P10; Sicherheitsanforderungen an P11.

## P09 – Agent Feedback & Repair Loop
P09 erhält Gründe wie `ARTIFACT_TAMPERED`, `TEST_REMOVED`, `REVOCATION_UNKNOWN`, benötigt jedoch keine P08-besessene Codepatching-Engine. Eine Reparatur am Code generiert neuen Code-Hash/Run, neue Evidence und neue P08-Qualifikationsprüfung. Nicht selbst Normen anpassen.

## P10 – Exports/CI
P10 serialisiert und transportiert P08-Objekte in neutrale Formate, validiert Content/Signature-Link und bindet Exitcode-/CI-Enforcement an **P04**, nicht an P08-Batch-Status. HTML/SARIF/JSON-Reports dürfen keinerlei privates Rohmaterial unkontrolliert übernehmen.

## P11 – Security Operations
P11 konkretisiert Threat Model, AuthN/AuthZ, Storage-ACL, sichere Schlüsselaufbewahrung, Sandbox-/Hostgrenzen, SSRF/Path-Guards, Clock-Skew, Replay, Rotationspolitik, Retention und Failure Recovery. Es darf P08s technische Trust/Byte-Semantik nicht verringern.

## P12 – Final Cross-Audit
P12 konsumiert alle P01–P11-FINAL-Pakete; P08 liefert 10/10 Requirement-Trace, Beispiel-/Schema-/Cross-Object-Validierung und die realen Archivprüfungen. Ein unabhängiger Gesamt-Cross-Audit kann erst in P12 als gesamter Architekturabschluss behauptet werden.

## Zulässiger nächster Schritt
**P09 – Agent Feedback & Repair Loop**; erwartete finale Datei `YYSCC_P09_REPAIR_ARCHITECTURE_FINAL_v1.0.0.zip`. P09 startet erst nach seinen tatsächlichen Hard Dependencies laut P00-Register. P08 ist für P09 direkte HARD-Voraussetzung; keine bloße Namens- oder Inhaltsvermutung als Ersatz.
