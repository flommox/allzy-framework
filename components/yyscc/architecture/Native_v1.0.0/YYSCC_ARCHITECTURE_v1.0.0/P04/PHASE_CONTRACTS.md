---
phase: P04
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: GATE_ENGINE
---

# P04 – Dreizehn normative Gate-Engine-Verträge

## Normative Eigentümerschaft
Die folgenden 13 P04-Verträge bilden jeweils genau eine P00-Owner-Anforderung ab. Alle sind MUST, zusätzlich gelten die referenzierten P00–P03-Invarianten. Die Detaildokumente konkretisieren die Regeln und enthalten kein produktives Executable.

## P04-BC-001 – Fail-Closed Default-Gate
**Requirement:** `YYSCC-GAT-001`. **Norm:** Das Release-Gate ist standardmäßig geschlossen. Nur ein vollständig qualifizierter, konfliktfreier, unveränderter, anwendbarer und durch vertrauenswürdige Evidence gedeckter Pflichtumfang kann PASS erzeugen. Alle anderen Konstellationen liefern BLOCKED mit Ursachen.

**Positives Akzeptanzorakel:** Geschlossenes Inventar mit einem gültig belegten MUST-Kriterium und keinem weiteren Blocker erreicht PASS; 480/500 erreicht BLOCKED.

**Negativorakel:** UNKNOWN, NOT_RUN, ERROR, fehlende Evidence, leeres Inventar oder offene Source-Closure können keinen PASS erhalten.

**Normative Vertiefung:** `PHASE_AGGREGATION_AND_POLICY.md`. **Consumer:** weitere P05–P12, kein externer Produktzwang.

## P04-BC-002 – Exakter Gate-Scope eingefroren
**Requirement:** `YYSCC-GAT-002`. **Norm:** Jeder Run bindet die fünf P00-Baseline-Digests für Spec, Code, Policy, Tool und Environment sowie die vollständig resolvierten Source-/Contract-/Methodensätze. Ein geänderter Hash, Snapshot, Security-Policy- oder Prüfprofilbezug erfordert einen neuen Run.

**Positives Akzeptanzorakel:** Report, Entscheidung und Handoff enthalten dieselbe fünfteilige Digest-Tuple; atomare Locks und Scope-IDs können reproduziert werden.

**Negativorakel:** Eine neue Code-Revision darf den alten PASS selbst bei identischer Branch-Bezeichnung nicht erben.

**Normative Vertiefung:** `PHASE_PREFLIGHT_AND_LOCK.md`. **Consumer:** weitere P05–P12, kein externer Produktzwang.

## P04-BC-003 – Getrennte Criterion-Statuswerte
**Requirement:** `YYSCC-GAT-003`. **Norm:** Criterion-Resultate erhalten ausschließlich PASS, FAIL, UNKNOWN, NOT_RUN, ERROR oder NOT_APPLICABLE. Status, Grund, Geltung, Belegmethoden und Evidence-Referenzen bleiben getrennt und maschinenlesbar; ein Gate erhält nur PASS oder BLOCKED.

**Positives Akzeptanzorakel:** Alle sechs Criterion-Statuswerte werden anhand eigener Regeln klassifiziert, N/A ist nur mit gültiger Autorisierung zulässig.

**Negativorakel:** Runner-Abbruch wird nicht als Implementierungs-FAIL etikettiert; unbestätigtes N/A wird nicht PASS.

**Normative Vertiefung:** `PHASE_AGGREGATION_AND_POLICY.md`. **Consumer:** weitere P05–P12, kein externer Produktzwang.

## P04-BC-004 – Keine 100-%-Label für Ausnahmeprofile
**Requirement:** `YYSCC-GAT-004`. **Norm:** Der strict Release-PASS darf keine Waiver, inoffiziellen Ausnahmen, Schwellenabsenkungen, offenen Pflichtinventare oder unzureichend belegten verpflichtenden Verträge enthalten. Custom-/Diagnostic-Profile dürfen nur als ausdrücklich nicht-strikte Entscheidung exportiert werden und kein P00 Release-PASS ausstellen.

**Positives Akzeptanzorakel:** Ein strict PASS entsteht ohne Waivers und mit voller erforderlicher Abdeckung; Custom/Diagnostic meldet keine strikte Freigabe.

