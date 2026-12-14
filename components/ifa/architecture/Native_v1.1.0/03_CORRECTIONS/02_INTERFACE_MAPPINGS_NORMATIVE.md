# Normative Cross-Phase-Schnittstellenkorrekturen v1.1.0

## P07 → P09: Zwei verschiedene Auftragsrepräsentationen

P07 erstellt einen **Index** der freigegebenen Dokumentation und möglichen Coding-Handoffs; P09 erzeugt daraus den **konkreten Work-Unit-Auftrag**. Diese Strukturen sind nicht byteidentisch. Die erforderlichen Pflichtfelder `allowed_paths`, `must_not_change_refs`, `result_contract_ref` stammen ausschließlich aus den mit Gate B freigegebenen Owner-Verträgen und dem tatsächlichen Work-Unit-Manifest. **Fehlt eine Quelle, ist der Auftrag `BLOCKED_MISSING_SOURCE` – nicht durch Defaults auffüllbar.**

| Quellzustand | Zielzustand | Gate |
|---|---|---|
| Gate-B-Dokumentensatz freigegeben und Snapshot aktuell | P09-Workorder-Kandidat | Alle 16 gemeinsamen Pflichtfelder vorhanden |
| Work-Unit `0` oder nicht ausgewählt | Kein Coding-Auftrag | Weder automatische Work-Unit-Erfindung noch automatischer Package-PASS |
| Dokumentensatz veraltet | `BLOCKED_STALE` | Neuer Gate-B-Check erforderlich |
| Zusätzliche drei P09-Pflichtfeldgruppen nicht belegt | `BLOCKED_MISSING_SOURCE` | Kein Export |

## P08 → P09: Unvertrauenswürdige Return-Candidates

P08 importiert Transportdaten und optional vom Agenten **behauptete** IDs. P09 darf diese IDs erst nach validierter Zuordnung zu einem echten Handoff, dessen Snapshots, Unit und Input-Hashes binden. `SAFE_TO_PARSE` bedeutet ausschließlich, dass die Quarantäne-/Strukturgrenze des Imports genommen wurde. Es bedeutet niemals Code-Konformität oder Evidenz-PASS.

- Keine Pfad-Traversal-, Symlink-, Bomb-, Duplicate- oder manipulierte ZIP-Inhalte weiterleiten.
- Keine claims eines externen Agenten zur Autorität erheben; Original-Bytes, Hashes, Auftrag und autoritativer Ledger entscheiden.
- Bei uneindeutiger Zuordnung: `NEEDS_ATTRIBUTION`; kein Gate C.
- Bei fehlender verifizierbarer Evidenz: `UNVERIFIED` oder `NOT_RUN`; niemals `PASS`.
- Erst nach deterministischen Pflichtchecks, nicht ausgeführte semantische Reviews als `NEEDS_REVIEW` führen.

## Identität und Status sind orthogonal

- `Transport`: prepared / exported / imported / quarantined / attributed.
- `Artifact Review`: syntactic pass / inconsistency / review needed / rejected.
- `Gate`: blocked / passed-with-evidence / stale / unverified.
- `Release`: separate project-owner decision; nicht aus Package-Status ableiten.

Nutzer-Checkboxen sind nur die Anzeige eines Bedienfortschritts und verändern keinen Gate-/Evidence-Status.
