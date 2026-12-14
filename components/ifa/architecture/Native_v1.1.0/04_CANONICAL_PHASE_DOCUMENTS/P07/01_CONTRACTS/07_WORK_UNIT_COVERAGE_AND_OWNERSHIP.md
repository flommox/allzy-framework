---
id: ifa.p07.07
phase: P07
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06
requirement_anchors: [IFA-DOC-005, IFA-DOC-006, IFA-DOC-007, IFA-DOC-008]
language: de
---

# P07.07 — WORK_UNIT_COVERAGE_AND_OWNERSHIP

**Geltungsbereich:** Verbindlicher Architektur- und Übergabevertrag. Keine tatsächliche IFA-Implementierung, KI-Inferenz, Codeausführung oder erfolgreiche produktive Dokumentenabnahme wird behauptet. Bei Widerspruch haben P00 und die jeweils zuständigen P01–P06-Verträge Vorrang; eine neue normative Produktentscheidung darf P07 nicht stillschweigend setzen.

## Kanonischer Work-Unit-Satz
P05 `packages[*].work_unit_ids` ist die einzige normative Paket-Mitgliedschaft; `work_units[*].package_id` muss auf denselben Package-Owner zeigen. Set-Gleichheit ist zwingend, Reihenfolge und Parallelität dürfen keine verbotene Reihenfolgenänderung bewirken. `AGENTS`, `CONTEXT` und `ACCEPTANCE` sollen **für dieselbe Unit-ID-Menge** vollständige eindeutige Bezüge enthalten. Ein Dokument darf andere Units erwähnen, aber nicht deren Verpflichtungen in dieses Package übertragen.

## Sichere Abhängigkeitsableitung
| Relationen | Normativer Owner | Gate-B-Check |
|---|---|---|
| `unit.package_id`, `package.work_unit_ids` | P05 | Bidirektionale Membership, keine Orphans, keine Duplikate |
| `owned_scope_ids`, `primary_scope_ids` | P05/P06 | Work Unit besitzt genau die erlaubten Source-Slices |
| `supporting_scope_ids`, `guard_scope_ids` | P05/P06 | Consumption-/Guard-Grenzen erhalten, nicht in Primary umdeuten |
| `prerequisite_work_unit_ids`, `prerequisite_package_ids` | P05 | Exact match, keine versteckten zusätzlichen Pre-Reqs |
| `consumes`, `provides` | P05 + genehmigte Handoffs | IO- und Schnittstellenpflichten bleiben erhalten |
| `completion_signal_refs`, `required_test_refs` | P05/P06 Source | Jede Unit bekommt source-backed Acceptance, keine Lücken |

## Unveränderlichkeit
`P07_PACKAGE_COVERAGE_MAP` enthält für jede Unit genau ein Objekt mit drei Dokumentsicht-Links sowie den Source-/Test-/Signalrefs. Die drei fachlichen Markdown-Dateien dürfen unterschiedliche Darstellungstiefen haben, nicht unterschiedliche Aufgaben. Ein Human Review ist erforderlich, wenn mehrere mögliche Interpretationen derselben normativen Verpflichtung vorliegen. Ein unvollständiger Source-Slice kann nicht als `READY` gelten.

## Reihenfolge und parallele Units
Bei zulässigen Parallelgruppen bleibt die **gemeinsame fachliche Authority** unverändert. Der Coding-Handoff in P09 benennt **eine** konkrete Unit. Zwei zulässige parallele Units erhalten getrennte Handoff-IDs und Revision-/Change-Guards. Eine an den Agenten übergebene ZIP mit mehreren Units darf niemals die implizite Erlaubnis zum gleichzeitigen Coding sämtlicher Units enthalten.

## Null-Unit und Governance
P05 `minItems: 0` ist nicht automatisch ein Fehler: explizit leere Packages können rein dokumentarische/governancebezogene Abschlusskriterien tragen. Kein künstlicher `unit-default`; Gate B prüft „zero units allowed by plan“ anhand exakter P05-Quelle. Ein Code-Handoff für eine Null-Unit ist verboten; Abschluss erfolgt nur über die tatsächlichen Governance-Signale und ohne erfundenen Code.

## Negative Contracts
Fehlende, doppelte, versetzte oder zusätzliche Unit-IDs, angehobener Supporting Scope, neue normative Tests, nicht vorhandene Completion Signals, unbelegte Pre-Reqs, Dependency-Zyklen und Package-übergreifende Ownership-Drift sind `FAILED`; unauflösbare Source-/Inhaltssemantik ist `NEEDS_REVIEW` oder `BLOCKED` je nach Pflichtstatus. P07 darf diese Fehler nicht selbst reparieren.
