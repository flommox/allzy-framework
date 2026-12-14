---
id: ifa.p00.10_data_and_state_model
title: "P00.10 — Kanonisches App-Datenmodell, Quellgraph und State"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.10 — Kanonisches App-Datenmodell, Quellgraph und State

## 1. Entitätsklassen und Ownership

Die App besitzt **nur Arbeits-/Verwaltungsmetadaten**, nicht die inhaltliche Autorität fachlicher Spezifikationen. Physisch lokal gespeichert, austauschbar exportiert und ohne verpflichtendes Backend. Persistenztechnologie (Dateien/SQLite/IndexedDB) ist Detailentscheidung in P03; normativer Datenaustausch erfolgt über versionierte neutrale JSON/Markdown-/ZIP-Verträge. Kernentitäten:

| Entität | Pflichterfassung | Verwendungszweck / Grenze |
|---|---|---|
| `Project` | `project_id`, Name, Revision, preferred_profiles, target_platforms, status | User-Workspace, keine fremde Cloud-Identität |
| `TargetPlatform` | `platform_id`, optional requirements/constraints, provenance | Mehrfachauswahl, nicht Modell/Provider |
| `ProviderProfile` | `provider_id`, Name/Kind, registrierte ModelProfiles | Beliebige externe/ lokale Modelle |
| `ModelProfile` | ID, Provider-ID, frei benannte Modellkennung, Formatprofil, Limits | Nutzungspreference, keine erfolgreiche Agenteninferenz |
| `PromptProfile` | ID, Version, Template-Hash, Phase, variables/output contract | Parametrisierte neutrale Prompts |
| `ToolAdapter` | Adapter-ID, Capabilities, transport, trust state | Optionale Dritt-App-Übergabe; deaktivierbar |
| `SourceArtifact` | source_id, name, sha256, version, source_class, access | Immutable kanonische oder externe Artefaktbytes |
| `SourceSnapshot` | snapshot_id, mapping source IDs→Hashes, created_at, authority check | Reproduzierbare Input-Versionsgrenze |
| `Requirement` | requirement_id, source_id/slice, authority/status | Human Intent; nicht im App-Algorithmus erfinden |
| `SegmentationBlock` | block_id, source slices, status, parent | Ergebnis externer Agenten |
| `Module`/`Submodule` | IDs, owner, source blocks, boundaries | Genehmigte Struktur; abgeleitet |
| `Package` | package_id, owners, deps, planned work_units, frozen baseline | Handoff-Container, Status |
| `WorkUnit` | unit_id, package_id, source refs, completion criteria, prerequisites | Exakt eine Unit je Coding-Handoff |
| `Specification` | spec_id, type Yin/Yang/Compact, scope, linked pairs, digest | Extern autorisierte Spec-Quelle |
| `ImplementationDocuments` | package_id, file refs für exakt drei kanonische Docs, digest | Extern generierte Implementierungsbasis |
| `Handoff` | handoff_id, type, source_snapshot, target_profile, prompt/content hashes, state | Transportauftrag, keine Ausführung |
| `HandoffReturn` | return_id, handoff_id, received artifacts, attribution confidence | Quarantänierter externer Rücklauf |
| `ValidationReport` | report_id, gate, check results, tested hashes, evidence refs | Prüfbericht; keine globale Produktfreigabe |
| `Evidence` | evidence_id, kind, provenance, digest, scope, trust | Nachweisstatus, keine bloße Textbehauptung |
| `Approval` | approval_id, gate, actor, timestamp, source_snapshot, report_id, status | Explizite versionierte Entscheidung |
| `Decision`/`OpenIssue` | source, owner, state, resolution | Keine automatischen fachlichen Entscheidungen |
| `AuditEvent` | event_id, actor, type, object refs, previous/next state, time | Revisionsjournal und Wiederaufnahme |

## 2. Identifier & Unveränderlichkeit

IDs dauerhaft stabil, unabhängig von Dateipfaden, Modellnamen oder Speichermethode. `*_id` Pflicht für referenzierte Objekte, UTF-8, case-sensitiv im Datenschema, aber Dateipfadkollisionen bei der ZIP-Normalisierung beachten. `content_hash` = SHA-256 der unveränderten Datei-Bytes; separate `canonical_text_hash` optional nur mit explizit versioniertem Normalisierungsalgorithmus. Hash ist Integritätsmerkmal, nicht Authentizität und nicht semantische Freigabe. Mutation eines autoritativen Artefakts erzeugt neue Revision, nicht Überschreibung des historischen Approved-Snapshots.

## 3. Minimaler Export-Datensatz

