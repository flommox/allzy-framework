---
id: ifa.p03.10_evidence_and_approvals
phase: P03
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
p02_sha256: 68787e63a90789c64f358a77f2b25b671a45f05d7b1ebe0043ec6ba42f6f82bd
requirement_anchors: IFA-DAT-005, IFA-DAT-006, IFA-DAT-007, IFA-DAT-008, IFA-DAT-009
language: de
---

# P03.10 — Evidence, Approvals und Trennung von Fortschritt und Nachweis

## Verschiedene Evidenzarten
- `STRUCTURAL`: durch die App belegbar (Schema, Felder, Hash, Reference, Count, Manifest).
- `STATIC_CONTRACT`: durch explizit definierte deterministische Validatoren nachweisbare Vertragsbeziehung.
- `EXTERNAL_SEMANTIC_REVIEW`: Mensch/Agent außerhalb IFA bewertet Inhalt. Report muss Review-Gegenstand, Prüfer, Methode, Grenzen dokumentieren; ohne überprüfbare Provenienz `NEEDS_REVIEW`.
- `EXTERNAL_RUNTIME`: Build/Test/Integration/Security außerhalb IFA ausgeführt. Behaupteter Test ohne Logs/auswertbaren Nachweis → `EVIDENCE_UNVERIFIED`.
- `MANUAL_PROGRESS`: Checkbox/Abhaken; keine technische Evidenz, kein Ersatz für Mandatory Checks.

## Reportdaten
Ein Report ist immutable und enthält `gate`, `input_snapshot_id`, `algorithm_revision`, `checks[]` mit `check_id`, `status` (PASS/FAIL/BLOCKED/NEEDS_REVIEW/NOT_RUN/NOT_APPLICABLE), `severity`, `mandatory`, `input_refs`, `actual`, `expected`, `evidence_refs`, `limitations`. Ein Bericht ist gültig ausschließlich für genau die Input-Hashmenge, gegen die er ausgeführt wurde.

## Approvals
`Approval` wird nur über lokale bestätigte Useraktion oder zuvor ausdrücklich autorisierte, deterministisch prüfbare Policy mit ausreichender Evidence erstellt. Für jede Entscheidung werden `actor_id`, `timestamp`, `snapshot_id`, `report_id`, `scope_ref`, `decision` und `authority_basis` erfasst. P03 setzt als sichersten Default die ausdrückliche menschliche Freigabe; bei unklarer Autorität bleibt `PENDING` und nicht `APPROVED`.

## Widerruf und Stale
Genehmigungen werden nicht überschrieben. `REVOKE` schreibt ein neues Ereignis mit `previous_approval_id` und Begründung. Eine Source-Änderung schreibt `STALE` für aktuelle Projektionen, während historisches Approval erhalten bleibt. **Eine historische PASS-Prüfung darf weiterhin als historisches Ereignis angezeigt werden, aber nicht als aktueller Projektstatus.**

## Cross-Project/Release
Eine Arbeitsunit kann Gate C bestanden haben, aber Package oder Projekt bleiben offen, solange Work-Unit-Manifest, Cross-Package-Abhängigkeiten oder externe Integrationsevidence fehlen. „100% dokumentiert“ ist kein „100% umgesetzt“ und kein Release-Nachweis. Die UI muss die jeweilige Ebene ausdrücklich anzeigen.
