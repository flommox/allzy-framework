---
id: ifa.p03.06_status_and_gates
phase: P03
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
p02_sha256: 68787e63a90789c64f358a77f2b25b671a45f05d7b1ebe0043ec6ba42f6f82bd
requirement_anchors: IFA-DAT-006, IFA-DAT-007, IFA-DAT-008, IFA-DAT-009
language: de
---

# P03.06 — Statusachsen, Gate-A/B/C-Regeln und Freigabegesetze

## Fünf orthogonale Achsen
Jedes abnahmefähige Arbeitsobjekt verfügt über `work_status`, `verification_status`, `approval_status`, `freshness_status`, `delivery_status`. Die zulässigen Werte stehen in `P03_STATE_MACHINES.json`. Eine UI-Kachel darf diese Achsen nur abgeleitet zusammenfassen; sie darf niemals durch ein einzelnes `done=true` alle auf `APPROVED` setzen.

| Achse | Zweck | Negativregel |
|---|---|---|
| Work | Noch nicht begonnen, läuft, zurückgegeben, erledigt | `manual_checked`/`COMPLETED` garantiert keine Konformität |
| Verification | `NOT_CHECKED`, `BLOCKED`, `FAILED`, `NEEDS_REVIEW`, `PASSED` | `NOT_RUN`/`BLOCKED` dürfen nicht zu `PASSED` aggregiert werden |
| Approval | `NOT_SUBMITTED`, `PENDING`, `APPROVED`, `REJECTED`, `REVOKED` | Nur vertrauenswürdiges Approval mit Report + Actor + Snapshot |
| Freshness | `CURRENT`, `STALE`, `SUPERSEDED` | Historische Approval bleibt, aktueller Freigabezeiger wird stale |
| Delivery | `PREPARED`, `COPIED`, `DOWNLOADED`, `DISPATCHED`, `ACKNOWLEDGED_UNKNOWN` | Kopiert oder versandt bedeutet nicht vom Agenten durchgeführt |

## Gate A — Genesis → Yin/Yang
Voraussetzungen: importierter/bestätigter Genesis-Snapshot, genehmigte Segmentation/Modularization, gebundene Yin/Yang-Sources und Pairing, Pflicht-Checks nach P06, expliziter semantischer Review wo erforderlich. App darf Format/ID/Coverage deterministisch prüfen, nicht semantische fachliche Deckung magisch garantieren.

## Gate B — Yin/Yang → AGENTS/CONTEXT/ACCEPTANCE
Voraussetzungen: aktuelles freigegebenes Gate-A-Snapshot, extern erstelltes Triple mit eindeutigem package_id/revision, Owner-/Work-Unit-/Acceptance-Mapping, P07-Pflichtchecks, erforderliche Reviewentscheidung. Kanonische Drei-Dateien-Basis ist modellneutral; mehrere Promptvarianten ändern den Source-Satz nicht.

## Gate C — Yin/Yang/Docs → Quellcode
Voraussetzungen: aktuell freigegebenes Gate B, genau eine ausgewählte Work Unit im Coding-Handoff, Quellcodebytes/Revision, externe nachweislich ausgeführte Tests und P09-Pflichtchecks. Ein `compile pass` als freier Text ohne verifizierbare Evidence ist kein ausgeführter Test.

## Aggregation und Freigabe
- `report.checks` enthalten `mandatory`, Status, Algorithmenrevision und Input-Hashes; `PASSED` nur, wenn alle erforderlichen prüfbaren Checks `PASS` (oder explizit quellenbegründet `NOT_APPLICABLE`) haben und alle semantischen Reviews abgeschlossen sind.
- `APPROVED` benötigt `actor_id`, `report_id`, `snapshot_id`, Zeit, `CURRENT`-Freshness und gültige Prereqs. Ein maschinenlesbarer fremder `APPROVED`-String ist **kein** Approval.
- `PACKAGE_ACCEPTED`: alle Work Units im genehmigten Manifest bestanden und aktuell, alle benötigten Handoffs/Prereqs erfüllt, keine ungelöste Ownership-/Evidence-Lücke. `PROJECT_ACCEPTED`: zusätzlich belegte Cross-Package-/Integrations-/Releaseevidenz nach P09/P10. Kein Projekt-PASS aus Anzahl fertiger Packages.
- Bei `FAIL` → präziser Repair-Handoff; bei fehlender Source/Report/Evidence → `BLOCKED`; bei semantischer Unklarheit → `NEEDS_REVIEW`; bei veraltetem Snapshot → `STALE`. Die Rückstufung aktualisiert eine Projektion, löscht jedoch kein historisches Ereignis.

## Transition-Oracles
- `DRAFT→APPROVED`, `AWAITING_RESULT→APPROVED`, `FAILED→APPROVED` verboten, bis Prüf-/Report-/Approval-Gates nachweislich erfüllt sind.
- `work_status=COMPLETED` und `manual_checked=true` darf zusammen mit `verification_status=NOT_CHECKED` gültig sein; eine UI darf daraus kein Grün für Gate ableiten.
- Ein erneuter Run führt zu einer neuen Attempt-ID. Ein storniertes Handoff ändert frühere Eingangsbytes oder Approval nicht.
