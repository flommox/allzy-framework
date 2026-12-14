# P07/P08 → P09 Kompatibilitätsabbildung

## P07_CODING_HANDOFF_INDEX → P09_CODING_WORK_ORDER
| P07 Originalfeld | P09 Verwendung | Regel |
|---|---|---|
| `project_id`, `package_id`, `work_unit_id` | identische Felder | exakt eine Work Unit, kein Parent-Rename |
| `handoff_id`, `source_snapshot_id` | identische Felder | aktuelle unveränderte Quellenbindung |
| `approved_docset_digest`, `approved_spec_digest` | identische Felder | Gate A/B müssen CURRENT sein |
| `p05_package_plan_revision`, `gate_b_approval_id` | identische Felder | genehmigte Unit-/Plan-/Docs-Grenzen |
| `target_model_profile_ref`, `rendered_prompt_sha256` | identische Felder | reines Prompt-/Transportprofil, keine neue Spec |
| `required_prerequisite_unit_ids[]`, `required_test_refs[]` | identische Felder | aus P07 eingefrorene Pflichtkanten |
| `source_manifest_digest`, `freshness` | identische Felder | Quelle muss vorhanden und aktuell sein |

P09 ergänzt `allowed_paths[]`, `must_not_change_refs[]`, `result_contract_ref` ausschließlich aus den bereits freigegebenen P05/P06/P07-Scopes und output contracts; weder Default-All-Paths noch eigene fachliche Testpflichten.

## P08_RETURN_CANDIDATE → P09_CODE_RETURN
| P08 Originalfeld | P09 Verwendung | Regel |
|---|---|---|
| `claimed_handoff_id`, `claimed_attempt_id` | vorläufige Candidate-IDs → `handoff_id`, `attempt_id` | gegen P03-Handoff prüfen, keine ungeprüfte Trust-Promotion |
| `claimed_source_snapshot_id`, `claimed_package_id`, `claimed_work_unit_id` | vorläufige Source-/Scope-IDs | müssen in der aktuellen gespeicherten Version matchen |
| `attribution_status` | `p08_attribution_status` | `BOUND` ist nötig, nicht ausreichend |
| `completeness` | `p08_completeness` | `COMPLETE` nötig; `UNDETERMINED` nicht freigeben |
| `quarantine_status` | `p08_quarantine_status` | **Originalwert `SAFE_TO_PARSE`** nötig, nicht erfundene `CLEARED`-P08-Ausprägung |
| `raw_return_sha256` | `raw_return_sha256` | tatsächliche Bytes prüfen |

`P08_DELIVERY_RECEIPT`, `P08_TRANSPORT_MANIFEST` und `P08_ATTRIBUTION_DECISION` bleiben durchgängig historische Daten/Trust-Belege, aber weder Unit- noch Runtime-Approval.

## P03 Commit- und Statusmapping
Die P09-Gate-C-/Unit-/Package-/Projektberichte sind **Domain Objects**. Änderungen an aktuellen Work-/Verification-/Approval-/Freshness-Achsen müssen ausschließlich in der P03-State Machine und Ledger-Transaktion erfolgen. Keine erfundene `P09_RUNTIME_PASSED`-Statusachse als zusätzlicher Owner; der Gate-Report enthält getrennte `static_result`, `runtime_evidence_status` und eigene P09-Reportstatuswerte.

## P10
P09-Package-/Projekt-Nachweise reichen nicht für P10-Releasefreigabe. Alle genannten P10-Felder sind Downstream-Output-Claims, keine schon ausgeführte produktive Verifikation.
