---
phase: P04
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: GATE_ENGINE
---

# P04 – Vollständiges Requirement-Bindungsregister

Alle folgenden 13 Requirements sind wortinhaltlich an das eingefrorene P00-Requirement-Register gebunden; die P04-Kontrakte konkretisieren, ohne P00 oder Upstream Phasen zu mutieren. Die P04-Checkbeschreibungen sind Planungs-/Architekturinhalte, keine verifizierten Implementierungstests.

## YYSCC-GAT-001 – Fail-Closed Default-Gate
**MUST aus P00:** Fail-Closed Default-Gate

**P00-Akzeptanz:** Fehlendes oder negatives Pflichtresultat erzeugt BLOCKED

**P00-Negativfall:** UNKNOWN wird zu PASS

**P04-Norm:** Das Release-Gate ist standardmäßig geschlossen. Nur ein vollständig qualifizierter, konfliktfreier, unveränderter, anwendbarer und durch vertrauenswürdige Evidence gedeckter Pflichtumfang kann PASS erzeugen. Alle anderen Konstellationen liefern BLOCKED mit Ursachen.

**P04-Akzeptanz:** Geschlossenes Inventar mit einem gültig belegten MUST-Kriterium und keinem weiteren Blocker erreicht PASS; 480/500 erreicht BLOCKED.

**P04-Negativ:** UNKNOWN, NOT_RUN, ERROR, fehlende Evidence, leeres Inventar oder offene Source-Closure können keinen PASS erhalten.

**Owner-Dokument:** `PHASE_AGGREGATION_AND_POLICY.md`. **Norm-ID:** `P04-BC-001`. **Test-IDs:** `P04-T-001-S01` bis `P04-T-001-S08`.

## YYSCC-GAT-002 – Exakter Gate-Scope eingefroren
**MUST aus P00:** Exakter Gate-Scope eingefroren

**P00-Akzeptanz:** Report hat Baseline/Code/Environment/Policy/Adapter-Scope

**P00-Negativfall:** PASS wandert auf neuen Commit

**P04-Norm:** Jeder Run bindet die fünf P00-Baseline-Digests für Spec, Code, Policy, Tool und Environment sowie die vollständig resolvierten Source-/Contract-/Methodensätze. Ein geänderter Hash, Snapshot, Security-Policy- oder Prüfprofilbezug erfordert einen neuen Run.

**P04-Akzeptanz:** Report, Entscheidung und Handoff enthalten dieselbe fünfteilige Digest-Tuple; atomare Locks und Scope-IDs können reproduziert werden.

**P04-Negativ:** Eine neue Code-Revision darf den alten PASS selbst bei identischer Branch-Bezeichnung nicht erben.

**Owner-Dokument:** `PHASE_PREFLIGHT_AND_LOCK.md`. **Norm-ID:** `P04-BC-002`. **Test-IDs:** `P04-T-002-S01` bis `P04-T-002-S08`.

## YYSCC-GAT-003 – Getrennte Criterion-Statuswerte
**MUST aus P00:** Getrennte Criterion-Statuswerte

**P00-Akzeptanz:** PASS FAIL UNKNOWN NOT_RUN ERROR NOT_APPLICABLE validiert

**P00-Negativfall:** Ein Sammelstatus verschleiert den Grund

**P04-Norm:** Criterion-Resultate erhalten ausschließlich PASS, FAIL, UNKNOWN, NOT_RUN, ERROR oder NOT_APPLICABLE. Status, Grund, Geltung, Belegmethoden und Evidence-Referenzen bleiben getrennt und maschinenlesbar; ein Gate erhält nur PASS oder BLOCKED.

**P04-Akzeptanz:** Alle sechs Criterion-Statuswerte werden anhand eigener Regeln klassifiziert, N/A ist nur mit gültiger Autorisierung zulässig.

**P04-Negativ:** Runner-Abbruch wird nicht als Implementierungs-FAIL etikettiert; unbestätigtes N/A wird nicht PASS.

