---
id: ifa.p10.10_schema_interface_reconciliation
title: "P10.10 — Schema-/API-Schnittstellen ohne Owner-Konflikte"
version: 1.1.0
phase: P10
status: ARCHITECTURE_NORMATIVE_DOCUMENTED_NOT_IMPLEMENTED
document_type: normative_architecture

requirements:
  - IFA-AUD-003
  - IFA-AUD-004
  - IFA-AUD-006
---

# P10.10 — Schema-/API-Schnittstellen ohne Owner-Konflikte

**Authority:** P00 v1.0.0 und die unveränderten P01–P09-Originalverträge; P10 ist ausschließlich für Querschnittssicherheit, QA, Nachweise und Freeze-Governance zuständig. **Keine Änderung** an bestehenden Owner-Verträgen. **Produktgrenze:** IFA konfiguriert, paketiert, importiert, prüft und dokumentiert; sie führt keine KI, Agenten, Build-, Test- oder Projektprogramme aus.

## Besitzer und erlaubte Korrektur
* **P03** definiert `project_id`, Source-/Ledger-Modelle, Commit, CAS, Revisions-/Approvalachsen.
* **P04** definiert Prompt-/Providerprofil, Profilrevision, Rendering- und Kontextbudget.
* **P05** definiert den extern genehmigten Modul-/Package-/Work-Unit-Plan; Package-Planung ist ein eigener Modularisierungs-Unterauftrag, **keine** neue P03-Statusachse.
* **P06** definiert formale Spezifikationskandidaten und Gate-A-Evidenz; semantische Wahrheit benötigt autorisierten Review.
* **P07** definiert den modelneutralen Drei-Dokumentensatz und Gate B; einzelne Coding-Handoffs referenzieren genau eine Work Unit.
* **P08** definiert Consent, Tool-Transport und Kandidatenstatus, einschließlich des wörtlichen Werts `SAFE_TO_PARSE`.
* **P09** definiert Coding-Return, externe Tests, Gate C, Work-Unit-Approval und Package-/Projektintegration.
* **P10** definiert ausschließlich vertikale Sicherheits-/QA-/Publikationsverträge und die Cross-Audit-Nachweise.

## Kritische Feldabbildungen
| Autoritatives Original | Empfänger | Strikter Vertrag |
|---|---|---|
| P07 Coding Handoff Index | P09 Coding Work Order | `work_unit_id`, `handoff_id`, `source_snapshot_id`, `approved_docset_digest`, `approved_spec_digest` und prerequisite refs bleiben unverändert |
| P08 Return Candidate | P09 Code Return | `claimed_*` sind vorläufig, werden erst nach Attribution an `handoff_id`/`attempt_id` gebunden; `quarantine_status = SAFE_TO_PARSE` allein bedeutet keine Gate-Freigabe |
| P03 Commit-/Statusschema | P06/P07/P09 Reports | Reports als referenzierte Domain-Objects, kein eigener konkurrierender Ledger/Statusautomat |
| P04 Profil/Prompt | P05–P09 Handoff | Nur Prompt-Layer variiert; kanonische Yin/Yang-/Drei-Dokumente bleiben gleich |
| P05 Null-Unit-Package | P07/P09 | Keine erfundene Unit, kein Coding-Task, kein Auto-PASS; Governance-Nachweise separat |
| P06 Gate A | P07 Gate B | gültige und aktuelle Spec-Digests Pflicht, kein automatischer B-PASS aus vorhandenem Docs-Text |
| P07 Gate B | P09 Gate C | geprüfte Docs + Source Snapshot + freigegebene Work-Unit-Grenze Pflicht |
| P09 Package Completion | P10 Final QA | Ein Package-Approval ist keine Projekt-/Release-Freigabe |

## Fehlerfall-Reconciliation
Ein Feld mit ähnlichem, aber anderem Namen ist nicht automatisch dasselbe; der Adapter benötigt eine versionierte, auditable Map und verlustfreien Provenienzverweis. Ändert eine Phase ihr JSON-Schema, muss deren Owner ein Version-Upgrade durchführen; P10 fügt keinen stillschweigenden Kompatibilitätsalias als Source of Truth ein. Unbekannte Pflichtfelder dürfen nicht mit Defaults gefüllt werden. Bei nicht reproduzierbarer Mappingregel `BLOCKED_SCHEMA_MISMATCH`.

## Schema-Verifikation
Alle direkt gelieferten Schema-Dateien müssen syntaktisch gültiges JSON und gegen ihre deklarierte JSON-Schema-Draft-Version valide sein. Cross-Document-Identifier- und Bytehash-Verträge werden gesondert geprüft; strukturelle Schema-PASS behauptet keine fachliche Semantik. Die unabhängige Querschnittsprüfung umfasst reale P08/P09-Property-Prüfungen und die Immutable Owner Maps P00–P09.

**Normative Requirement-Zuordnung (P10-Korrektur v1.1.0):** `IFA-AUD-003`, `IFA-AUD-004`, `IFA-AUD-006`. Die IDs sind jetzt direkt in dieser Vertragsrevision verankert; die inhaltliche Regel bleibt unverändert.
