---
id: ifa.p10.02_archive_parser_path_quotas
title: "P10.02 — Archiv-/Import-Sicherheitsvertrag"
version: 1.1.0
phase: P10
status: ARCHITECTURE_NORMATIVE_DOCUMENTED_NOT_IMPLEMENTED
document_type: normative_architecture

requirements:
  - IFA-SEC-001
  - IFA-SEC-002
  - IFA-SEC-003
  - IFA-SEC-009
  - IFA-SEC-010
---

# P10.02 — Archiv-/Import-Sicherheitsvertrag

**Authority:** P00 v1.0.0 und die unveränderten P01–P09-Originalverträge; P10 ist ausschließlich für Querschnittssicherheit, QA, Nachweise und Freeze-Governance zuständig. **Keine Änderung** an bestehenden Owner-Verträgen. **Produktgrenze:** IFA konfiguriert, paketiert, importiert, prüft und dokumentiert; sie führt keine KI, Agenten, Build-, Test- oder Projektprogramme aus.

## Zweistufiges Importverfahren
**Preflight, bevor ein Byte veröffentlicht wird:** Containerformat/Magic verifizieren, Datei-/Eintragsanzahl sowie Header-/Central-Directory-Grenzen lesen, Zip64/Encryption/Compression gesondert klassifizieren, Pfadnamen dekodieren und normalisieren, Reservierungen/Kollisionen prüfen, Gesamt- und Einzelbudgets aggregieren. Danach Streams ausschließlich in ein privates Quarantäneverzeichnis lesen, dabei die tatsächlichen entpackten Bytes, Laufzeit und Dateihashes verfolgen. Erst nach kompletter Validierung erfolgt der atomare Commit in die projektinterne Content-Addressed-Ablage.

## Pflicht-Pfadprüfung
Ablehnen: absolute/UNC/Drive-Pfade, `..`, leere/`.`-Komponenten, alternative Separatoren, NUL/Controls, NTFS ADS (`:`), Symlinks, Hardlinks und beliebige Special Files, Windows-reservierte Gerätenamen, Casefold-/NFC-Duplikate, nachlaufende Punkte/Spaces und Eintragsnamen, die Normalisierung oder Root-Containment unentscheidbar machen. Keine händisch zusammengefügten Zielpfade ohne kanonischen Root-Containment-Test nach OS-Auflösung. Keine File-Follow-Semantik; offene Handles dürfen nicht in einem anderen Verzeichnis landen.

## Ressourcengrenzen
Jeder Import benötigt begrenzte `max_entries`, `max_total_uncompressed_bytes`, `max_file_uncompressed_bytes`, `max_compressed_bytes`, `max_ratio`, `max_nesting_depth`, `max_elapsed_ms`, `max_memory_bytes`, `max_name_bytes` und `max_open_handles`. Implementierungsabhängige, konservative Defaults müssen vor Freigabe der konkreten Runtime gemessen, versioniert und in der GUI angezeigt werden. Eine Erhöhung erfordert ausdrückliche Nutzeraktion und darf die OS-Sicherheitsgrenzen nicht umgehen. Nie implizites rekursives Entpacken von Archiven, die als Nutzdaten enthalten sind.

Für den **P10-Referenztest** (nicht Runtime-Default) werden 500 Einträge, 128 MiB gesamte unverpackte Bytes, 96 MiB pro Datei, Ratio 100 für Dateien ab 64 KiB und Rekursionstiefe 0 verwendet. Diese Werte sind ausschließlich Testparameter, keine als sicher validierten Produktlimits. Das Testprogramm extrahiert keine Fremddaten.

## Manifest und Unveränderlichkeit
Der Import erfasst originale ZIP-Bytes samt Hash, Decoding-/Parser-Version, Eintragsindex, unveränderte originalen Namen, akzeptierte kanonische Namen, komprimierte und unkomprimierte Größen, Hash je gelesener Datei und Projekt-Snapshot-ID. Korrupte CRC, nicht unterstützte Kompression, unvollständige/mehrdeutige Archive oder nicht autorisierte Verschlüsselung werden abgewiesen. Man darf einen nach Fehlern übrig gebliebenen Rest nicht als vollständigen Return behandeln.

## Testverfahren
Positive Fixtures: kleines UTF-8-Archiv mit mehreren Dokumenten, leerer zulässiger Directory-Eintrag, eindeutiger Casefold-Pfad, unveränderter Bytehash. Negative Fixtures: traversal, absolute/Drive/UNC, Backslash, ADS, Unicode NFD, Namenskollision, Symlink, FIFO/Device, Verschlüsselung, CRC-Fehler, ZIP-Bombe, überhöhte Ratio, veränderte Größen, Duplicate Entry, Partial Stream, Tree-Walk Escapes, unzulässiges Archivnesting. Tests werden separat als `REFERENCE_INSPECTOR_PASS` oder später `APPLICATION_RUNTIME_PASS` klassifiziert.

## Fehlerbehandlung
Für jeden Fehler ein stabiler Code, Eintragsindex, begrenzter redigierter Pfad, Eingabehash, Parser-Version und Wiederherstellungsoption. Bei Blocker: atomarer Rollback, Ledger bleibt unverändert; der Benutzer kann die Quelle korrigieren und als neuen Importversuch wiederholen. Niemals außerhalb des erlaubten Projektordners löschen oder überschreiben.

**Normative Requirement-Zuordnung (P10-Korrektur v1.1.0):** `IFA-SEC-001`, `IFA-SEC-002`, `IFA-SEC-003`, `IFA-SEC-009`, `IFA-SEC-010`. Die IDs sind jetzt direkt in dieser Vertragsrevision verankert; die inhaltliche Regel bleibt unverändert.