**Owner-Dokument:** `PHASE_AGGREGATION_AND_POLICY.md`. **Norm-ID:** `P04-BC-003`. **Test-IDs:** `P04-T-003-S01` bis `P04-T-003-S08`.

## YYSCC-GAT-004 – Keine 100-%-Label für Ausnahmeprofile
**MUST aus P00:** Keine 100-%-Label für Ausnahmeprofile

**P00-Akzeptanz:** strict PASS unabhängig von Waivern

**P00-Negativfall:** Waiver im strict PASS

**P04-Norm:** Der strict Release-PASS darf keine Waiver, inoffiziellen Ausnahmen, Schwellenabsenkungen, offenen Pflichtinventare oder unzureichend belegten verpflichtenden Verträge enthalten. Custom-/Diagnostic-Profile dürfen nur als ausdrücklich nicht-strikte Entscheidung exportiert werden und kein P00 Release-PASS ausstellen.

**P04-Akzeptanz:** Ein strict PASS entsteht ohne Waivers und mit voller erforderlicher Abdeckung; Custom/Diagnostic meldet keine strikte Freigabe.

**P04-Negativ:** Waiver wird als 100-%-Conformance ausgewiesen oder ein nicht-strikter Profilwert als strict etikettiert.

**Owner-Dokument:** `PHASE_AGGREGATION_AND_POLICY.md`. **Norm-ID:** `P04-BC-004`. **Test-IDs:** `P04-T-004-S01` bis `P04-T-004-S08`.

## YYSCC-GAT-005 – Vollständige Preflight-Verifikation
**MUST aus P00:** Vollständige Preflight-Verifikation

**P00-Akzeptanz:** Fehlende Source/Schema/Adapter/Trust erzeugt Blocker

**P00-Negativfall:** Start trotz fehlender Pflichtbaseline

**P04-Norm:** Vor Executor-Start werden Format, Source-Authority, Inventarvollständigkeit, P02 Lock, P03 Trace/Applicability, Policy/Trust, erforderliche Capabilities, Code-Snapshot, Environment, Ausführungsfreigabe und sichere Adapter-/Sandbox-Bedingungen geprüft. Fehlende Prerequisites blockieren statt zu raten.

**P04-Akzeptanz:** Preflight-Checkliste dokumentiert jede Pflichtprüfung, ihren Status, Ursprung und klare Blockursache.

**P04-Negativ:** Verifikation startet mit ungeklärter Yang-Referenz oder nicht genehmigter Ausführung.

**Owner-Dokument:** `PHASE_PREFLIGHT_AND_LOCK.md`. **Norm-ID:** `P04-BC-005`. **Test-IDs:** `P04-T-005-S01` bis `P04-T-005-S08`.

## YYSCC-GAT-006 – Deterministische Resultataggregation
**MUST aus P00:** Deterministische Resultataggregation

**P00-Akzeptanz:** Reihenfolge und Regelwerk versioniert

**P00-Negativfall:** Gleiche Evidence führt zu widersprüchlichem Gate

**P04-Norm:** Die Gate-Reduktion ist versioniert, rein aus gebundenen Eingaben und festem Regelwerk ableitbar, unabhängig von paralleler Task-Fertigstellungsreihenfolge. Duplikate, widersprüchliche Evidence, unauflösbare Referenzen oder unsichere Trust-Claims blockieren; kein Mehrheitsvotum.

**P04-Akzeptanz:** Permutation derselben qualifizierten Belege und Statuswerte ergibt identisches kanonisches Entscheidungsergebnis.

**P04-Negativ:** Später eingegangener PASS überstimmt früheres valides FAIL ohne definierte Konfliktregel.

**Owner-Dokument:** `PHASE_AGGREGATION_AND_POLICY.md`. **Norm-ID:** `P04-BC-006`. **Test-IDs:** `P04-T-006-S01` bis `P04-T-006-S08`.

## YYSCC-GAT-007 – Selbstständiger Engine-Zustandsautomat
**MUST aus P00:** Selbstständiger Engine-Zustandsautomat

**P00-Akzeptanz:** Erlaubte Übergänge und Abbrüche definiert

