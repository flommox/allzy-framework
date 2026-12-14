---
id: ifa.p10.05_stale_revision_concurrency
title: "P10.05 — Revisionen, CAS, Stale-Propagation und Ledger-Sicherheit"
version: 1.1.0
phase: P10
status: ARCHITECTURE_NORMATIVE_DOCUMENTED_NOT_IMPLEMENTED
document_type: normative_architecture

requirements:
  - IFA-SEC-009
  - IFA-AUD-005
  - IFA-AUD-008
---

# P10.05 — Revisionen, CAS, Stale-Propagation und Ledger-Sicherheit

**Authority:** P00 v1.0.0 und die unveränderten P01–P09-Originalverträge; P10 ist ausschließlich für Querschnittssicherheit, QA, Nachweise und Freeze-Governance zuständig. **Keine Änderung** an bestehenden Owner-Verträgen. **Produktgrenze:** IFA konfiguriert, paketiert, importiert, prüft und dokumentiert; sie führt keine KI, Agenten, Build-, Test- oder Projektprogramme aus.

## Unveränderliche Versionskette
P03 ist alleiniger Owner des Ledger- und Commitprotokolls. Alle Gate-Berichte hängen an eindeutigen konkreten Input-Snapshots (Quellen, Modulplan, Yin/Yang, Docs, Code-Evidence, Checkalgorithmus/Version). Eine Änderung an einem relevanten Input invalidiert sämtliche downstream Freigaben entlang der gerichteten Abhängigkeiten. Unveränderte Teile dürfen anhand ihrer Hashes weiterhin verwendet werden; pauschal alles grün zu halten ist verboten.

## Atomarer Commit
Jeder schreibende Vorgang akzeptiert nur den erwarteten HEAD/Commit-Digest und den vorab validierten referenziellen Zustand. Bei concurrent write oder abweichendem Erwartungsstand: `CONFLICT`, kein Last-Writer-Wins. Commit-Hash bindet gesamten relevanten Ledger-Inhalt inkl. Metadaten, Check- und Approval-Bezügen. Änderungen an Audit-Journal/Source-Ref ohne neue, gültige Revision werden als Manipulation betrachtet. Restore prüft Vollständigkeit und Referential Integrity erneut.

## Gate-Sperrformel
`GATE_APPROVED` setzt voraus: (1) relevanter Input-Snapshot `CURRENT`, (2) alle mandatory Checks tatsächlich PASS, (3) semantische/Quelle-Review, wo vorgeschrieben, belegt, (4) Actor-/Approval-Beleg gültig, (5) keine unerledigten blockierenden Findings, (6) aktuelle Algorithmus-/Policy-Version. Aufgelaufene `BLOCKED`, `NOT_RUN`, `NEEDS_REVIEW`, `UNVERIFIED` können nicht durch Häkchen, Modellwechsel oder gleichnamige Reports zu PASS werden.

## Null-Work-Unit-Package
Ein Package mit null Work Units darf existieren, wenn P05 es ausdrücklich als Governance-/Guard-Package genehmigt hat. Daraus wird kein Coding-Handoff erzeugt, keine künstliche Work Unit erstellt und kein Gate-C-Autopass abgeleitet. Erforderliche Governance-/Package-Completion-Nachweise sind eigenständig zu prüfen.

## Recovery und Replay
Doppelter Return mit identischem Hash/Attempt-ID ist idempotent, nicht ein zweiter Approval. Geänderter Inhalt unter gleicher Attempt-ID führt zu `CONFLICT/QUARANTINE`. Ein offline fortgesetztes Projekt synchronisiert nicht automatisch; beim Wiederöffnen muss die IFA den aktuellen Ledger verifizieren. Fehlerbehandlung protokolliert Report-Hash und Diff, verwirft den fehlerhaften Commit und schützt bisherig freigegebene Originalsnapshots.

## Querverträge
P05: Source- und Module Authority; P06: Gate A; P07: Gate B; P08: Transport/Attribution; P09: Gate C und Package Completion. P10 darf keine zusätzliche Statusachse wie `SECURITY_PASSED_BUT_RUNTIME_NOT_RUN` in das P03-Ledger schreiben; solche Sachverhalte gehören als typisierte Reports in die entsprechenden Domain Objects.

**Normative Requirement-Zuordnung (P10-Korrektur v1.1.0):** `IFA-SEC-009`, `IFA-AUD-005`, `IFA-AUD-008`. Die IDs sind jetzt direkt in dieser Vertragsrevision verankert; die inhaltliche Regel bleibt unverändert.
