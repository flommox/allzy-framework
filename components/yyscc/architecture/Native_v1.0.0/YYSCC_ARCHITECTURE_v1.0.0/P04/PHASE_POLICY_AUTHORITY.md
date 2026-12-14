---
phase: P04
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: GATE_ENGINE
---

# P04 – Policy Authority

## Policy ist gebunden und nicht agentenkontrolliert
Der normative Policy-Vertrag ist P00 `verification-policy` und P02 BaselineLock/Change-Contract. P04 führt nur die autorisierte Gate-Entscheidung durch. Ein Provider/Agent kann eine Policy beantragen oder bereitstellen, aber sie wird erst wirksam, wenn der legitime Owner sie außerhalb des laufenden Runs veröffentlicht und seine Autorität verifiziert wurde. SHA-256 beweist Integrität, nicht Herausgeberidentität. Der genaue Trust-Mechanismus wird P08/P11 übergeben.

Ein `strict` Profile fordert mindestens: `require_evidence_for_all_mandatory=true`, `allow_waivers=false`, `require_owner_approved_applicability=true`, `semantic_review_can_authorize_pass=false`, vollständiger geschlossener Pflichtscope und keine stille Schwellen- oder Risikoakzeptanz. `network_policy` und Runner-Budget werden exakt wie autorisiert durchgesetzt. `max_repair_attempts` ist eine Policyobergrenze für P09, kein Recht des Gate-Aggregators Code selbst zu korrigieren.

Custom- oder Advisory-Profile dürfen für Diagnose und Benchmarking definiert werden, bekommen aber keine Freigabe unter dem Label des strikten 100-%-Gates. Sie benötigen ihre eigene unmissverständliche Kennzeichnung; beim P00 Release-Gate ist das Ergebnis BLOCKED, falls sie strict simulieren wollen. Alle Policy-Diffs führen zu neuer run_id und erneuter Autoritätsprüfung, unabhängig davon, ob sich nur ein numerischer Threshold geändert hat.
