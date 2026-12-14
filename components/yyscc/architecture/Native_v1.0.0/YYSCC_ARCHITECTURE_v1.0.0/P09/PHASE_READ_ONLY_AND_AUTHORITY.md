---
phase: P09
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
owner_scope: REPAIR
normative_scope: normative_no_mutation_boundary
---

# P09 – Autoritätsgrenzen und Read-only-Verhalten

## 1. Schreibverbote

Der Checker-Core DARF **NICHT** Quellcode, Yin/Yang-Contracts, P02-Locks, Tests oder Evidenz ursprünglicher Runs umschreiben. Er darf **neue** Reports, Pläne, Handoffs und unveränderliche Auditereignisse in autorisierte Output-Sinks schreiben. `HandoffTransport` erhält kein pauschales Patch-/Shell-/Git-Write-Recht. Bloßes Ablegen eines strukturierten Korrekturauftrags ist ausdrücklich keine Codeänderung.

## 2. Externe Ausführung

Ein Mensch oder Coding-Agent darf den Auftrag aufnehmen und Änderungen **außerhalb** des Checkers durchführen, nach eigenen Authorisierungsregeln. Ein Agentenadapter wird höchstens als passiver Consumer/Berichtstransport unterstützt. Kein verstecktes `apply_patch`, `git reset`, `deploy`, `test_disable` oder `policy override`. Ein Agenten-Callback darf Resultate melden, deren Beweisstatus bleibt `UNVERIFIED`, bis die entsprechende P04/P08-Prüfung erfolgt.

## 3. Owner-Grenzen

- P02: einzig autorisierte Norm-/Baseline-Änderung; bei bestätigtem `SPEC_CONFLICT` ist ein neuer, freigegebener Spezifikationsstand nötig.
- P03: einzige normative Berechnung der Coverage und Betroffenheitsbeziehungen.
- P04: einziges finales Release Gate; P09 darf weder `PASS` erzeugen noch eine strikte Policy absenken.
- P05/P06/P07: liefern spezialisierte Diagnosen; P09 darf keine eigenen Proofs vortäuschen.
- P08: Trust, Widerruf, Verifikationshistorie und Evidence-Reuse.
- P10: Transport-/CLI-/Export-Profile, nicht P09.
- P11: Hostrechte, Isolation, Log-Retention und Betriebs-Security.

## 4. Unveränderliche Ausgangsfakten

`source_report_id`, `run_id`, `baseline` und originäre `evidence_refs` müssen mit dem geprüften P04-Report übereinstimmen. Ein `consumer_ack` darf diese Fakten nicht mutieren. Bei fehlendem oder fehlerhaftem Source-Report muss `BLOCKED` und `REVIEW_REQUIRED` dokumentiert werden, ohne einen fingierten vollwertigen P00-RepairHandoff zu erzwingen.

## 5. Abgrenzung

Ein produktseitiger Autopatch-Workflow darf **als vollständig separate Anwendung** entstehen, ist aber weder P09-Voraussetzung noch Normerweiterung des Frameworks. Eine Conformance-Prüfung muss ohne Internet, Benutzerkonto oder Provider ausführbar bleiben, soweit benötigte Verifier lokal verfügbar sind.
