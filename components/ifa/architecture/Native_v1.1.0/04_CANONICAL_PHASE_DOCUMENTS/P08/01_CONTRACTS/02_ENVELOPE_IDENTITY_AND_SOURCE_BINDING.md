---
id: ifa.p08.02
phase: P08
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07
requirement_anchors: [IFA-HOF-004, IFA-HOF-005, IFA-HOF-006, IFA-HOF-012]
language: de
---

# P08.02 — Handoff-Envelope, IDs, Source-Digests

**Geltung:** Normativer P08-Architekturvertrag, keine tatsächliche IFA-Implementation und keine KI-/Codeausführung. Vorphasen bleiben byteunverändert. Bei Konflikt hat P00 bzw. der fachliche Vorgänger-Owner Vorrang; Fehlstellen werden als `UNRESOLVED` dokumentiert, nicht kreativ ergänzt.


## Handoff-Envelope (canonical transport contract)
Die IFA trägt in `P08_HANDOFF_ENVELOPE` zwingend `schema_version`, `project_id`, `handoff_id`, `task_kind`, `source_snapshot_id`, `stage_contract_ref`, `output_contract_ref`, `source_manifest_digest`, `profile_snapshot_ref`, `content_digest`, `target_profile_ids[]`, `expected_return_items[]`, `transport_options[]`, `source_members[]`, `revision`, `freshness`, `package_id`/`work_unit_id` soweit fachlich erforderlich sowie den Ursprung der aktiven Gate-Freigabe. Alle IDs nutzen das P03-Namespace-Modell; P08 definiert keine Ersatz-IDs.

Die Source Members enthalten Pfad, Größe, sha256, Source-ID/Revision, öffentlich/privat erlaubte Weitergabe und den exakten Zustand `PRESENT_AND_VERIFIED`. Eine URL/LLM-Aussage ist kein Bytebeleg. Dateien, die für den Task erforderlich sind, dürfen **nie** aus Budgetgründen verdeckt weggelassen werden. P04 kann nach kontraktgerechten Inputgrenzen partitionieren, nicht semantisch kürzen.

## Erwartete Rückgabe
`expected_return_items[]` ist eine **geordnete** Liste mit logischen Namen, erlaubten Formaten, Vollständigkeitsbedingungen, optionalen `work_unit_id`s und Formatvertrag; sie stammt vollständig aus dem Stage-Owner. P07 benötigt die drei Dateien `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md`; ein Coding-Handoff fordert genau eine Work Unit; Package-Pläne oder Yin/Yang folgen ihrem eigenen Stagevertrag. Ein ZIP-Transportcontainer ist kein viertes kanonisches Nutzdokument.

## Inhaltsidentität / Hash-Domänen
- `source.sha256`: SHA256 der unbearbeiteten Originalbytes.
- `content_digest`: referenziert P04-Komposition mit der **P04-eigenen** Präfix/Digest-Konvention und ihren tatsächlichen Exportdateien; P08 berechnet ihn nicht mit eigener Algorithmik neu.
- `P08_TRANSPORT_MANIFEST`: sha256 für jede **tatsächlich exportierte** Datei, deterministische Listen nach normalisiertem Pfad sowie `root_digest` nach folgendem exakten Verfahren: `preimage = UTF8("IFA-P08-TRANSPORT-v1\n") + UTF8(canonical_json(payload_without_root_digest))`; `root_digest = "sha256:" + SHA256(preimage)`. `canonical_json` verwendet UTF-8, lexikographisch sortierte Object-Keys, keinen zusätzlichen Whitespace (JSON-Separators `,` und `:`), native Unicode-Zeichen, keine NaN/Inf/Floats und normativ vorgegebene Array-Reihenfolgen; `files[]` wird nach dem validierten relativen NFC-Pfad sortiert. Der eigene `root_digest`-Wert ist vom Preimage ausgeschlossen. Der Manifestcontainer selbst ist ebenfalls nicht in `files[]` enthalten, um eine zirkuläre Selbstreferenz auszuschließen. ZIP-Timestamp und Kompressionslayout gehören nicht in `root_digest`.
- ZIP-Datei-SHA: eigener Transportdatei-Hash für Integritätskontrollen, unabhängig vom logischen Inhaltsdigest. Kein automatisches Gleichsetzen.

## Immutable Lifecycle
Gleiches Envelope-ID+Revision+Digest ist idempotent. Gleiche ID+Revision mit anderem Source-/Content-Digest ist `CONFLICT` und wird nicht überschrieben; stattdessen wird ein neuer Handoff-Versuch erzeugt. Exportierte Daten werden nachvollziehbar versioniert. Wird ein gebundenes Input-Snapshot stale, darf kein erneut als CURRENT markierter Export erfolgen.
