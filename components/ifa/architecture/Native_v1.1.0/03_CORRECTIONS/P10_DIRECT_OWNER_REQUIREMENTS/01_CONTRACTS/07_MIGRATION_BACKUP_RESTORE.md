---
id: ifa.p10.07_migration_backup_restore
title: "P10.07 — Migration, Backup, Restore, Datenintegrität"
version: 1.1.0
phase: P10
status: ARCHITECTURE_NORMATIVE_DOCUMENTED_NOT_IMPLEMENTED
document_type: normative_architecture

requirements:
  - IFA-SEC-002
  - IFA-SEC-009
  - IFA-SEC-010
---

# P10.07 — Migration, Backup, Restore, Datenintegrität

**Authority:** P00 v1.0.0 und die unveränderten P01–P09-Originalverträge; P10 ist ausschließlich für Querschnittssicherheit, QA, Nachweise und Freeze-Governance zuständig. **Keine Änderung** an bestehenden Owner-Verträgen. **Produktgrenze:** IFA konfiguriert, paketiert, importiert, prüft und dokumentiert; sie führt keine KI, Agenten, Build-, Test- oder Projektprogramme aus.

## Eigentum und Persistenz
Das P03-Ledger bleibt die einzige autoritative Quelle für Projektstatus, Referenzen, Snapshot-Verknüpfungen und Approvals. P10 definiert keine neue Datenbank, keinen zentralen Accountdienst und keine zweite Speicher-/Event-Runtime. Lokale Storage-Adapter müssen dieselben versionierten Schemas, `schema_version`, `project_id`, `expected_head` und Journal-Semantik erfüllen.

## Backup-Contract
Eine Sicherung referenziert den atomaren Ledger-Commit, sämtliche erreichbaren Content-Hashes, P00/Pxx-Source-Locks, Schema-/Validator-Versionen und einen vollständigen Datei-/Restoration-Index. Ein Backup kann konsistent oder unvollständig sein; aus einem unvollständigen Backup entsteht niemals `RESTORE_OK`. Secrets sollen nicht als Klartext im allgemeinen Export landen; vom Nutzer gewählte sichere Schlüsselbundbindungen sind separat zu behandeln.

## Restore-Phasen
1. **Preflight**: Quarantäne, Pfad-/Quota-/CRC-/Manifest-Prüfung, Versions- und Verschlüsselungskompatibilität, Hashprüfung.
2. **Plan**: Unveränderter Snapshot-Verweis, Zielprojekt, Kollisionen, evtl. Migration und Rollbackpfad vorbereiten.
3. **Isolierte Migration**: Wenn nötig auf temporärer Kopie mit dokumentiertem `from_version`, `to_version`, deterministischem Verfahren und Test-Goldens; Original bleibt lesbar und unangetastet.
4. **Semantische Konsistenz**: FK, Duplicate IDs, DAG-Abhängigkeiten, Ledger-CAS, Approval-/Evidence-Freshness, Source-Lock.
5. **Atomarer Commit**: Nur dann Projekt-HEAD austauschen. Bei Abbruch alten HEAD halten, temporäre Dateien sicher entfernen und `RESTORE_FAILED` dokumentieren.

## Invalidation nach Restore
Ein alter Approval darf nicht allein aufgrund passend benannter Dateien wieder aktuell werden. Snapshot-ID und Hash-Kette müssen zum restaurierten Projektzustand gehören; fehlende Eigentümer- und Testnachweise bleiben `UNVERIFIED`. Restore kann ältere Daten zurückholen, aber den Zeitpunkt der im späteren Projektstand erledigten Freigaben nicht erfinden. Bei Mehrfachwriter-Zugriff ist ein bestätigter Merge oder konfliktfreier CAS nötig.

## Abnahmeszenarien
Good backup; Delta-Backup mit fehlender Base; veränderte Bytes/Hashes; veraltetes Schema; Abbruch nach temporärer Migration; unmögliche FK; neue unbekannte Felder; beschädigter Journal-Commit; Secret versehentlich in Export; manipuliertes Approval; Restore während zweitem Writer; OS-Dateirechte; Offline-Wiederaufnahme. Technische Ausführung an einer echten Implementation erfolgt erst in einem separat freigegebenen Runtime-Test.

**Normative Requirement-Zuordnung (P10-Korrektur v1.1.0):** `IFA-SEC-002`, `IFA-SEC-009`, `IFA-SEC-010`. Die IDs sind jetzt direkt in dieser Vertragsrevision verankert; die inhaltliche Regel bleibt unverändert.
