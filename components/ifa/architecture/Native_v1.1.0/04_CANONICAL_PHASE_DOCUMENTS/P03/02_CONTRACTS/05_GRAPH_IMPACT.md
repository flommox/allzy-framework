---
id: ifa.p03.05_graph_impact
phase: P03
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
p02_sha256: 68787e63a90789c64f358a77f2b25b671a45f05d7b1ebe0043ec6ba42f6f82bd
requirement_anchors: IFA-DAT-003, IFA-DAT-004, IFA-DAT-009
language: de
---

# P03.05 — Traceability-Graph und revisionsgenaue Impact-Analyse

## Explizite Kantentypen
`derived_from`, `segmented_from`, `modularizes`, `pairs_with`, `depends_on`, `consumes_contract`, `owns_scope`, `implements`, `tested_by`, `reviewed_in`, `exported_with`, `supersedes`, `related`, `handoff_for`, `produced_by`, `invalidates`. Jede Kante besitzt `from_ref`, `to_ref`, `source_snapshot_id`, `confidence_basis`, `authority_ref` und `status`. `related` ist nicht automatisch normative Ableitung; seine Traversierung reicht nicht für Approval-Invalidierung ohne weiteren Beleg.

## Semantiken
- `derived_from` (child → parent): Source-Änderung propagiert **rückwärts über inverse Kante** zum Child.
- `segmented_from` (segmentation → genesis); `modularizes` (module → segmentation): Änderungen an Genesis führen zu möglichen Planfolgen.
- `pairs_with` (Yin ↔ Yang): symmetrisch; kein selbsterzeugter semantischer Gleichheitsbeweis.
- `depends_on` (consumer → prerequisite): Prerequisite-Revision/Abnahme kann den Consumer blockieren; Zyklen im Package-/Unit-Abhängigkeits-DAG unzulässig.
- `consumes_contract`, `implements`, `tested_by`, `reviewed_in`: benannte Richtung und scope; Prüfreport relevant nur zu referenziertem Snapshot.
- `supersedes` (new → old): keine Löschung, keine „latest wins“-Freigabe.
- `exported_with`, `handoff_for`, `produced_by`: Provenienz; nie automatische Rückschluss-Autorität.
- `invalidates`: von einem bestätigten Impact-Event auf konkrete betroffene Approvals; nur mit nachvollziehbarer Quelle.

## Impact-Algorithmus (deterministisch, ohne selbständige Semantik)
1. Identifiziere geändertes `(source_id, old_revision, old_sha256, new_revision, new_sha256)`.
2. Berechne reachable dependents ausschließlich über **explizite, validierte Kanten**, jeweils unter Bound Source Snapshot und Direction Policy von `P03_RELATIONS.json`.
3. Klassifiziere `DIRECT_AFFECTED` bei exakt referenzierter veränderter Inputrevision, `TRANSITIVE_AFFECTED` bei nachgewiesenem Quellpfad, `KNOWN_UNAFFECTED` nur bei vollständig geprüfter Scope-Coverage, sonst `UNKNOWN_IMPACT`.
4. Markiere betroffene **aktuelle** Verification-/Approval-Projektionen `STALE`; historische Reports, Evidence, Approvals bleiben unverändert.
5. `UNKNOWN_IMPACT` → `NEEDS_REVIEW_SCOPE_UNKNOWN`, niemals alter aktueller PASS. Mensch oder extern belegte Auswertung kann Kanten ergänzen; IFA erfindet keine Entlastungsentscheidung.
6. Jede Invalidation hat Event, Edge-Pfad, Snapshot-IDs, betroffene Scope-IDs und prüfbare Gründe. Nur betroffene Consumer werden neu geprüft. Keine pauschale globale Invalidierung, solange vollständige Scope-Beweise vorliegen.

## Zyklen/Mehrdeutigkeiten
`depends_on` zwischen WorkUnits/Packages MUSS azyklisch sein. `pairs_with` darf zwei gegengerichtete Kanten bilden; `related` darf beliebige Verbindungen abbilden; beides darf nie eine zu Unrecht als normativ angenommene Abhängigkeitskette erzeugen. Eine Kante `depends_on` über mehrere Projekte ist nur mit explizit importierter externer Dependency Snapshot-Referenz zulässig, ansonsten `BLOCKED_CROSS_PROJECT_DEPENDENCY`.

## Beispiel
`Genesis S1` → `Seg G1` → `Module M1` → `Yin/Yang Y1` → `Docs D1` → `Code C1` → `Gate C report` → `Approval A1`. Neue Genesisrevision S2 berührt die M1 verknüpften Nachfolger. Ein nachweislich unabhängiges M2 wird nicht aus bloßer Existenz im selben Projekt invalidiert. Bei fehlenden Scope-Slices ist weder „unbetroffen“ noch PASS beweisbar: `NEEDS_REVIEW_SCOPE_UNKNOWN`.
