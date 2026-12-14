# P06 Governance 05 — P07-Übergabe, Dependency Lock und Phasenabschluss

## Accepted Source Object
P07 darf ausschließlich die **Current Approved** Spezifikationsmenge konsumieren: vollständige, unveränderte Yin-/Yang-Bytes (nur tatsächlich erforderliche Typen pro genehmigtem Mode), Source-/Template-/Snapshot-Hashes, Owner-/Scope-/Work-Unit-Abdeckung, Gate-A-Report, tatsächliche human/authority Review-Refs, P03 Approval/Journal und Current Freshness. Alle abhängigen P05-Pläne müssen aktuell genehmigt sein.

## Interface-Felder
`approved_spec_snapshot_ref`, `project_id`, `genesis_snapshot_id`, `p05_module_plan_revision`, `p05_package_plan_revision`, `source_manifest_ref`, `spec_document_index_ref`, `coverage_map_ref`, `gate_a_report_ref`, `approval_ref`, `scope_mode_map`, `required_work_unit_ids[]`, `dependency_refs[]`, `content_hashes[]`, `freshness=CURRENT`.

## Was P07 dann tun darf
Nur ein **Handoff** zur externen Erstellung von `AGENTS.md`, `CONTEXT.md` und `ACCEPTANCE.md`, mit bereits eingefrorenem Work-Unit-/Owner-Plan, Quellverträgen, erforderlichem Kontext und Acceptance-Quellen. Diese drei Dokumente werden von externem Agent erzeugt und danach in P07 (Gate B) geprüft. P06 schreibt sie nicht und markiert kein Package als implementiert.

## Integration mit P08/P09
P08 transportiert/retourniert optional über offene Tooladapter, immer mit manuellem Fallback; P09 prüft später Quellcode gegen genehmigte Verträge und externe Testevidenz. P06-Approval darf nicht vor P07/09 fälschlich als Code-/Projekt-Freeze interpretiert werden.

## Architekturabschluss/Blocker
Diese Dokumentation kann vollständig geprüft werden, obwohl noch keine echte IFA-App existiert. Historische Template-Weitergabelizenzen sind eine **Runtime-/Distribution-Hard-Gate-Abhängigkeit**, nicht ein Beweisfehler der Architektur. Wenn eine konkrete P07-Ausarbeitung ohne P06-Dokumentationsbelege versucht wird, hart stoppen. Nächste Architekturphase nach dokumentiertem P06: `P07_IMPLEMENTATION_PACKAGES_AND_GATE_B`.
