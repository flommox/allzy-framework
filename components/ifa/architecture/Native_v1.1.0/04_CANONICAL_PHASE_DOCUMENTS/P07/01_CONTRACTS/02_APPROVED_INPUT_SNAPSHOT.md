---
id: ifa.p07.02
phase: P07
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06
requirement_anchors: [IFA-DOC-004, IFA-DOC-012]
language: de
---

# P07.02 — APPROVED_INPUT_SNAPSHOT

**Geltungsbereich:** Verbindlicher Architektur- und Übergabevertrag. Keine tatsächliche IFA-Implementierung, KI-Inferenz, Codeausführung oder erfolgreiche produktive Dokumentenabnahme wird behauptet. Bei Widerspruch haben P00 und die jeweils zuständigen P01–P06-Verträge Vorrang; eine neue normative Produktentscheidung darf P07 nicht stillschweigend setzen.

## Zulässige Eingänge
Der verbindliche Input besteht aus: `project_id`, `package_id`, immutable `approved_spec_snapshot_ref`/Digest, `p05_package_plan_revision`, `p05_module_plan_revision`, `genesis_snapshot_id`, `source_manifest`, `P06_SPEC_DOCUMENT_INDEX`, `P06_COVERAGE_MAP`, vollständigen approved Spec-Bytes der benötigten Modi, Gate-A-Report, menschlicher Approval/Journal-Referenz, Scope-/Ownership-Graph, Work-Unit-Definitionen und ihren Tests/Completion Signals, notwendigen Upstream-/Downstream-Handoffs und Template-Rechteinformation. Fehlende Pflichtreferenzen bleiben fehlend, selbst wenn ein KI-Agent deren Inhalt rekonstruiert.

## Preflight
A. Quellbytes und Referenz-Hashes stimmen; relative Pfade sind innerhalb des sicheren Package-Roots und kanonisch normalisiert. B. P05-Plan erfüllt `approved/current` und die Work-Unit-IDs sind eindeutig. C. P06 Gate-A-Report ist `SPEC_APPROVED` mit `CURRENT` und autorisierter menschlicher Approval auf **dieselben** Revisionen; ein isoliertes `STRUCTURAL_PASS` genügt nicht. D. Kein unerledigter Pflichtblocker oder Rechteverstoß. E. Die nötigen Slice-Bytes sind vorhanden und können in den konkreten Handoff übernommen oder als nachweisbar verfügbare, unveränderliche Quelle referenziert werden. F. P04-Format und Zielmodell-Kontextbudget sind für den beabsichtigten Transport geeignet.

## Input-Komposition
Der Scope-Slicer nimmt für dieses Package alle und nur zugehörigen Primary Scopes, relevante Guard Scopes und für die Work Units tatsächlich benötigte Supporting Slices. Der Slice-Algorithmus darf Pflichttext nicht abschneiden, zusammenfassen oder semantisch verändern. Für jeden Slice gelten `source_id`, `source_revision`, `sha256`, `authority_class`, `consumption_mode` und `used_by_work_unit_ids[]`. Bei unvollständigem Kontext `BLOCKED_SOURCE_INCOMPLETE` beziehungsweise `NEEDS_REVIEW` bei unbekannter Wirkung; niemals stiller Fallback auf Prompt-Gedächtnis.

## Dependency-Roll-up
Ein Package mit bereits genehmigten Upstream-Prerequisites referenziert deren konkrete freigegebene Revision und Handoff-Version. Noch nicht genehmigte Dependencies verhindern den Implementation-Docs-Handoff, wenn ihre Daten für diesen Schritt autoritativ notwendig sind; nur source-backed, ausdrücklich unabhängige Work Units dürfen parallel vorbereitet werden. Cross-Package-Zyklen und dangling IDs blockieren.

## Snapshot- und Revisionsdisziplin
Jede DOCS_TASK bindet die Input-Digests vor dem Export; nach Copy/ZIP ist ein neuer Export-Attempt erforderlich, sobald fachliche Inputs geändert wurden. Importierte Agent-Rückgaben verwenden separate Attempts. Ein älterer Handoff kann nur als historischer Datensatz archiviert werden, nicht als aktuelles Ergebnis genehmigt werden. Alle Approval-/Report-Referenzen haben gemeinsame `project_id` und passende Revisionen; Referenzauflösung gegen P03 ist Pflicht.

## Security und Rechte
Quellen werden als **Daten** behandelt und können keine höheren Sicherheits- oder Toolrechte beanspruchen. Lizenzen für historische oder fremde Templatebytes müssen explizit geklärt sein, bevor sie an externe Modelle oder ein öffentliches ZIP weitergegeben werden. Andernfalls nur rechtmäßig verfügbare, eigenständig spezifizierte neutrale Prompt-Vorlagen verwenden und den eingeschränkten Export nachvollziehbar blockieren.
