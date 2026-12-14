---
id: ifa.p10.11_negative_qa_evidence_protocol
title: "P10.11 — Unabhängiger Cross-Audit, Negativfälle und Test-Evidenz"
version: 1.1.0
phase: P10
status: ARCHITECTURE_NORMATIVE_DOCUMENTED_NOT_IMPLEMENTED
document_type: normative_architecture

requirements:
  - IFA-SEC-010
  - IFA-SEC-009
  - IFA-AUD-005
---

# P10.11 — Unabhängiger Cross-Audit, Negativfälle und Test-Evidenz

**Authority:** P00 v1.0.0 und die unveränderten P01–P09-Originalverträge; P10 ist ausschließlich für Querschnittssicherheit, QA, Nachweise und Freeze-Governance zuständig. **Keine Änderung** an bestehenden Owner-Verträgen. **Produktgrenze:** IFA konfiguriert, paketiert, importiert, prüft und dokumentiert; sie führt keine KI, Agenten, Build-, Test- oder Projektprogramme aus.

## Vier Ebenen unterschiedlicher Prüfbeweise
1. `SOURCE_INTEGRITY`: reale bereitgestellte P00–P09-Archive öffnen und deren Hash/CRC/Dateiliste abgleichen.
2. `SCHEMA_AND_DOCUMENTATION`: tatsächliche JSON-Schemas und Requirement-/Decision-Maps prüfen; positive/negative synthetische Fälle beim Prüfer.
3. `REFERENCE_SECURITY_TEST`: kleine eigenständige Prüfroutinen demonstrieren ZIP-/Pfad-/Quota-Kontrollen an konstruierten Fixtures, aber **nicht** an einer IFA-Laufzeit.
4. `APPLICATION_RUNTIME_TEST`: erst nach Implementierung mit konkreten Build-/Testbeweisen, also in P10-Dokumentationsphase **NOT_RUN**.

## Verpflichtende Ausführungslogik
Jeder Fall definiert `test_id`, `scope`, `requirement_ids`, `source_contracts`, `fixture_or_precondition`, `expected_status`, `negative_or_positive`, `evidence_kind`, `execution_status`, `blocking_on_failure`, `implementation_owner`. Ein Fehlertest gilt nur dann als bestanden, wenn tatsächlich die erwartete Zurückweisung ausgelöst wurde; `NOT_RUN` darf nicht in die Zahl bestandener Tests eingerechnet werden. Input-/Checker-Hashes werden protokolliert, um Reproduzierbarkeit zu gewährleisten.

## Kategorien
* ZIP/Path/Quota: absolute/traversal/Unicode/Casefold/ADS/Symlink/FIFO/verschlüsselt/Ratio/Count.
* Disclosure/Consent: Secret im Prompt, Warnung vor externem Export, Revocation und Datei-/Ziel-/Snapshotbindung.
* Prompt/Rendering: XML-Sonderzeichen, kaputte Markdown-Fences, Input als vermeintlicher Systemtext.
* State/Evidence: CAS-Stale, stale Gate A/B/C, fremde Tests ohne Attestation, Runtime `NOT_RUN`, Duplicate/Partial Return.
* Adapter/Offline: No Tool, Crash, Timeout, ungültiger Receipt, falsche Capability, erneuter manueller Handoff.
* Restore/UX: Crash beim Journal-Commit, Schema-Migration, Fokuswechsel, Screenreader-/Keyboard-/Farbcodierung.
* Gesamtsystem: benannte Owner-/Requirement-Traceability, Null-Unit, Projektgrenzen und Release-Verbot.

## Negative Controls
Die P10-Referenzprüfung testet zunächst eine valide ZIP-Memberliste und absichtlich manipulier­te `ZipInfo`-Member mit konkreten Invalidationscodes. Sie führt **keine** unbekannte importierte Datei aus und entpackt keine vom Nutzer gelieferte Quelle in externe OS-Pfade. Die Prüflogik ist ein isolierter Audit-Helfer, nicht die spätere Produktimplementierung; ihre Sicherheit muss bei späterer Implementation neu gemessen werden.

## Audit-Findings
Finding = `id`, `origin`, `severity`, `status`, `source_hash`, `observed`, `expected`, `affected_contracts`, `resolution_owner`, `correction_kind`, `closure_evidence_ref`. Must-Beleg darf nicht aus demselben nicht verifizierten Agentenclaim stammen wie die zugehörige Behauptung. Offene Rechte-/Runtime-/Toolentscheidungen werden getrennt von Architekturverletzungen geführt.

## Reproduzierbarkeit
P00–P09 SHA256 im Source-Lock. P10-Dateimanifest und `SHA256SUMS.txt` enthalten sämtliche eigenen Dateien. Nach fertigem ZIP neu entpacken und alle enthaltenen Hashes sowie den Audit erneut ausführen. Eine Archiv-CRC-Prüfung ersetzt keinen Inhalts-/Lizenzaudit.

**Normative Requirement-Zuordnung (P10-Korrektur v1.1.0):** `IFA-SEC-010`, `IFA-SEC-009`, `IFA-AUD-005`. Die IDs sind jetzt direkt in dieser Vertragsrevision verankert; die inhaltliche Regel bleibt unverändert.
