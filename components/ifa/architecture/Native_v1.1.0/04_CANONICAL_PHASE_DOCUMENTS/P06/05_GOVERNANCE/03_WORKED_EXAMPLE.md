# P06 Governance 03 — Durchgängiges, **synthetisches** Beispiel

## Eingang
Die P05-Testdaten enthalten `project-demo`, `package-access`, `module-access`, `slice-permission`, eine High-Risk-Permission-Regel und `FULL_YIN_YANG`. Dieses Beispiel ist frei erfunden und **keine** echte Nutzer-Genesis. Die zu prüfende Fachregel lautet: Eine Person darf nur ihre eigenen privaten Dokumente löschen.

## Schritt A: Task-Handoff
`valid_P06_SPEC_TASK.json` bindet einen durch P05 freigegebenen Plan, zwei Zielplattformen (Desktop/Web), Model/Profile `model-custom`/`format-xml`, Quellsnapshots und die tatsächlichen Yin-/Yang-Template-Mitglieder. Die vollständig verwendeten Templatebytes würden in einem realen Handoff nach Source-/Rights-Check aufgenommen. IFA erzeugt einen XML-/Markdown-Prompt und ZIP, **nicht** Yin/Yang selbst.

## Schritt B: Externe Ausarbeitung
Ein frei gewählter Agent antwortet mit `YIN` und `YANG` plus `P06_SPEC_DOCUMENT_INDEX`. Yin enthält Scope/Owner/Intent; Yang spezifiziert pure Ownership-Entscheidung, `DENY`-Actions, idempotenten Delete-Action-Pfad, Audit und negative Tests. Das Beispiel zeigt nur Manifest-/Indexdaten; die referenzierten Markdown-Dokumente werden nicht als echt generierter KI-Output behauptet. Die Fixture-Bytes und Hashes sind demonstrativ.

## Schritt C: Rückgabeprüfung
`P06_COVERAGE_MAP` verknüpft `slice-permission` → `yin-permission`/`clause-owner-only` → `yang-permission`/`clause-authz-enforced` und verweist auf ein **synthetisches** Review-EvidenceRef. Auch wenn 18 Checks in der **fiktiven** Report-Fixture als PASS markiert sind, ist dies keine reale fachliche Prüfung. `valid_P06_GATE_A_REPORT.json` ist `SPEC_STRUCTURAL_PASS` ohne Approval, gerade um keine automatische Projektfreigabe zu behaupten.

## Schritt D: Negativfälle
- Yin verweist auf sich selbst statt auf Yang → `invalid_asymmetric_pair.json` → Semantik-Validator FAIL.
- Yang fehlt → `invalid_missing_yang.json` → FAIL.
- Critical/Direct Prompt → `invalid_critical_direct.json` → FAIL.
- SourceSlice `slice-privacy` taucht in Pflichtliste, nicht in Coverage auf → `invalid_missing_coverage.json` → FAIL.
- Struktureller Report behauptet trotz `NOT_RUN` PASS → `invalid_not_run_structural_pass.json` → FAIL.

## Schritt E: menschliche Freigabe und P07
Eine echte Person müsste in einer realen Runtime den konkreten aktuellen Report, das Review, die Regeln und alle Dateien prüfen und einem P03-Approval-Event zustimmen. Erst dann entsteht ein Current Approved Specification Snapshot. Die Fixture `valid_P06_APPROVAL_RECORD.json` zeigt ausschließlich die Datenform, enthält aber keinerlei reale Prüferidentität oder echten Freigabenachweis.