```json
{
  "schema_version":"1.0.0",
  "project":{"project_id":"proj-001","name":"Example","revision":1,"target_platforms":["desktop","web"],"status":"ACTIVE"},
  "profile_selection":{"genesis":"profile-1","segmentation":"profile-2","modularization":"profile-2","specification":"profile-3","implementation_docs":"profile-4","implementation_candidates":["profile-5","profile-6"]},
  "source_snapshots":[],
  "packages":[],
  "handoffs":[],
  "returns":[],
  "validations":[],
  "approvals":[],
  "audit_events":[]
}
```

Nur **Strukturbeispiel**, keine Behauptung einer installierten Datenbank. Definierte Felder müssen in P03 zu einem testbaren JSON Schema mit `required`, enums, formats, strict unknown-field policy, `minItems`, Unique-Constraints, foreign keys und Migrationen erweitert werden. P00 bindet die Semantik und Schutzregeln, nicht einen unnötig erfundenen DB-Stack.

## 4. Dependency-/Trace-Graph

Gerichtete Kanten mit Typ, Quellhash und Versionsgrenze. Wichtige Typen: `derived_from`, `segmented_from`, `modularizes`, `pairs_with`, `depends_on`, `consumes_contract`, `owns_scope`, `implements`, `tested_by`, `reviewed_in`, `exported_with`, `supersedes`, `related` (nur falls kein genaueres Verhältnis), `handoff_for`, `produced_by`, `invalidates`. `paired_yin`/`paired_yang` sind im kanonischen Doc-Metadatenmodell bidirektional verknüpft. Graph wird aus freigegebenen Quellen deterministisch berechnet; Indizes sind ableitbare Caches und nicht höher autoritativ als die Dokumente.

Revisions-Impact: `changed_source → affected_edges → affected_child_snapshots → affected_spec/package/workunits → reset verification to STALE/PENDING where required`. Keine pauschale globale Invalidierung ohne Scope-Beleg; unvollständiger Graph führt zu `NEEDS_REVIEW_IMPACT_UNKNOWN`.

## 5. State und Memory strikt auseinanderhalten

- **Canon docs**: derzeitige Anforderungen und Verträge.
- **Graph/Index**: Such-/Beziehungsansicht.
- **Context package**: temporär selektierte Inputmenge.
- **Task state**: laufender Bearbeitungs- und Rücklaufstand, modellneutral; kein Canon-Writer.
- **`plan.md`**: Projekt-/Taskfokus, falls Nutzerworkflow verwendet.
- **`memory.md`**: verifiziertes langlebiges Projektwissen; keine automatische Promotion von Task-/Chat-/KI-Notizen.
- **Continuity/Conversation Memory**: separates optionales historisches Kontextsystem; nicht als Autorität für aktuelle Quellen.

Die Application benötigt nur ihre projektspezifischen Verwaltungs- und Handoff-States; sie darf keines dieser etablierten Systeme ohne ausdrückliches externes Interface duplizieren oder unbemerkt deren Files schreiben. Persistierte Task-/Local-State darf von Git-/canonical graph indexing ausgeschlossen werden, sofern Nutzer es nicht ausdrücklich freigibt.

## 6. Nebenläufigkeit, Datenhaltbarkeit und Wiederherstellung

Lokale Schreibzugriffe atomar (temp → flush/fsync → rename, soweit Plattform unterstützt), schema-/revisiongeprüft; Single-Writer pro Projektzustand oder explizites optimistisches Locking mit `expected_revision`. Unterschiedliche Projekte dürfen unabhängig bearbeitet werden. Bei mehreren Appfenstern/Reimports keine Lost Updates; bei Konflikt `CONCURRENT_REVISION_CONFLICT` mit sicherem Read-only-Diff. Backup/Export mit SHA-Liste, Restore nur nach Schema-/Pfad-/Revisionprüfung, nie ungefragt existierende Approved-Releases überschreiben. Kein Remote-Sync nötig; falls später optional, seine Konflikt-/Transportregeln separat und ohne Cloudpflicht spezifizieren.

## 7. Datenminimierung

Persönliche Provider-/Konversationsdaten nicht unaufgefordert in Projekt-ZIPs schreiben. `profiles_export` auf Wunsch, standardmäßig ohne Secret Handles und Accountdaten; `handoff_export` enthält nur Target-Format-ID, nicht Account-Identität. Logs/Suchindex mit minimalem Pfad und Hash statt Vollinhalt, wenn für Nachweis ausreichend; explizite Nutzerkontrolle für Aufbewahrung, Löschung und Weitergabe.
