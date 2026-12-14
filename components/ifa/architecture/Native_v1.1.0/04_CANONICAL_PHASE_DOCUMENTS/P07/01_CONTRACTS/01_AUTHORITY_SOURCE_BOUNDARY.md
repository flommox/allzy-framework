---
id: ifa.p07.01
phase: P07
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06
requirement_anchors: [IFA-DOC-004, IFA-DOC-011]
language: de
---

# P07.01 — AUTHORITY_SOURCE_BOUNDARY

**Geltungsbereich:** Verbindlicher Architektur- und Übergabevertrag. Keine tatsächliche IFA-Implementierung, KI-Inferenz, Codeausführung oder erfolgreiche produktive Dokumentenabnahme wird behauptet. Bei Widerspruch haben P00 und die jeweils zuständigen P01–P06-Verträge Vorrang; eine neue normative Produktentscheidung darf P07 nicht stillschweigend setzen.

## Auftrag und Nicht-Auftrag
P07 beginnt **erst**, wenn P05 einen aktuell genehmigten Modul-/Package-/Work-Unit-Plan und P06 einen *CURRENT APPROVED* Yin/Yang-Snapshot einschließlich Gate-A-Evidenz und autorisierter Approval bereitstellt. P07 besitzt **ausschließlich** die Materialisierung des Implementation-Docs-Auftrags als Transportartefakt, den Rückimport, die Prüfung und die Gate-B-Freigabe. P07 ist weder Spezifikations-Owner noch Implementierung, kein Generator für neue fachliche Anweisungen und kein Vermittler proprietärer Cloud-Dienste. Die App darf deterministisch serialisieren, indexieren, prüfen, versionieren und packen; sie darf die inhaltlichen drei Dokumente weder schreiben noch eine KI selbst ausführen.

## Autoritätsrang und unveränderliche Referenzen
1. P00: Produkt- und Methodik-Authority. P01: Produkt- und Capability-Grenze. P02: UI/UX. P03: IDs, Ledger, Journal, Freigaben, Freshness und Transaktionen. P04: neutrale Prompt-/Modellprofil-Verarbeitung. P05: **frozen Package-/Work-Unit-/Ownership-Plan**. P06: **approved Yin/Yang, Gate A, Traceability**. P07: nur der vorliegende Docs-Handoff-/Gate-B-Vertrag.
2. Eine Package-Revision ist durch `project_id`, `package_id`, `package_plan_revision`, `approved_spec_snapshot_ref`, den SHA-256-Satz der maßgeblichen Quellen und `work_unit_ids[]` eindeutig identifiziert. Der Datensatz wird als immutabler Snapshot verarbeitet, nicht im Import überschrieben.
3. Bezeichnung, Count, Zugehörigkeit, Reihenfolge, Preconditions, Prerequisite-Graph, Primary/Supporting/Guard-Scopes, Completion Signals und Testreferenzen der Work Units stammen ausschließlich aus P05/P06 und bleiben exakt erhalten.
4. Dokumente aus einem älteren oder abweichenden Source-Snapshot sind `STALE` und können keine Gate-B-Freigabe erhalten. Eine inzwischen geänderte Modellpräferenz ändert dagegen allein das Prompt-Overlay, nicht das fachliche Source-Snapshot.

## Verantwortungstabelle
| Owner | Schreibrechte an fachlichem Inhalt | Rolle für P07 |
|---|---|---|
| Mensch / externer Spec-Agent | Genehmigte Genesis/Yin/Yang-Änderungen ausschließlich im zuständigen P05/P06-Prozess | Quellen liefern; Review bestätigen |
| Externer Docs-Agent | `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md` | Inhalt erstellen und korrigieren |
| IFA P07 | Keine | Auftrag rendern, unveränderte Inputs bundeln, zurückgegebene Bytes prüfen und Gate-B-Status führen |
| Externer Code-Agent | Quellcode und externe Testevidenz, nur nach Gate-B-Freigabe | Nachgelagert, außerhalb P07 |

## Normative Sperren
Nicht zulässig: improvisierter Ersatz für fehlenden Gate-A-Report, automatische implizite Unit-Erweiterung, Supporting-zu-Primary-Promotion, Akzeptanzkriterien ohne Quellen, verschweigen offener Source-Referenzen, Tests als bestanden erklären ohne Evidenz, unerlaubte Weitergabe historischer Templates oder ein verdeckter KI-/Build-Aufruf. Sicherheits- und Rechtegrenzen der Vorphasen bleiben für jedes ZIP und jedes Fragment verbindlich.

## Pflichtpfad
`P05 current plan → P06 current approved specs → P07 docs task → external docs return → Gate B → authorized approval → P09 one-work-unit handoff`. P08 erweitert später nur Transport und Batch; P09 besitzt Code-/Evidence-Conformance. Ohne den aktuellen P05/P06-Satz: `DOCS_BLOCKED`, keine Prompt-Freigabe.
