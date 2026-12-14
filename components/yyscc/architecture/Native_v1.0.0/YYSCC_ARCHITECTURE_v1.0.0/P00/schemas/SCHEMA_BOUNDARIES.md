# Schemakontrakte und semantische Invarianten

Diese Schemas sind **konkrete, parse- und instanzvalidierbare Entwürfe innerhalb der P00-Baseline**. P02, P04, P08, P09 und P10 dürfen sie nur über kontrollierte Migration/kompatible Präzisierung weiterentwickeln. JSON Schema 2020-12 validiert **Form und Datentypen**; es beweist nicht automatisch alle Cross-Field-, Hash-, Policy- und Trust-Invarianten.

## Zusätzliche semantische Pflichtregeln
1. `verification-policy.gate_profile=strict` setzt `allow_waivers=false`, `require_evidence_for_all_mandatory=true`, `semantic_review_can_authorize_pass=false` und verhindert stillschweigende N/A-Freigaben.
2. `verification-request.baseline.code_digest == verification-request.code_snapshot.digest`; Spec-/Policy-Digest müssen den tatsächlich fixierten Quellen entsprechen. Es reicht nicht, dass die Zeichenketten SHA-256-Muster erfüllen.
3. `verification-report.gate_status=PASS` nur bei `mode=release`, nicht leerem anwendbarem Pflichtinventar, `block_reasons=[]`, allen anwendbaren Pflichtstatuswerten `PASS`, einer validierten Evidence-Kette und keinem ungelösten Spec-Konflikt.
4. `coverage.inventory_count >= applicable_count + not_applicable_count`; jede Requirement-ID zählt maximal einmal; `mandatory_coverage` ist der Quotient bestandener anwendbarer Pflichtanforderungen, **nicht** der Testpassquote.
5. `verification-report.criterion_results` enthält alle Pflichtkriterien der Baseline; `PASS` ohne realen Nachweis ist ungültig.
6. `evidence-manifest.baseline` und `run_id` müssen mit zugehörigem Report identisch sein; jede `evidence_ref` muss im selben validierten, zulässigen Evidence-Scope auflösbar sein.
7. Evidence-Status `trust_status=verified` allein ist kein kryptografischer Nachweis. Der EvidenceVerifier muss die deklarierte Trust-Policy tatsächlich nachvollziehen; synthetische Beispielwerte sind kein Vertrauensbeweis.
8. `repair-handoff.source_report_id`, `run_id`, `baseline`, `finding_id`, `contract_id`, `evidence_refs` müssen exakt mit dem referenzierten Report und der erlaubten Role-Klassifizierung übereinstimmen.
9. `contract-anchor.modality` und Geltung bestimmen erforderliche Nachweise. `SHOULD/MAY` dürfen nicht ohne Policy-Verankerung als harte MUST zählen.
10. Unbekannte Schema-Version oder Pflichtfelder führen zu Preflight-Block, keine silent migration.

## Ein-/Ausgabe-Varianten
- `verification-request`: eingefrorener Prüfauftrag.
- `contract-anchor`: autoritative Constraint-Sicht einer Vertragsrevision.
- `verification-policy`: striktes oder bewusst abweichendes, nicht als Strict-PASS bezeichnetes Profil.
- `adapter-descriptor`: Capability, Trust und Laufzeitbeschränkungen.
- `evidence-manifest`: geprüfte oder zu prüfende Evidence-Claims pro Run. Eine leere Liste ist bei `UNKNOWN/NOT_RUN` legal, nie ausreichend für Strict-PASS.
- `finding`: reproduzierbarer Problemhinweis mit Evidence-Strength.
- `verification-report`: konsolidierter Gate-Entscheid.
- `repair-handoff`: norm- und revisionsgebundener Korrektur-/Klärungsauftrag.

## Beispieldaten
Die Beispiele in `examples/` sind **synthetische Testfixtures**, nicht tatsächliche Checker-Outputs und keine durchgeführten Runtime-Attestations. Reale PASS-Nachweise dürfen nicht aus diesen Beispielen entstehen. Die JSON-Formate sind vollständig deklariert; der spätere Implementierungsschritt benötigt zusätzlich semantische Validatoren, echte Verifier und signierte/vertrauenswürdige Provenienz nach Policy.
