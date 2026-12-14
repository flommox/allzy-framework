---
id: ifa.p03.09_return_attribution
phase: P03
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
p02_sha256: 68787e63a90789c64f358a77f2b25b671a45f05d7b1ebe0043ec6ba42f6f82bd
requirement_anchors: IFA-DAT-001, IFA-DAT-002, IFA-DAT-003, IFA-DAT-011
language: de
---

# P03.09 — Importidentität, Fragmente, Attempts und sichere Zuordnung

## Kandidatenannahme
Ein importiertes ZIP oder Markdown/Codefragment ist eine Eingabe von außerhalb der Vertrauensgrenze. Das Importjournal erfährt zunächst lediglich `ingest_id`, `sha256`, Pfad-/Entryinfos, Zufallsmetadaten, ReceivedAt und Kandidatstatus. `parent_handoff_id`, `package_id`, `unit_id` aus eingehendem Manifest sind **Behauptungen**, die gegen lokale erwartete Vorgaben abgeglichen werden müssen. Kein blindes Merge anhand ähnlicher Namen.

## Matching-Verfahren
1. ZIP-Entry-Safe-Scan und Originalbytehash vor logischer Dateiextraktion; Limitverletzung→Quarantäne/Reject ohne Ledgermutation.
2. Prüfe Handoff-ID + Snapshot-ID + notwendige Package-/Work-Unit-IDs; werte optional `source_hashes` und `attempt_id` aus.
3. Eindeutig und revisionsaktuell → Attribution `BOUND`; widersprüchlich → `CONFLICT`; nicht zuordenbar → `UNKNOWN_ORIGIN` plus manueller, expliziter Bindungsvorschlag.
4. Teilrückgaben: `(fragment_id,parent_handoff_id,part_index,part_count,sha256)` mit gleicher Attempt-ID und konsistentem Total. `part_index` beginnt bei 1, Max = `part_count`; Duplikate identischer Bytes deduplizierbar, unterschiedliche Bytes bei gleicher Fragment-ID ablehnen.
5. Kein `VERIFICATION_PASS` allein aufgrund vollständig importierter Fragmente. Erst Gate-Prüfungen nach P06/07/09 und etwaige Reviewfreigabe.

## Multiple Modelle und Varianten
Mehrere Modelle dürfen verschiedene Return-Candidates für dieselbe Unit produzieren; diese sind separate Attempts. Die App legt sie in Quarantäne nebeneinander, zeigt Diffs und Ursprung, darf nicht die „beste“ fachliche Antwort auswählen. Späterer Wechsel des Modells verändert nicht die alten IDs und nicht freigegebene kanonische Spezifikationen.

## Kopieren und Toolübergabe
`COPIED`, `DOWNLOADED`, `DISPATCHED` bedeutet ausschließlich nachweisbaren lokalen Transport; `ACKNOWLEDGED_UNKNOWN` markiert fehlende externe Empfangsbestätigung. Die App darf nie allein durch Setzen eines Delivery Flags `RETURN_RECEIVED` behaupten. Statisches Open-With ist mit P08 abgestimmt und verleiht keine unautorisierten Schreib-/Ausführungsrechte.

## Konfliktbericht
Jedes Problem zeigt `issue_id`, `code`, `involved_artifact_ids`, `expected_revision`, `actual_revision`, `source_hashes`, `possible_actions`, `decision_owner`. Akzeptierte Wahl erzeugt neue nachvollziehbare Bindung mit Actor/Time; fehlerhafte ZIP-Originalbytes bleiben für Diagnose nur im Rahmen der Retention-Policy erhalten.
