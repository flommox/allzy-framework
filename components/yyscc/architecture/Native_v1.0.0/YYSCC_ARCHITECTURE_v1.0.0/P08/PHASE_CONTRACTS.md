---
phase: P08
status: ARCHITECTURE_FINAL_FROZEN
kind: normative-contract-register
---
# P08 – Zehn normative Evidence-Verträge

## P08-EVD-001 / YYSCC-EVD-001 – Lock-bound Manifest and Proof
**MUST:** Jeder Beleg führt einen Identitätsverbund aus `run_id`, `scope_id`, atomarem Lock-Digest und den fünf Baseline-Digests (Spec, Code, Policy, Tool, Environment) sowie dem Pflicht-Test- und Contract-Inventar. Lokale oder externe Storage-Refs sind nur gültig, wenn die tatsächlichen Bytes gegen Content-Digest und Datensatzidentität geprüft wurden. Zwei separate Belege aus unterschiedlichen Runs dürfen nicht zu einem qualifizierten Beweis vermischt werden. **Failure:** `LOCK_MISMATCH`/`BASELINE_DRIFT`, zwingend keine Qualifizierung. **Acceptance:** Positive Bindung mit allen sechs Teilklassen plus Inventar; Negative mit verändertem Code- oder Policy-Hash.

## P08-EVD-002 / YYSCC-EVD-002 – Independent Provenance and Trust
**MUST:** Evidence-Produzent, Schlüssel/Collector, Verifikationsmethode, Trustprofile, Attestation-Subject, Statement, nonce und Verifikationsstatus werden explizit nachgewiesen. Der im Code handelnde Agent hat keine implizite Qualifizierungsautorität. Ein selbst deklarierter Issuer oder lokaler Eigen-Key ist ohne vom Host-Owner **vorab autorisierten** Trustkontext nicht vertrauenswürdig. **Failure:** `UNTRUSTED_ISSUER`, `SIGNATURE_NOT_VERIFIED` oder `UNKNOWN`.

## P08-EVD-003 / YYSCC-EVD-003 – Anti-Tamper across Artifact, Oracle and Results
**MUST:** Parser prüfen Signature/Content-Digest über tatsächlich gelesene Artefaktbytes, nicht über Trust-Me-Metadaten. Approvals für Testdefinitionen und Orakel werden getrennt vom Testcode fixiert. Änderungen in Assertion-Semantik, Inputs, erwarteten Negativfällen, Runneroutputs und Evidence-Protokollen machen betroffene Belege ungültig. Kein `PASS` aus modifiziertem Test oder manuell grün gefärbtem JSON. **Failure:** `ARTIFACT_TAMPERED`, `TEST_DEFINITION_CHANGED`, `ORACLE_DRIFT`.

## P08-EVD-004 / YYSCC-EVD-004 – Stable Requirement/Test Denominator
**MUST:** Inventar stammt von der autorisierten Normrevision (P02/P03). Für jede Pflichtprüfung muss ein genehmigtes Definition+Oracle-Paar und ein tatsächlicher, qualifizierbarer Ausführungsbeleg oder formaler Beweis existieren. Entfernte Tests, N/A-Manipulationen und verschobene Contracts dürfen den Nenner nicht still reduzieren. Evidence-Qualifizierung darf eine Coverage-Zahl nicht selbst erhöhen. **Failure:** `TEST_REMOVED`, `MISSING_TEST`, `COVERAGE_INCOMPLETE` im Handoff.

## P08-EVD-005 / YYSCC-EVD-005 – Protected Reproducibility Bundle
**MUST:** Repro-Paket bindet Input-/Tool-/Dependency-/Environment-Refs, benötigte Versionen, autorisierte Kommandos und erkannte Nichtdeterminismusquellen. Kein Roh-Credential und keine still vorausgesetzten persönlichen Accounts. Secret-Placeholder mit lokalem Scope, Replay-Simulation oder explizit `NOT_REPLAYABLE`. Keine automatische Ausführung aus einem exportierten Manifest. Fehlender notwendiger Input bedeutet nicht reproduzierbar. **Failure:** `MISSING_REPRO`/`UNKNOWN`.

