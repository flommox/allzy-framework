---
id: ifa.p03.03_identifiers_revisions
phase: P03
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
p02_sha256: 68787e63a90789c64f358a77f2b25b671a45f05d7b1ebe0043ec6ba42f6f82bd
requirement_anchors: IFA-DAT-001, IFA-DAT-002, IFA-DAT-003
language: de
---

# P03.03 — IDs, Revisionen, Canonicalization und Hash-Verträge

## Identifikatoren
- Objekt-IDs: typisierter Prefix (`proj-`, `plat-`, `prov-`, `model-`, `prompt-`, `adapter-`, `actor-`, `src-`, `snap-`, `req-`, `seg-`, `mod-`, `sub-`, `pkg-`, `unit-`, `spec-`, `docs-`, `hnd-`, `ret-`, `report-`, `evid-`, `approval-`, `issue-`, `decision-`, `evt-`, `edge-`, `attempt-`, `fragment-`). Opaque IDs; Beispiele sind keine Verpflichtung zu UUIDs.
- Format für App-neue IDs: ASCII lowercase `^[a-z][a-z0-9]*-[a-z0-9][a-z0-9-]{0,95}$`; Collision-Resistant-Identifier-Generierung muss implementierungsseitig gewährleistet werden; **keine** rein inkrementelle global erratbare Identität als Sicherheitsgrenze verwenden.
- Versionsnummer: positive Integer `revision >= 1`, projektweites `ledger_revision >= 0`; monotone Zunahme und Einmaligkeit pro Objekt. Kein Zurückrollen einer zuvor committed Revision.
- Fremde Framework-/Projekt-IDs (z. B. Work-Unit-IDs) werden als `external_id`/`source_key` unverändert neben internen IDs gespeichert; sie müssen nicht dem internen Pattern folgen, dürfen aber kein Pfad sein.
- `artifact.sha256` ist exakt `sha256:` + 64 lowercase hex, berechnet über unveränderte Input-Bytes. Aus Hash allein folgt keine Identität, Herkunft oder semantische Gültigkeit.

## Content vs Metadata
**Drei verschiedene Digests:** `sha256_raw` = Hash der Datei-Bytes; `snapshot_digest` = Hash des versionierten kanonischen Member-Manifests; `handoff_content_digest` = Hash deterministischer Eingabedateien/Prompts/Outputs ohne materialisierungsbedingten Timestamp. Die Schemas führen für Transport standardisiert `sha256`, die Bedeutung wird durch den Objekttyp festgelegt. Optionale `canonical_text_hash` darf nur existieren, wenn `normalizer_id` mit Versionsnummer dokumentiert ist; niemals gleiche Hashnamen für verschiedene Normalisierungen verwenden.

## Normalisierungsregeln für strukturierte Hashes
- JSON-Kanon: UTF-8, Objektschlüssel lexikographisch sortiert, keine Insignificant Whitespace, Zahlen nur gemäß eindeutig spezifiziertem Zahlenformat; v1-Datenvertrag setzt für gehashte manifest-/snapshot-Felder ausschließlich Strings, Booleans, Integers, Arrays, Null ein. Keine Floats im Digestbereich.
- Snapshot-Preimage: `"IFA-SNAPSHOT-v1\n" + canonical_json({"schema_version":"1.0.0","project_id":...,"members":[{"source_id":...,"revision":...,"sha256":...}, ...]})`, `members` nach `source_id` sortiert. Lexikographie nach Unicode-Codepoints, keine Duplikate.
- Ledger-Snapshot-Preimage: `"IFA-LEDGER-v1\n" + canonical_json(ledger_without_derived_cache)`. Der reine abgeleitete Cache gehört nicht in den Ledger. Nicht kanonisch serialisierbare Quellen führen zu `BLOCKED_CANONICALIZATION`.
- Commit-Digest-Preimage: `"IFA-COMMIT-v1\n" + canonical_json(complete_ledger_without_commit_content_sha256)`. Die komplette Ledger-Struktur einschließlich Projekt, Entities, Graph, Journal und Commit wird berücksichtigt; **nur** `commit.commit_content_sha256` wird vor dem Hashen entfernt, sodass keine Selbstreferenz entsteht. `sha256:` + SHA-256 des UTF-8-Preimages ist der Wert von `commit_content_sha256`. Für Canonical JSON: UTF-8, Unicode nicht ASCII-escaped, Objektschlüssel sortiert, keine Whitespace-Trenner, Zahlen ausschließlich Integer, keine Float- oder NaN-Werte. Bootstrap: `ledger_revision=0`, `expected_previous_revision=committed_revision=0`, `parent_commit_sha256=null`; danach `committed_revision=expected_previous_revision+1`. Der Commit-Digest ist Integrität, keine authentifizierte Signatur.
- Implementierungsdetails zur deterministischen ZIP-Byteidentität (Zeitstempel, Rechte, NFC) werden P08/P10 finalisiert; P03 stellt die Identität der logischen Input- und Output-Mengen sicher.

## Revisionswechsel
1. Source ändert sich: neues `SourceArtifact`-Revisionsobjekt; alter `artifact.sha256` bleibt gebunden; neuer `SourceSnapshot` wird erstellt.
2. Projekt-/Package-Settings ändern sich: neue Revision der Kontrolldaten; **keine** nachträgliche Änderung historischer Exporte/Handoffs.
3. Modellwechsel: neue `Handoff`-Revision oder neuer Handoff mit neuem `ModelProfile`/`PromptProfile`-Snapshot; bisherige bereits genehmigte Yin/Yang bleiben unverändert.
4. Agentenreturn mit gleicher `return_id`, aber anderen Bytes: `CONFLICT_ID_DIGEST`; niemals „latest wins“.
5. Review/Approval: separate append-only Approval-/Revoke-Events; bestehende Einträge unverändert.

## Referenzbindung
Jede `Reference` spezifiziert (`entity_type`, `entity_id`, optional `revision`, optional `sha256`). Bei Gate-relevanten Referenzen sind Revision und Digest Pflicht. Eine fehlende oder sich verändernde Referenz blockiert bis zur exakten Neuzuordnung. Referenz auf `CURRENT`-Alias allein kann nicht Bestandteil einer eingefrorenen Approval-Kette sein.
