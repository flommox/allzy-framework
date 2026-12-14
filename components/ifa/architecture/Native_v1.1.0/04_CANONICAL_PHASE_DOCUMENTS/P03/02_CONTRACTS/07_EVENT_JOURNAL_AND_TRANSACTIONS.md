---
id: ifa.p03.07_event_journal_and_transactions
phase: P03
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
p02_sha256: 68787e63a90789c64f358a77f2b25b671a45f05d7b1ebe0043ec6ba42f6f82bd
requirement_anchors: IFA-DAT-002, IFA-DAT-006, IFA-DAT-010, IFA-DAT-011
language: de
---

# P03.07 — Audit-Journal, atomarer Commit und Recovery

## Event-Log als Nachweis, nicht als Source-Writer
Ein erfolgreicher State Commit erfasst `event_id`, `project_id`, `sequence`, `actor_id`, `timestamp`, `event_type`, `subject_ref`, `old_state`, `new_state`, `cause`, `source_snapshot_id`, `report_id` sofern Gate-Effekt. Journal-Reihenfolge monoton über `sequence`; Client-Zeit ist Anzeige, kein vertrauenswürdiger Synchronisationsanker. Für alle Approval-, Revoke-, Stale-, Import- und Restore-Events gilt: nie stille Löschung/Überschreibung.

## Atomic Commit-Protokoll
1. Ledger und Commithash lesen; erwartete Revision `N` fixieren.
2. Neues Candidate-Delta aus eingereichten, geprüften Quellen berechnen; Schema, FKs, Regeln, Action Authorization und Event-Kohärenz offline validieren.
3. Immutable Objects zuerst per atomarer temporärer Datei schreiben und auf Persistenz bringen (`fsync` soweit unterstützt); Objekte ohne Committed-Refs bleiben als spätere GC-Kandidaten.
4. Journal-/Ledger-Candidate atomar als **ein logischer Commit** publizieren, vergleichend mit `expected_revision=N`; `N+1` nur bei Success. Für Filesystem: per einzigem `HEAD`-Zeiger auf vollständige immutable Commit-Generation; Temp+Flush+atomic rename; Platform-Adapter muss dieselbe CAS/Commit-Garantie belegen.
5. Bei Konflikt `CONCURRENT_REVISION_CONFLICT`: gesamte Operation verweigern; Benutzer sieht alt/neu Diff, keine stillen Merge-Konventionen.
6. Absturz vor HEAD-Swap: alter Commit ist gültig; nach Swap: vollständiger neuer Commit; unreferenzierte Tempfiles räumbar, aber historische approved Inhalte behalten.

**Wichtig:** Ein separates Journal, das nach HEAD publiziert wird, würde die Atomizität verletzen. Daher referenziert der committed Generation-HEAD genau den kompletten unveränderlichen Snapshot **und** die dazugehörigen Event-Dateien; bevor HEAD wechselt, sind alle referenzierten Bytes fsynced/present. Kein Halb-Approval.

## Schreib- und Zeitprotokoll
- Single Writer oder CAS pro Projekt. Mehrere Projekte unabhängig. Kein `last write wins`.
- Wiederholte gleiche Import-IDs und identische Hashes sind idempotent und erzeugen keine zweite Freigabe; geänderte Bytes mit gleicher ID → `CONFLICT_ID_DIGEST`.
- Journal-Bereinigung/Compaction erlaubt nur neue Generation mit vollständig belegter historischer Auditkontinuität; kein Entfernen von Approvals/Evidence innerhalb bestehender Aufbewahrungsregel ohne explizite autorisierte und dokumentierte Purge Policy.
- Rollback bedeutet *neuen Commit, der einen früheren Snapshot wieder als aktuelle Projektion auswählt*, nicht Löschung der bereits committed Historie.

## Restore und Backup
1. Benutzer wählt Export/Backup; Check manifest, Hashliste, Version, Entry-Safety, FKs, Event-Chain und Snapshotkonsistenz.
2. Restore zunächst in isolierten Candidate-Namespace, alte Projektidentität und Alterations-Fork erkennen.
3. `REPLACE` nur mit expliziter Bestätigung und Sicherheitssicherung, bevorzugt `FORK` mit neuen internen IDs und vollständigen Rebindings. Keine Kollision/Überschreibung approved Objekte.
4. Nach erfolgreichem Restore Prüfungen auf aktualisierte Quellen/Gates durchführen; fehlende externe Bytes/Belege → `BLOCKED_RESTORE_INCOMPLETE`, nicht PASS.
5. Korruptes Manifest, unvollständiges Eventlog oder Hashfehler → Quarantäne; intakten aktuellen Zustand unverändert lassen.

## Journal-Integrität und Angreifermodell
Lokale SHA-256-/Hashchain entdeckt unbeabsichtigte Korruption und Manipulation gegenüber **getrennt gesichertem** Trusted Anchor; sie beweist keine Authentizität gegenüber einem Angreifer, der alle lokalen Daten austauschen kann. Kryptografische Signaturen/Hardware-Trust wären zusätzliche, nicht vorgeschriebene Infrastruktur. Keine unbelegte „tamper proof“-Behauptung.