## P08-EVD-006 / YYSCC-EVD-006 – Freshness, Expiry and Revocation
**MUST:** Evidence wird zeitlich gegen vertrauenswürdige Timestamp-/Checkpoint-Fakten, Schlüsselgültigkeit, Aufbewahrungs- und Widerrufszustand geprüft. Neue Policy, Code, Toolchain, Testdefinition oder Revocation kann vorherige Qualifikation aufheben. Offline-Audit enthält `snapshot_valid_at` und `revalidation_required_at`; bei unbekannter Aktualität `UNKNOWN`. **Failure:** `EXPIRED`, `KEY_REVOKED`, `REVOCATION_UNKNOWN`, `BASELINE_DRIFT`.

## P08-EVD-007 / YYSCC-EVD-007 – Append-only / Tamper-evident History
**MUST:** Ein Run-Ledger erfasst `RUN_CREATED`, Evidence-Ingest, Qualifikation, Widerruf, Recheck, Sperre, Versiegelung und Ersetzung append-only oder mit nachweisbarer Ersatzkette. Sequenzen sind lückenlos, prev-event-digest stimmt, Checkpoint wird in einer getrennt vertrauenswürdigen Sphäre verankert. Eine archivierte Folge darf nicht durch eine scheinbar identische „jüngste PASS“-Datei ersetzt werden. **Failure:** `EVIDENCE_INVALID`.

## P08-EVD-008 / YYSCC-EVD-008 – Integrity does not grant Authority
**MUST:** Trust-Root, Identität, Schlüsselusage, Rollen-/Methodenberechtigung und Revocation sind eigene Entscheidungsdimensionen zusätzlich zum Digestvergleich. Kein Default „alle Signaturen vertrauen“. Trust-Roots sind host-/projektbestimmt, Versionen werden im Lock gebunden; Key Rotation hat eigenständige Gültigkeitsfenster. Bei Replay auf einem anderen Host wird dessen Policy erneut angewendet. **Failure:** `UNTRUSTED_ISSUER`, `POLICY_MISMATCH`, `UNKNOWN`.

## P08-EVD-009 / YYSCC-EVD-009 – Reference-based Confidentiality and Retention
**MUST:** Belege referenzieren sensible Inhalte per Digest/geschütztem Locator, anstatt vollständige Quelltexte oder Testdaten in öffentliche Reports zu kopieren. Content-Klassifikation, redigierte Exporte, configurable Retention/Löschung, sichere Linkauflösung, ACL- und Löschprotokoll sind zu spezifizieren. Ein public Report darf keine geheime Location, Credential oder nicht autorisierte Code-Auszüge enthalten. **Failure:** `SECURITY_POLICY` und kein unsicherer Export.

## P08-EVD-010 / YYSCC-EVD-010 – Detached Offline Verifiability
**MUST:** Ein abgetrenntes Auditpaket umfasst bzw. referenziert Report, Evidence, Qualifikationen, Manifest, Trust-Policy, geprüfte Root-Fingerprints, Revocation-Snapshot, Chain-Head und benötigte Byte-Receipts. Offline wird tatsächliche Krypto-/Hashvalidierung erneut ausgeführt, soweit Nachweise vorliegen. Ergebnis ist zeitgebunden `VERIFIED_AT_SNAPSHOT`, `INVALID`, `INCOMPLETE` oder `UNKNOWN`, **niemals eigenständiger Release-PASS**. Ohne gültigen signierten Snapshot ist aktueller Widerruf nicht belegbar. **Failure:** `EVIDENCE_INVALID`/`UNKNOWN`.

## Rechtsfolgen in der Gate-Pipeline
Die `QUALIFIED`-Markierung gilt sowohl für einen vertrauenswürdigen **PASS** als auch für einen vertrauenswürdigen **FAIL**. Ob ein normativer Contract wirklich erfüllt ist, entscheiden die auswertende P04-/P03-Verknüpfung und die methodisch zulässigen P05/P06/P07-Ergebnisse. `UNKNOWN` ist keine negative Aussage über den Produktcode; es ist ein blocker wegen unzureichendem Beweis.

## Statusnorm
`ARCHITECTURE_FINAL_FROZEN` bezeichnet ausschließlich den Spezifikationsstand dieser P08-Dateien. Der Checker ist nicht implementiert. Es wurden keine kryptografischen Verifikationen gegen echte Issuer durchgeführt. Die Architektur-Abnahmetests sind separat als geplante Szenarien ausgewiesen.
