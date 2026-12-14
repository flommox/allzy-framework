---
id: ifa.p05.03
phase: P05
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04
requirement_anchors: IFA-GEN-002, IFA-GEN-003
language: de
---

# P05.03 — External Genesis Result

**Normstatus:** Verbindlicher P05-Architekturvertrag; kein implementiertes System und keine autorisierte KI-Ausführung. P00 ist unveränderliche höhere Quelle, P01–P04 sind konsumierte, nicht überschreibbare Vorphasen.


## 1. Externe Genesis-Erstellung und Rückgabepflicht
Der Nutzer fügt Prompt und Quellen in die selbst gewählte KI-Umgebung ein und kann unbegrenzt Interviews/Korrekturen durchführen. Die Application verwaltet dabei nur `AWAITING_RESULT`; sie darf weder Abschlüsse des externen Chats erraten noch aus einem unvollständigen Text einen fachlich finalen Master erzeugen.

## 2. Rückgabeformate
Normformat: ZIP mit eindeutigem Masterdokument, optional offenem Fragenregister, Entscheidungsregister, Quellenindex und Anhängen. Alternativ: einzelne `md`, `txt`, `json`-Dateien mit manuell zu bestätigender Projekt- und Handoff-Zuordnung. Fremdbenannte Dateien dürfen über eine explizite Import-Mapping-Datei übernommen werden; Dateinamen allein erzeugen keine Autorität. Ein fehlendes Agentenmanifest kann durch eine **lokale, nichtnormative** Ingest-Hülle erfasst werden, ohne die Originaldatei inhaltlich umzuschreiben.

## 3. Rückgabeobjekt
`P05_GENESIS_IMPORT_RECORD` enthält `project_id`, `origin_handoff_id`, `source_snapshot_id`, `candidate_revision`, `genesis_kind`, `master_document(path,sha256)`, `source_files[]`, `source_slices[]`, `decision_refs[]`, `open_question_refs[]`, `declared_platforms[]`, `classification`, `import_actor`, `review_status`. Jedes Dokument erhält einen unveränderbaren Blob-Hash. `candidate_revision` ist nicht die freigegebene P03-Ledger-Revision.

## 4. Autoritätsschutz
Ein Modell kann behaupten, ein Thema sei entschieden oder ein Modul sei final. Die Application prüft hierfür auf bestehende Authoritätsreferenzen und markiert bei fehlendem Beleg `NEEDS_HUMAN_REVIEW`. Das menschliche Freigabegate ist vom strukturellen Import zu trennen: `IMPORT_VALID` bedeutet nicht `GENESIS_APPROVED`. Auch eine zurückgelieferte CSV/JSON-Zusammenfassung darf keine höhere Autorität bekommen als das referenzierte Masterdokument.

## 5. Umgang mit Teilantworten
Teilrückgaben bleiben `RETURN_RECEIVED_PARTIAL` im fachlichen Fortschritt; sie können per SourceRef-ID aggregiert werden, wenn keine Konflikte bestehen. Eine spätere vollständige Revision ersetzt die alte **nicht physisch**, sondern erhält neue Candidate-ID/Hash. `FAILED` bei Pflichtfehler und `NEEDS_REVIEW` bei fachlicher Unklarheit sind getrennt.

## 6. Minimaler Rückgabevertrag an externe Agenten
- Ein eindeutig referenzierbares Masterdokument oder Genesis Compact.
- Kein endgültiger Modul-/Implementation-Plan.
- Referenzen auf eingespeiste Informationen, unbelegte Bereiche explizit benannt.
- Kennzeichnung von bestätigten, vorgeschlagenen, abgelehnten und offenen Entscheidungen.
- Nachvollziehbares Schema/Manifest, falls Agent es erstellen kann; andernfalls lokaler Zuordnungsreview möglich.
- Keine Geheimnisse unnötig duplizieren.
