---
id: ifa.p03.01_scope_owner_and_storage
phase: P03
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
p02_sha256: 68787e63a90789c64f358a77f2b25b671a45f05d7b1ebe0043ec6ba42f6f82bd
requirement_anchors: IFA-DAT-002, IFA-DAT-005, IFA-DAT-010, IFA-DAT-011
language: de
---

# P03.01 — Owner, Speichermodell und Architekturgrenzen

## Quelle und Ziel
P00.10 bestimmt: IFA besitzt nur **Kontrolldaten**; fachliche Dokumente stammen von Menschen oder externen Agenten. P01.09 teilt Objekte in SOURCE, PROPOSAL, DERIVED, EVIDENCE, APPROVAL, PROFILE. P02 fordert manuelle Wiederaufnahme und unterscheidbare Zustände. P03 schließt O-02, O-11 und O-17 auf Datenvertrags-Ebene: versionierter lokaler Dokument-/Journal-Speicher ist die **portable Referenzform**, ein Datenbankbackend bleibt austauschbarer Implementierungsadapter.

## Logische Schichten (keine Implementierungsarchitektur vorgeschrieben)
1. **Immutable Artifact Store:** ungeänderte Datei-Bytes, SHA256-Adressierung; vertrauensgebundene Artefaktrollen separat im Ledger. Ein Hash ist Identifikation, weder Signatur noch Freigabe.
2. **Project Ledger:** kanonische Projektmetadaten/Verknüpfungen/Status als `P03_PROJECT_LEDGER.schema.json` gültiges JSON; logischer `ledger_revision` ist eine monoton steigende Integer-Revision pro Projekt.
3. **Append-only Event Journal:** die Änderungshistorie aus bestätigten lokalen Zustandsänderungen und Freigaben; jeder Commit referenziert eine Vorrevision und die neuen Audit-Events.
4. **Derived Views:** Graphindex, Tabellen, Suchindex, Timeline, Paketstatus. Cache-Invalidierung und Rebuild sind möglich; Cache hat keinerlei Source Authority.
5. **Quarantine:** untrusted/importierte ZIP-/Datei-Bytes werden bis zur Sicherung und Zuordnung separat gehalten. Kein direktes Überschreiben des Ledgers.

## Portables Default-Layout (als Interchange-Referenz, keine Pflicht für Clients)
```text
workspace/
  projects/<opaque-project-id>/
    current.json                  # kanonischer vollständiger Ledger-Snapshot
    journal/<revision>.json       # append-only committed change set / audit events
    objects/sha256/<first2>/<hash> # unveränderte Originalbytes
    snapshots/<snapshot-id>.json  # bytegebundene Versionsgrenze
    quarantine/<ingest-id>/       # nicht vertrauenswürdige Candidate-Bytes
    backup/                       # optionale immutable Recovery-Snapshots
```
Eine plattformneutrale Storage-Schnittstelle muss dieselben **atomaren Commit-, CAS-, Snapshot-, Integritäts- und Wiederherstellungsinvarianten** erfüllen. Desktop kann Dateisysteme nutzen; eine Browser-Variante darf eine transaktionale lokale Persistenz implementieren. Keine implizite Cloud, kein synchronisierender Backend-Dienst. SQL, IndexedDB, Filesystem und API-Adaption sind mögliche Implementierungen, **keine von P03 vorgeschriebenen Anbieter/Frameworks**.

## Autoritätsregel
`ProjectLedger` enthält nur Verweise und explizite Entscheidungen. Artefaktbytes bleiben an `artifact_id`, `source_revision` und SHA-256 gebunden. Ein zurückgeliefertes Dokument mit `approval: true` ist **bloßer Fremdinhalt**, kein Approval. Nur der vertrauenswürdige Approval-Workflow darf Ledger-Approval-Records erstellen, nachdem Gate-Bedingungen erfüllt sind. Ein Prompt-/Modell-Profilwechsel ändert niemals historische Evidence oder fachliche Dokumente.

## Transaktionsgrenze
Ein Import kann zehn Dateien bereitstellen, aber es gibt **einen** validierten Ledger-Commit, der alle zugehörigen Datensätze als Candidate schreibt oder keinen. Commit einer Teilmenge ist nur als explizit `PARTIAL` markierter neuer, konsistenter Candidate zulässig; niemals als genehmigtes Package. Der App-Speicher darf physische Objekte früher schreiben; ohne referenzierenden Commit sind sie nicht sichtbar und können später bereinigt werden.

## Nicht in P03 enthalten
Keine KI-Calls, kein Code-Runner, keine semantischen Genesis-Entscheidungen, kein zwingendes Cloud-Sync, keine Multi-User-Plattform, kein Framework-Graph-Ersatz und keine obligatorische projektspezifische Repository-Konvention.
