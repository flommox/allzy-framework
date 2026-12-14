---
id: ifa.p03.04_ledger_and_fk
phase: P03
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
p02_sha256: 68787e63a90789c64f358a77f2b25b671a45f05d7b1ebe0043ec6ba42f6f82bd
requirement_anchors: IFA-DAT-001, IFA-DAT-004, IFA-DAT-005, IFA-DAT-010
language: de
---

# P03.04 — Ledger-Struktur, Referenzielle Integrität und Schema-Policy

## Contract-Set
Normative maschinenlesbare Dateien: `03_SCHEMAS/P03_PROJECT_LEDGER.schema.json`, `P03_STATE_MACHINES.json`, `P03_RELATIONS.json`, `P03_MIGRATIONS.json`. Das Ledger verwendet JSON Schema Draft 2020-12, **closed object schema** (`additionalProperties:false`), explizite `required`-Mengen, `minItems` dort wo sinnvoll, `enum`, `pattern`, und `$defs`. Fachliche Inhalte in `SourceArtifact` werden **nicht** neu schematisiert: Referenzen/Hüllen sind IFA-eigen.

## Root Ledger v1.0.0
Pflicht: `schema_version`, `project`, `ledger_revision`, `entities`, `graph_edges`, `audit_events`, `commit`. `entities` ist ein Container typisierter Arrays. Alle nicht vorhandenen Entitätsklassen stehen als leere Arrays statt `null`. `commit` enthält `expected_previous_revision`, `committed_revision`, `actor_id`, `timestamp`, `event_ids` und einen unabhängigen Commit-Digest (getrennt vom Ledger-Hash, um rekursive Selbst-Hashes zu vermeiden). `project.id` ist der alleinige Root-Project-ID. `DRAFT` darf ohne Zielplattform gespeichert werden; `ACTIVE` setzt mindestens eine gültig referenzierte Zielplattform voraus (Schema-Conditional).

## FK- und Eindeutigkeitsregeln außerhalb des JSON-Schemas
JSON Schema validiert Struktur, **nicht** vollständige Relationen. Deshalb zusätzlich deterministisch:
- `(entity_type,id,revision)` pro Ledger unique; `id` darf nicht zwischen Entity-Klassen neu belegt werden, außer externer `source_key`.
- `entities`-Referenzen müssen den richtigen Typ und die richtige Projektscope besitzen; global gespeicherte Nutzerprofile sind explizite read-only Snapshot-Refs im Projekt.
- `WorkUnit.package_id` muss ein vorhandenes Package referenzieren; `Package.work_unit_ids` müssen genau die Work Units mit dieser Paketzuordnung enthalten (synchrones Set).
- `ImplementationDocuments` je `(package_id,revision)` höchstens einer akzeptierten Triple-Revision mit drei unterschiedlichen Blobrefs.
- `Specification.paired_spec_id` muss symmetrisch und gegentypig `YIN ↔ YANG` sein; `scope_id` muss identisch und Owner gültig; fehlendes Pair → kein Gate A.
- `HandoffReturn.handoff_id` muss auf existierenden Handoff zeigen, `attempt` zuordnen, Rücklaufrevision nicht rückwirkend umschreiben.
- Approval-Gate verlangt Report/Fresh Snapshot/Actor/zulässige Evidence; Report-Gate und Scope müssen zu Approval passen.
- Keine Zyklusbildung in `depends_on` für WorkUnits/Packages; ein Graph darf andere, ausdrücklich zyklische Kanten wie `pairs_with` enthalten.
- `source_snapshots.members`: keine doppelten SourceIDs; alle referenzierten SHA256 existieren oder als explizites `unresolved` gesperrt.
- `model_profile_ids` müssen der Projektauswahl / gültigem globalen Profil-Snapshot entsprechen, nicht Namen aus einer externen ZIP blind vertrauen.

## Import-Policy
Unbekanntes `schema_version` → `BLOCKED_UNSUPPORTED_SCHEMA`; unbekanntes Property → Fail (nicht still verwerfen). Eine höhere Minor-Version mit unbekannten Feldern wird nur über explizite Migrationsoperation übernommen, nicht durch tolerant-destructive parsing. Alle Entity-/FK-/Semantikprüfungen sind erfolgreich zu durchlaufen, bevor ein Quarantine-Import in den Projekt-Ledger committed wird.

## Indizes
Materialisierbare Views (`by_id`, `by_source_sha`, `by_package`, `by_gate`, `by_owner`, `impact_forward`, `impact_reverse`) dürfen verworfen und aus canonical ledger + artifact refs neu aufgebaut werden. View-Caches dürfen kein manuelles `verified`, `approved` oder nicht dokumentiertes `last_model` erfinden.