**Negativorakel:** Waiver wird als 100-%-Conformance ausgewiesen oder ein nicht-strikter Profilwert als strict etikettiert.

**Normative Vertiefung:** `PHASE_AGGREGATION_AND_POLICY.md`. **Consumer:** weitere P05–P12, kein externer Produktzwang.

## P04-BC-005 – Vollständige Preflight-Verifikation
**Requirement:** `YYSCC-GAT-005`. **Norm:** Vor Executor-Start werden Format, Source-Authority, Inventarvollständigkeit, P02 Lock, P03 Trace/Applicability, Policy/Trust, erforderliche Capabilities, Code-Snapshot, Environment, Ausführungsfreigabe und sichere Adapter-/Sandbox-Bedingungen geprüft. Fehlende Prerequisites blockieren statt zu raten.

**Positives Akzeptanzorakel:** Preflight-Checkliste dokumentiert jede Pflichtprüfung, ihren Status, Ursprung und klare Blockursache.

**Negativorakel:** Verifikation startet mit ungeklärter Yang-Referenz oder nicht genehmigter Ausführung.

**Normative Vertiefung:** `PHASE_PREFLIGHT_AND_LOCK.md`. **Consumer:** weitere P05–P12, kein externer Produktzwang.

## P04-BC-006 – Deterministische Resultataggregation
**Requirement:** `YYSCC-GAT-006`. **Norm:** Die Gate-Reduktion ist versioniert, rein aus gebundenen Eingaben und festem Regelwerk ableitbar, unabhängig von paralleler Task-Fertigstellungsreihenfolge. Duplikate, widersprüchliche Evidence, unauflösbare Referenzen oder unsichere Trust-Claims blockieren; kein Mehrheitsvotum.

**Positives Akzeptanzorakel:** Permutation derselben qualifizierten Belege und Statuswerte ergibt identisches kanonisches Entscheidungsergebnis.

**Negativorakel:** Später eingegangener PASS überstimmt früheres valides FAIL ohne definierte Konfliktregel.

**Normative Vertiefung:** `PHASE_AGGREGATION_AND_POLICY.md`. **Consumer:** weitere P05–P12, kein externer Produktzwang.

## P04-BC-007 – Selbstständiger Engine-Zustandsautomat
**Requirement:** `YYSCC-GAT-007`. **Norm:** Nur P00-zugelassene Run-Transitionen sind legal; jeder Zustandswechsel wird append-only und revisionsgebunden dokumentiert. PASSED, BLOCKED und CANCELLED sind terminal. Folgeläufe benötigen neue run_id und optional parent_run_id.

**Positives Akzeptanzorakel:** Deterministische Replay-Transitionen enden terminal mit denselben Ergebnissen; ungültige Transitions werden verworfen.

**Negativorakel:** Terminales PASSED springt durch einen späteren Adapter-Callback in VERIFYING.

**Normative Vertiefung:** `PHASE_STATE_MACHINE.md`. **Consumer:** weitere P05–P12, kein externer Produktzwang.

## P04-BC-008 – Timeout, Cancellation und Runner-Fehler eindeutig
**Requirement:** `YYSCC-GAT-008`. **Norm:** Abgebrochene, übersprungene, abgelaufene und fehlgeschlagene Prüftasks sind eindeutig klassifiziert. Ausführungsfehler werden ERROR, nicht ausgeführte Pflichten NOT_RUN, nicht entscheidbare UNKNOWN; valid belegter Spezifikationsbruch FAIL. Ein Cancel blockiert und stoppt weitere Ausführung.

**Positives Akzeptanzorakel:** Timeout erzeugt ERROR und RUNTIME_ERROR; Prerequisite-Skip erzeugt NOT_RUN; Cancel erzeugt BLOCKED/CANCELLED.

**Negativorakel:** Timeout wird PASS oder fälschlich Contract-FAIL; ausstehende Pflichten verschwinden aus Report.

**Normative Vertiefung:** `PHASE_ERRORS_AND_RETRY.md`. **Consumer:** weitere P05–P12, kein externer Produktzwang.

## P04-BC-009 – Spec-Konflikte von Codefehlern unterscheiden
**Requirement:** `YYSCC-GAT-009`. **Norm:** Ein Widerspruch der normativen P02-Quelle ist SPEC_CONFLICT und adressiert den Spec-Owner; fehlende Source-Norm ist SPEC_GAP. Nur belegte Implementierungsverletzungen werden als CONTRACT_FAILURE an den Implementer übergeben.

