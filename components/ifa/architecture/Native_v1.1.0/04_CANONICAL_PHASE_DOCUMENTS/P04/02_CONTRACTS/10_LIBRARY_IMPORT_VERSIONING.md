---
id: ifa.p04.10_library_import_versioning
phase: P04
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
requirement_anchors: IFA-PRO-007, IFA-PRO-012
language: de
---

# P04.10 — Library-Speicher, Import, Revision und Migration


## Offenes austauschbares Format
P04 legt einen **portablen Library-Bundle-Contract** (`P04_LIBRARY_BUNDLE.schema.json`) fest: `schema_version`, Versions-/Provenienzinfos, `entries[]` mit Template-/Formatprofil-Refs, SHA-256 und Namen relativer Byte-Dateien. Dieser Vertrag ist kein spezielles Serverprodukt und schreibt kein DBMS vor. Lokale Storage-Adapter dürfen Manifest/Dateien importieren, sofern sie Atomizität, Revisionshistorie und P03-Commit-Schutz erfüllen.

## Importfolge
`select → quarantine → cap/paths/duplicate checks → decode/parse schema → hash all source bytes → validate required templates/format profiles → provenance/license review → local preview/diff → user confirmation → atomic publish`. Ein Archiv mit kollidierenden Pfaden/zu großen Dateien darf keine Teiländerung an der Registry hinterlassen. Bei Kollision `id+revision` mit identischem Hash kann idempotent behandelt werden; verschiedene Bytes müssen einen expliziten Konflikt erzeugen.

## Revisionen
Originalbytes sind immutable. Eine neue Vorlage legt neue Revision an, Referenzen auf alte bleiben für bereits exportierte Handoffs erhalten. Migrationsmapping muss from/to Schema-Revision, Toolversion und geänderte Feldsemantik nennen; dry-run vor commit, Rückweg/Backup und explizite Benutzerfreigabe. Konkurrierende Änderungen an globalen und projektspezifischen Profilen nutzen P03 optimistic locking/atomare Transaktionen, kein last-writer-wins.

## Template-Lizenzen und Datenminimierung
Vorlagen können selbst nutzerprivat oder fremdlizenziert sein. Die App darf nur solche Bytebestände an externe Agenten senden, für die Freigabe und Nutzung geklärt sind. Keine Telemetrie, Cloud-Hard-Dependency, Geheimnisse im Export. Der lokale Library-Import ist optional: Framework-Defaults dürfen als überprüfbare lokale Dateivorlagen ausgeliefert werden; historische Template-URLs sind kein Verfügbarkeitsbeweis.
