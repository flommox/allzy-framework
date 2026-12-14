---
id: ifa.p03.08_concurrency_and_migrations
phase: P03
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
p02_sha256: 68787e63a90789c64f358a77f2b25b671a45f05d7b1ebe0043ec6ba42f6f82bd
requirement_anchors: IFA-DAT-003, IFA-DAT-007, IFA-DAT-010, IFA-DAT-011
language: de
---

# P03.08 — Parallelität, Replay, Schema-Versionen und Migrationen

## Lokale Parallelität
Jede schreibende Operation trägt `expected_ledger_revision`. Falls der gespeicherte Head inzwischen weiter ist, kein erfolgreicher Commit. Bei mehreren Fenstern muss die UI einen konkret zuordenbaren Konflikt anzeigen; selbst wenn nur eine Eigenschaft kollidiert, erfolgt ein erneuter Benutzerentscheid auf konsistentem Snapshot. Keine implizite Merge-Operation für source-/approval-gebundene Felder.

Unabhängige Projekte dürfen parallel bearbeitet werden. Unabhängige Work Units dürfen gleichzeitig extern laufen, solange ihre expliziten Prereqs erfüllt sind; beim Import entsteht je Rücklauf ein neuer `Attempt`, verglichen mit dem Original-Snapshot. Unterschiedliche Parent-Revisionen werden getrennt gehalten und als `STALE_SOURCE` oder Review geführt. Ein `PARTIAL_BATCH` ist zulässiger Arbeitsstatus, kein Abnahmestatus.

## Replay und At-least-once
`idempotency_key` plus `project_id`, `operation_kind`, Input-Digests, expected_revision. Bei identischem Replay wird dieselbe bereits bestätigte Commitreferenz ausgegeben, nicht neue Events; bei abweichenden Bytes unter gleichem Key `CONFLICT_IDEMPOTENCY_KEY`. Replayed Return mit gleicher Handoff-/Attempt-ID kann Teilfragmente vervollständigen, ohne alte Fragmente zu verändern.

## Migration Contract
- Schema-Format SemVer `major.minor.patch`, v1.0.0 Baseline; `P03_MIGRATIONS.json` gibt explizite erlaubte Transformationskanten an.
- Major-Upgrade ohne geprüfte Migration → read-only und `BLOCKED_UNSUPPORTED_SCHEMA`. Minor-additions mit neuen Properties brauchen deklarierte Migration, weil `additionalProperties:false` gilt. Patch darf nicht bestehende Felder semantisch verändern.
- Jede Migration ist **pure**, deterministisch, byte-versioniert, dokumentiert und überprüft Precondition-Hash und Postcondition-Schema. Keine automatische inhaltliche Produktentscheidung, keine Fremd-KI, keine Secret-Extraktion.
- Dry-run zeigt betroffene Records, verlorene/umbenannte Felder und negative Tests; Backup + sichere Wiederaufnahme. Bei fehlender source authority wird Migration blockiert, nicht geraten.
- Downgrade auf ältere Schema-Version nur, wenn explizit verlustfrei unterstützt; sonst export-only/read-only. Umgehen eines inkompatiblen Schemas durch Ignorieren von Feldern ist verboten.

## Crash Cases
- Crash beim ZIP-Import: Quarantäne darf teilweise bestehen, Ledger unverändert.
- Crash während Candidate Generation: orphaned objects/journal generation, HEAD alt.
- Crash nach HEAD-Swap: complete next generation inkl. Eventlog sichtbar.
- Zwei Writer halten N: Einer gewinnt CAS, anderer CONFLICT.
- Restore aus alter Generation mit neuen lokalen Änderungen: Fork oder bewusste Reviewentscheidung, nie stille Überschreibung.

## Async- und Sync-Grenze
Offline ist Normalbetrieb. Ein eventuell späterer Sync-Adapter darf die lokalen Approval-/Revision-/CAS-Verträge nicht umgehen. P03 spezifiziert **keine verpflichtende Multi-User-Auth** und kein automatisch verbundenes Backend. Freigaben basieren auf lokaler expliziter Actor-Identifikation; diese ist nicht automatisch kryptografisch verifizierte Authentisierung einer unbekannten externen Person.