**Positives Akzeptanzorakel:** Jede Fehlerklasse enthält passende Rolle, block reason und Ursache ohne automatische Spec-Mutation.

**Negativorakel:** Unentscheidbare Yang-Definition wird als Coding-Bug an einen Repair-Agenten vergeben.

**Normative Vertiefung:** `PHASE_ERRORS_AND_RETRY.md`. **Consumer:** weitere P05–P12, kein externer Produktzwang.

## P04-BC-010 – Keine ungesicherte Gate-Selbstausnahme
**Requirement:** `YYSCC-GAT-010`. **Norm:** Policy-Mutationen, Waiver, Freigabe-Thresholds und Source-Änderungen dürfen nicht während eines Runs wirksam werden. Neue Policy braucht autorisierte, überprüfbare Änderung mit neuer Revision/Hash und frischen Run. Digest dokumentiert Inhalt, Authentisierung wird separat geprüft.

**Positives Akzeptanzorakel:** Geänderter Policy-Digest oder fehlender Autorisierungsbeleg blockiert mit POLICY_MISMATCH.

**Negativorakel:** Caller ändert `allow_waivers` nach Preflight und übernimmt alten PASS.

**Normative Vertiefung:** `PHASE_POLICY_AUTHORITY.md`. **Consumer:** weitere P05–P12, kein externer Produktzwang.

## P04-BC-011 – Freshness aller benötigten Evidenz
**Requirement:** `YYSCC-GAT-011`. **Norm:** P04 konsumiert P08 Trust-/Freshness-Bewertungen; nur für dieselbe gebundene Baseline, vorgesehene Verifikationsmethode, gültigen Issuer, unverfallene Gültigkeit und gültige Assertions darf eine Criterion-Deckung entstehen. P04 definiert die Gate-Nutzung, nicht den Evidence-Crypto-Algorithmus.

**Positives Akzeptanzorakel:** Eine attestierte Evidence-Referenz deckt ausschließlich die exakt passende verpflichtende Method/Scope-Kombination.

**Negativorakel:** Alte oder fremde Evidence wird von P04 als bestandener aktueller Check gezählt.

**Normative Vertiefung:** `PHASE_EVIDENCE_AND_RECHECK.md`. **Consumer:** weitere P05–P12, kein externer Produktzwang.

## P04-BC-012 – Abhängige Prüfungen korrekt planen
**Requirement:** `YYSCC-GAT-012`. **Norm:** Prüftasks bilden einen expliziten zyklenfreien DAG; Pflichtknoten müssen erreichbar, Fähigkeiten vor Start vorhanden und Prerequisites vor Ausführung erfüllt sein. Scheitert eine Voraussetzung, wird der Nachfolger als SKIPPED/NOT_RUN sichtbar und das Gate blockiert.

**Positives Akzeptanzorakel:** Topologische Ausführung respektiert alle Depends-On-Kanten; parallele unabhängige Checks bleiben möglich.

**Negativorakel:** Task ohne erfüllte Prerequisites bekommt COMPLETED/PASS oder wird still aus Denominator entfernt.

**Normative Vertiefung:** `PHASE_DAG_AND_SCHEDULING.md`. **Consumer:** weitere P05–P12, kein externer Produktzwang.

## P04-BC-013 – Keine Verwechslung von Checker-Bewertung und Deployment-Gate
**Requirement:** `YYSCC-GAT-013`. **Norm:** P04 erzeugt ein strikt gebundenes Gate-Entscheidungsobjekt und einen neutralen Enforcement-Handoff. Externe Controller müssen ihn aktiv und fail-closed durchsetzen; der Checker behauptet nicht, externe CI-/Deployment-Systeme zu kontrollieren.

**Positives Akzeptanzorakel:** Handoff weist `external_enforcement_required=true` und nur bei strict PASS `ALLOW` aus.

**Negativorakel:** Ein deaktivierter Controller wird als garantierte Release-Sperre vom Checker behauptet.

**Normative Vertiefung:** `PHASE_ENFORCEMENT_HANDOFF.md`. **Consumer:** weitere P05–P12, kein externer Produktzwang.
