---
id: ifa.p09.03
phase: P09
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07_P08
requirement_anchors: [IFA-COD-002, IFA-COD-007]
language: de
---

# P09.03 — Code-Return, Repository-Snapshot & sichere Zuordnung

**Normstatus:** Dies ist ein normativer P09-Architekturvertrag. Keine IFA-Implementierung, KI-Inferenz, Build-, Test- oder Fremdcodeausführung ist nachgewiesen. P00 bleibt höchste Baseline, P01–P08 bleiben unveränderte fachliche Owner. Unbelegte semantische Aussagen sind nicht automatisch verifizierbar; fehlende Pflichtbelege blockieren einen positiven Gate-C-Befund.

## Rückgabeformen
Annahme von Einzeldateien, ZIPs, vom Nutzer bereitgestellten Repository-Snapshots oder konkreten Commit-/Diff-Dateien mit lokal zugänglichen Bytes. Eine Remote-URL oder nur eine Commit-ID ist zunächst bloßer Verweis; ohne verlässlich erreichbaren und überprüfbaren Quellstand **keine** aktuelle Verifikation. Der Return referenziert `handoff_id`, `attempt_id`, `package_id`, `work_unit_id`, `source_snapshot_id`, `implementation_revision` und vollständiges `changed_files[]`. Eine positive Agenten-Selbstaussage ersetzt niemals konkrete Filebytes und Evidence.

## Input-/Integrity-Grenzen
P08 safe ZIP/Path/Fragment-Parser ist verpflichtende Vorstufe: keine ZIP-Traversal-/UNC-/Drive-/Symlink-/Device-Einträge, keine NFC-/Casefold-Kollisionen, keine ungebundenen oder unbegrenzten Entpackungen. Jede Datei erhält Rawbyte-SHA256 und unveränderlichen Quarantäne-/Ingest-Verweis; deklarierte Hashes werden gegen tatsächliche Bytes abgeglichen. Ausführbare Artefakte bleiben inaktiv. `.git`-/Build-Artefakte oder fremde Skripte werden nicht gestartet.

## Diff- und File-Contract
`P09_CHANGED_FILE_MANIFEST` mit `baseline_revision`, `target_revision`, Dateipfad, Änderungsart `created|modified|deleted`, `before_sha256` (wo vorhanden), `after_sha256` (wo vorhanden), `scope_ref`, `source_ref`, `size_bytes`, `content_ref`. Gelöschte Dateien benötigen belegte Baseline-Bytes und eine erlaubte Löschoperation; modifizierte Dateien brauchen Baseline und neue Bytes oder einen expliziten, ungelösten `UNREACHABLE_REPO`-Befund. Geänderte Dateien außerhalb expliziter Unit-Grenzen → `WRONG_SCOPE` und blockieren Approval.

## Attribution und Konflikte
P08 liefert Candidate/Attribution. P09 akzeptiert nur `BOUND` und aktuelle Snapshot-/Attempt-/Unit-/Package-Bindung. `AMBIGUOUS`, `CONFLICT`, `UNKNOWN_ORIGIN`, `STALE`, `PARTIAL` bleiben unfreigegeben; explizite manuelle P03-Attribution mit Actor/Provenienz ist zulässig, erzeugt aber keine positive Codeprüfung. Idempotenter Import identischer Bytes darf keinerlei zusätzlicher Acceptance-Event auslösen. Gleiche logische Revision mit anderen Bytes verlangt neuen Attempt und menschliche Konfliktentscheidung.

## Atomizität
Staging und überprüfter Ledger-Commit getrennt. Bei unterbrochenem Import, Race, Quota, Hashabweichung oder Graphkonflikt kein halber Commit und keine Gateschaltung. Der Originalbytebeleg wird nach konfigurierbarer Datenschutz-/Retention-Policy nachvollziehbar gespeichert oder sicher verworfen, nie unsichtbar modifiziert.