**P00-Negativfall:** Terminaler PASS wird nachträglich geändert

**P04-Norm:** Nur P00-zugelassene Run-Transitionen sind legal; jeder Zustandswechsel wird append-only und revisionsgebunden dokumentiert. PASSED, BLOCKED und CANCELLED sind terminal. Folgeläufe benötigen neue run_id und optional parent_run_id.

**P04-Akzeptanz:** Deterministische Replay-Transitionen enden terminal mit denselben Ergebnissen; ungültige Transitions werden verworfen.

**P04-Negativ:** Terminales PASSED springt durch einen späteren Adapter-Callback in VERIFYING.

**Owner-Dokument:** `PHASE_STATE_MACHINE.md`. **Norm-ID:** `P04-BC-007`. **Test-IDs:** `P04-T-007-S01` bis `P04-T-007-S08`.

## YYSCC-GAT-008 – Timeout, Cancellation und Runner-Fehler eindeutig
**MUST aus P00:** Timeout, Cancellation und Runner-Fehler eindeutig

**P00-Akzeptanz:** Resultate bei Abbruch ERROR/NOT_RUN und kein PASS

**P00-Negativfall:** Timeout erhält grüne Bewertung

**P04-Norm:** Abgebrochene, übersprungene, abgelaufene und fehlgeschlagene Prüftasks sind eindeutig klassifiziert. Ausführungsfehler werden ERROR, nicht ausgeführte Pflichten NOT_RUN, nicht entscheidbare UNKNOWN; valid belegter Spezifikationsbruch FAIL. Ein Cancel blockiert und stoppt weitere Ausführung.

**P04-Akzeptanz:** Timeout erzeugt ERROR und RUNTIME_ERROR; Prerequisite-Skip erzeugt NOT_RUN; Cancel erzeugt BLOCKED/CANCELLED.

**P04-Negativ:** Timeout wird PASS oder fälschlich Contract-FAIL; ausstehende Pflichten verschwinden aus Report.

**Owner-Dokument:** `PHASE_ERRORS_AND_RETRY.md`. **Norm-ID:** `P04-BC-008`. **Test-IDs:** `P04-T-008-S01` bis `P04-T-008-S08`.

## YYSCC-GAT-009 – Spec-Konflikte von Codefehlern unterscheiden
**MUST aus P00:** Spec-Konflikte von Codefehlern unterscheiden

**P00-Akzeptanz:** SPEC_CONFLICT eigene Klasse und ownerhandoff

**P00-Negativfall:** Fehler wird Coding-Agent zugeschoben

**P04-Norm:** Ein Widerspruch der normativen P02-Quelle ist SPEC_CONFLICT und adressiert den Spec-Owner; fehlende Source-Norm ist SPEC_GAP. Nur belegte Implementierungsverletzungen werden als CONTRACT_FAILURE an den Implementer übergeben.

**P04-Akzeptanz:** Jede Fehlerklasse enthält passende Rolle, block reason und Ursache ohne automatische Spec-Mutation.

**P04-Negativ:** Unentscheidbare Yang-Definition wird als Coding-Bug an einen Repair-Agenten vergeben.

**Owner-Dokument:** `PHASE_ERRORS_AND_RETRY.md`. **Norm-ID:** `P04-BC-009`. **Test-IDs:** `P04-T-009-S01` bis `P04-T-009-S08`.

## YYSCC-GAT-010 – Keine ungesicherte Gate-Selbstausnahme
**MUST aus P00:** Keine ungesicherte Gate-Selbstausnahme

**P00-Akzeptanz:** Signierte Policyänderung erfordert neuen Lauf

**P00-Negativfall:** Agent ändert Threshold im selben Run

**P04-Norm:** Policy-Mutationen, Waiver, Freigabe-Thresholds und Source-Änderungen dürfen nicht während eines Runs wirksam werden. Neue Policy braucht autorisierte, überprüfbare Änderung mit neuer Revision/Hash und frischen Run. Digest dokumentiert Inhalt, Authentisierung wird separat geprüft.

