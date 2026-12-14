---
id: ifa.p03.02_entity_catalog
phase: P03
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
p02_sha256: 68787e63a90789c64f358a77f2b25b671a45f05d7b1ebe0043ec6ba42f6f82bd
requirement_anchors: IFA-DAT-001, IFA-DAT-002, IFA-DAT-003, IFA-DAT-004, IFA-DAT-005, IFA-DAT-006
language: de
---

# P03.02 — Kanonischer Entitätenkatalog und Datenautorität

## Entitätsregister
| Entität | Kernfelder | Autorität / Einschränkung |
|---|---|---|
| Project | `id`, `name`, `revision`, `status`, `target_platform_ids`, `profile_selections` | lokale Nutzerkonfiguration, nicht Source-Inhalt |
| TargetPlatform | `id`, `project_id`, `kind`, `constraints_ref` | mehrere pro Projekt, unabhängiger Provider-/KI-Auswahl |
| ProviderProfile | `id`, `provider_kind`, `display_name`, `revision` | frei hinzugefügt; keine Existenzprüfung eines Online-Modells behaupten |
| ModelProfile | `id`, `provider_profile_id`, `model_identifier`, `format_profile_id`, `limits` | Modellformat/Limit nur falls belegt, User-Werte als konfiguriert kennzeichnen |
| PromptProfile | `id`, `revision`, `phase`, `template_ref`, `template_sha256` | Templatebytes immer versioniert, spätere Phasen besitzen Rendering |
| ToolAdapter | `id`, `transport`, `capabilities`, `trust_state` | optional; Transport nicht Ausführungsrechte |
| Actor | `id`, `kind`, `display_label` | lokale Identität/Quelle der Freigabe, keine universelle Auth-Garantie |
| SourceArtifact | `id`, `kind`, `source_class`, `sha256`, `source_revision`, `immutable_blob_ref` | unveränderte Bytes; Fremdinhalt wird nie automatisch trusted |
| SourceSnapshot | `id`, `revision`, `members`, `snapshot_sha256` | sortiertes, eingefrorenes Source-/Hash-Set |
| RequirementRef | `id`, `authority_source_id`, `owner_scope_id`, `status` | Autorität liegt in externen Artefakten, nicht im App-Ledger |
| SegmentationBlock | `id`, `source_slice_refs`, `approval_ref`, `parent_id` | externer fachlicher Entwurf |
| Module / Submodule | `id`, `owner_scope_id`, `source_block_refs`, `parent_id` | extern genehmigte Modulgrenzen |
| Package | `id`, `module_refs`, `unit_ids`, `prerequisites`, `revision`, `current_snapshot_id` | struktureller Plan, keine fachliche Auto-Modularisierung |
| WorkUnit | `id`, `package_id`, `obligation_refs`, `required_gate_ids`, `prerequisites` | genau eine explizite Unit pro Execution-Handoff |
| Specification | `id`, `type`, `scope_id`, `source_artifact_ref`, `paired_spec_id` | Yin/Yang aus externen Quellen, nicht durch IFA erstellt |
| ImplementationDocuments | `id`, `package_id`, `agents_ref`, `context_ref`, `acceptance_ref`, `revision` | genau 3 gemeinsame Docs; Promptvarianten getrennt |
| Handoff | `id`, `stage`, `snapshot_id`, `package_id`, `work_unit_id`, `model_profile_ids`, `status` | transportierbarer Auftrag; kein Agentenjob |
| HandoffReturn | `id`, `handoff_id`, `artifact_ids`, `attribution_status`, `ingest_id` | unveränderte Importbytes, Bindung nicht blind schätzen |
| ValidationReport | `id`, `gate`, `checks`, `input_snapshot_id`, `algorithm_revision`, `status` | formal definierte Prüfungen; keine unbelegte semantische Wahrheit |
| Evidence | `id`, `evidence_kind`, `sha256`, `origin`, `verification_state`, `scope_ref` | externe Ausführung separat von formaler Prüfannahme |
| Approval | `id`, `report_id`, `snapshot_id`, `actor_id`, `decision`, `timestamp` | explicit trusted workflow; historisch unveränderlich |
| Decision / OpenIssue | `id`, `source_refs`, `owner_actor_id`, `state`, `resolution_ref` | fachlich offen heißt blockiert, bis extern entschieden |
| AuditEvent | `id`, `subject_id`, `before`, `after`, `actor_id`, `sequence`, `timestamp` | append-only, kein Auto-Approval |
| GraphEdge | `id`, `edge_type`, `from_ref`, `to_ref`, `source_snapshot_id` | nur explizite, belegbare Beziehungen |
| Attempt / Fragment | `id`, `handoff_id`, `index`, `count`, `hash`, `status` | wiederholte/teilweise externe Rückgaben bleiben unterscheidbar |

## Minimale Normalisierung
- **Entity identity:** `id` ist stabil, unabhängig von Name, Dateipfad, KI-Modell, UI-Sprache oder Content-Hash. Inhaltsgleichheit bedeutet nicht Identitätsgleichheit.
- **Revision identity:** `id + revision` bezeichnet eine unveränderliche historische Version; `current` ist eine Projektion, keine Mutation der Historie.
- **Ownership:** jedes referenzierte Objekt trägt `project_id` oder wird explizit als globales, nutzerverwaltetes Profil markiert. Kein Cross-Project-Scope-Leak; Imports fremder IDs werden erst über Namespace-Rebinding akzeptiert.
- **FKs:** alle lokal existierenden `*_id`-Referenzen und `refs[]` werden nach Schema geprüft. Externe Quellen dürfen als `UNRESOLVED_EXTERNAL_REFERENCE` geführt werden, aber nicht als vorhanden ausgegeben werden. Für einen Gate-PASS müssen normative Source-Refs vollständig aufgelöst sein.
- **Snapshots:** `members[]` enthält je `source_id` genau eine revision+hash Kombination. Ein Snapshot ist immutable; ein nachträglich geänderter Source führt zu einem neuen Snapshot.
- **Traceability:** `requirements`/`specifications`/`work_units`/`evidence` haben klare Kanten. Ein Label/ein Dateiname ist nie ausreichend, um Implementierungserfüllung zu belegen.
- **Profile:** secrets bleiben außerhalb exportierter Entitäten, nur ein lokaler sicherer Handle ist erlaubt; Handoff enthält höchstens die benötigte Formatreferenz.

## Arbeitsobjekte und Kanon
Die App darf lokale Candidate-Kopien von Yin/Yang und Implementation Docs halten. Diese sind nur Projektdaten. Bei internem Import darf sie niemals `origin=APP_AUTHORED` für semantische Inhalte setzen. `producer=EXTERNAL_USER_OR_AGENT` oder `UNKNOWN_ORIGIN`, bis die Zuordnung geprüft ist. Aussagen in einem importierten JSON (`state=APPROVED`) sind untrusted und dürfen kein Ledger-Gate setzen.
