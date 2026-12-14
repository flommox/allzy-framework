# P05 — Schnittstellen- und Ownership-Vertrag

| Phase | konsumiert von P05 | P05 darf verändern? | Owner später |
|---|---|---|---|
| P00 | Methode, Quellen, Requirements, Entscheidungen, Phasenvertrag | Nein | P00 Governance |
| P01 | Produkt-/Funktionsgrenzen; kein KI-/Code-Executor | Nein | P01 |
| P02 | Onboarding, Mehrfachplattformen, UI-Screens/Statuses | Nein | P02 |
| P03 | IDs, Ledger Entities, Revisionen, Hash, State Machines, Approvals | Nein | P03 |
| P04 | Provider/Profile, Prompt Library, XML, Budget, Renderer-Digest | Nein | P04 |
| P05 | Genesis-Handoff, Agentenrückgabe, Quellenreview, Segmentation, Modularization, Plan-Freigabe | Ja, nur P05-Norm | P05 |
| P06 | Yin/Yang-Erstellung und Gate A | Nein | P06 |
| P07 | drei extern erzeugte Implementation-Dokumente und Gate B | Nein | P07 |
| P08 | konkreter ZIP/Copy/Tool-Adapter/Batch-Transport | Nein | P08 |
| P09 | Spec-to-Code und Abschluss | Nein | P09 |
| P10 | Security Hardening, QA, endgültiger Cross-Audit | Nein | P10 |

P05 verwendet die in P03 festgelegten `source_artifacts`, `source_snapshots`, `segmentation_blocks`, `modules`, `submodules`, `packages`, `work_units`, `handoffs`, `validation_reports` und `approvals` als Projektionen. Die P05-eigenen JSON-Schemas sind **Output-/Import-Artefaktverträge** und ersetzen den P03-Ledger nicht. Für `PACKAGE_PLAN` wird `P03.handoffs_record.stage=MODULARIZATION_TASK` mit `P05_HANDOFF_TASK.task_kind=PACKAGE_PLAN` genutzt; `P03` hat keinen separaten Handoff-Enumwert dafür. Für P05-spezifische Source-/Plan-Approvals wird `P03.gate=PROJECT` mit einem **explizit auf P05-Stage/Revision begrenzten** `scope_ref` verwendet, nicht mit dem finalen Project-Release verwechselt.

## Upstream-Tokens
- `project_id`, Revision; `target_platforms[]`; Profile/Prompt-Revisionssnapshot.
- `source_snapshot_id` + Content SHA-256 der tatsächlich verfügbaren Bytes.
- Verifizierte `GENESIS_MASTER|COMPACT`-Prompt-Bytes, Exportrechte, Source-/Decision-Status.
- P03 `expected_revision` bei atomarem Journal Commit; ein stale Return schreibt nie Approved History um.

## Downstream an P06
- `approved_genesis_snapshot_id`, `approved_segmentation_revision`, `approved_modularization_revision`, `approved_package_plan_revision`.
- `coverage_matrix`, `scope_ownership`, `dependency_edges`, `scope_decisions[]`, `unresolved_issues` und explizite Human-Approval-Referenzen.
- Kein vorgetäuschter `SPEC_APPROVED`-Status. P06 prüft reale Yin/Yang-Templatebytes selbst.

## Kein implizites Tool-Run-Privilege
Ausgewählte Zielmodelle oder lokale Toolprofile sind nur Handoff-Konfigurationen; sie verleihen der IFA keine Fähigkeit zur KI-Inferenz, Ausführung von Build-/Testcode, Plugininstallation oder Secrets-Freigabe.