**P04-Akzeptanz:** Geänderter Policy-Digest oder fehlender Autorisierungsbeleg blockiert mit POLICY_MISMATCH.

**P04-Negativ:** Caller ändert `allow_waivers` nach Preflight und übernimmt alten PASS.

**Owner-Dokument:** `PHASE_POLICY_AUTHORITY.md`. **Norm-ID:** `P04-BC-010`. **Test-IDs:** `P04-T-010-S01` bis `P04-T-010-S08`.

## YYSCC-GAT-011 – Freshness aller benötigten Evidenz
**MUST aus P00:** Freshness aller benötigten Evidenz

**P00-Akzeptanz:** Umgebung/Tool-Version und Code-Hash gebunden

**P00-Negativfall:** Altes Ergebnis auf neuen Snapshot angewandt

**P04-Norm:** P04 konsumiert P08 Trust-/Freshness-Bewertungen; nur für dieselbe gebundene Baseline, vorgesehene Verifikationsmethode, gültigen Issuer, unverfallene Gültigkeit und gültige Assertions darf eine Criterion-Deckung entstehen. P04 definiert die Gate-Nutzung, nicht den Evidence-Crypto-Algorithmus.

**P04-Akzeptanz:** Eine attestierte Evidence-Referenz deckt ausschließlich die exakt passende verpflichtende Method/Scope-Kombination.

**P04-Negativ:** Alte oder fremde Evidence wird von P04 als bestandener aktueller Check gezählt.

**Owner-Dokument:** `PHASE_EVIDENCE_AND_RECHECK.md`. **Norm-ID:** `P04-BC-011`. **Test-IDs:** `P04-T-011-S01` bis `P04-T-011-S08`.

## YYSCC-GAT-012 – Abhängige Prüfungen korrekt planen
**MUST aus P00:** Abhängige Prüfungen korrekt planen

**P00-Akzeptanz:** Geordnete DAG-Run-Ausführung und Blockerpropagation

**P00-Negativfall:** Downstream-Check nach fehlendem Prerequisite als PASS

**P04-Norm:** Prüftasks bilden einen expliziten zyklenfreien DAG; Pflichtknoten müssen erreichbar, Fähigkeiten vor Start vorhanden und Prerequisites vor Ausführung erfüllt sein. Scheitert eine Voraussetzung, wird der Nachfolger als SKIPPED/NOT_RUN sichtbar und das Gate blockiert.

**P04-Akzeptanz:** Topologische Ausführung respektiert alle Depends-On-Kanten; parallele unabhängige Checks bleiben möglich.

**P04-Negativ:** Task ohne erfüllte Prerequisites bekommt COMPLETED/PASS oder wird still aus Denominator entfernt.

**Owner-Dokument:** `PHASE_DAG_AND_SCHEDULING.md`. **Norm-ID:** `P04-BC-012`. **Test-IDs:** `P04-T-012-S01` bis `P04-T-012-S08`.

## YYSCC-GAT-013 – Keine Verwechslung von Checker-Bewertung und Deployment-Gate
**MUST aus P00:** Keine Verwechslung von Checker-Bewertung und Deployment-Gate

**P00-Akzeptanz:** Ausgabe muss vom externen Controller aktiv durchgesetzt werden

**P00-Negativfall:** Tool behauptet Deployment garantiert zu blockieren

**P04-Norm:** P04 erzeugt ein strikt gebundenes Gate-Entscheidungsobjekt und einen neutralen Enforcement-Handoff. Externe Controller müssen ihn aktiv und fail-closed durchsetzen; der Checker behauptet nicht, externe CI-/Deployment-Systeme zu kontrollieren.

**P04-Akzeptanz:** Handoff weist `external_enforcement_required=true` und nur bei strict PASS `ALLOW` aus.

**P04-Negativ:** Ein deaktivierter Controller wird als garantierte Release-Sperre vom Checker behauptet.

**Owner-Dokument:** `PHASE_ENFORCEMENT_HANDOFF.md`. **Norm-ID:** `P04-BC-013`. **Test-IDs:** `P04-T-013-S01` bis `P04-T-013-S08`.
