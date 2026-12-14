---
phase: P09
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
owner_scope: REPAIR
normative_scope: normative_repair_contract_registry
---

# P09 – zwölf verbindliche Normativverträge

## Autorität
P00 `registries/requirements.json` ist die normative Requirement-Quelle. Jede untenstehende Contract-ID ist genau einem P00-Requirement und genau einem P09-Owner-Dokument zugeordnet. Die Dokumente beschreiben die Regel; JSON-Schemas implementieren nur Form und einige lokale Prädikate. Objektübergreifende Semantik wird gesondert validiert.

### P09-REP-001 — Evidence-gebundene, unterscheidbare Finding-Diagnosen

**P00 Requirement:** `YYSCC-REP-001` · **Owner:** `PHASE_FINDINGS_AND_TRIAGE.md` · **Level:** MUST.

**Verpflichtung:** Jedes nachgewiesene Finding hat erwarteten und tatsächlichen Befund. **Abnahme:** Proof-Refs + Contract-ID + Source-Locator. **Negativfall:** Vage Aussage ohne Bezug.

**Auditregel:** Der Nachweis muss explizit eine unveränderte P00/P02-Quelle, den passenden Input-/Output-Vertrag und einen reproduzierbaren Erfolg-/Fehlerfall referenzieren; eine reine sprachliche Zusicherung erfüllt den Vertrag nicht. P09 gibt keine P04-Releasefreigabe.

### P09-REP-002 — Maschinenlesbarer, agentenneutraler Korrekturauftrag

**P00 Requirement:** `YYSCC-REP-002` · **Owner:** `PHASE_HANDOFF_PROTOCOL.md` · **Level:** MUST.

**Verpflichtung:** Maschinenlesbarer Repair-Handoff. **Abnahme:** Schema definiert Fix-Ziel, Constraints, recheck_scope. **Negativfall:** Nur unstrukturierter Chattext.

**Auditregel:** Der Nachweis muss explizit eine unveränderte P00/P02-Quelle, den passenden Input-/Output-Vertrag und einen reproduzierbaren Erfolg-/Fehlerfall referenzieren; eine reine sprachliche Zusicherung erfüllt den Vertrag nicht. P09 gibt keine P04-Releasefreigabe.

### P09-REP-003 — Spec-Konflikte gehen nur an autorisierte Contract-Owner

**P00 Requirement:** `YYSCC-REP-003` · **Owner:** `PHASE_CLASSIFICATION_AND_ROUTING.md` · **Level:** MUST.

**Verpflichtung:** Spezifikationskonflikt wird zum Spec-Owner eskaliert. **Abnahme:** recipient_role contract_owner statt coding_agent. **Negativfall:** Code ändert sich zur falschen Spec.

**Auditregel:** Der Nachweis muss explizit eine unveränderte P00/P02-Quelle, den passenden Input-/Output-Vertrag und einen reproduzierbaren Erfolg-/Fehlerfall referenzieren; eine reine sprachliche Zusicherung erfüllt den Vertrag nicht. P09 gibt keine P04-Releasefreigabe.

### P09-REP-004 — Prüfer darf weder Code noch Normen verändern

**P00 Requirement:** `YYSCC-REP-004` · **Owner:** `PHASE_READ_ONLY_AND_AUTHORITY.md` · **Level:** MUST.

**Verpflichtung:** Keine Quellcode-Mutation im Checker. **Abnahme:** Adapter erlauben nur Diagnose/Prüfung. **Negativfall:** Auto-Fix ohne ausdrücklichen externen Auftrag.

**Auditregel:** Der Nachweis muss explizit eine unveränderte P00/P02-Quelle, den passenden Input-/Output-Vertrag und einen reproduzierbaren Erfolg-/Fehlerfall referenzieren; eine reine sprachliche Zusicherung erfüllt den Vertrag nicht. P09 gibt keine P04-Releasefreigabe.

### P09-REP-005 — Diagnostische inkrementelle Nachprüfung über Dependency-Closure

**P00 Requirement:** `YYSCC-REP-005` · **Owner:** `PHASE_RECHECK_AND_VERIFICATION.md` · **Level:** MUST.

**Verpflichtung:** Inkrementeller Diagnostik-Recheck. **Abnahme:** Affected Closure und Reasoning dokumentiert. **Negativfall:** Teilprüfung gibt Release PASS.

**Auditregel:** Der Nachweis muss explizit eine unveränderte P00/P02-Quelle, den passenden Input-/Output-Vertrag und einen reproduzierbaren Erfolg-/Fehlerfall referenzieren; eine reine sprachliche Zusicherung erfüllt den Vertrag nicht. P09 gibt keine P04-Releasefreigabe.

### P09-REP-006 — Finaler vollständiger Pflicht-Release-Check

**P00 Requirement:** `YYSCC-REP-006` · **Owner:** `PHASE_RECHECK_AND_VERIFICATION.md` · **Level:** MUST.

**Verpflichtung:** Finaler Full Mandatory Recheck. **Abnahme:** Vollständiges Pflichtinventar erneut evaluiert. **Negativfall:** Nur reparierte Tests grün -> Release.

**Auditregel:** Der Nachweis muss explizit eine unveränderte P00/P02-Quelle, den passenden Input-/Output-Vertrag und einen reproduzierbaren Erfolg-/Fehlerfall referenzieren; eine reine sprachliche Zusicherung erfüllt den Vertrag nicht. P09 gibt keine P04-Releasefreigabe.

### P09-REP-007 — Revisionstreuer Vergleich und Regressionserkennung

**P00 Requirement:** `YYSCC-REP-007` · **Owner:** `PHASE_REGRESSION_AND_DIFF.md` · **Level:** MUST.

**Verpflichtung:** Regressionen nach Fix sichtbar. **Abnahme:** Vor-/Nachher-Diff mit neuen Findings. **Negativfall:** Neuer Fehler verschwindet im Handoff.

**Auditregel:** Der Nachweis muss explizit eine unveränderte P00/P02-Quelle, den passenden Input-/Output-Vertrag und einen reproduzierbaren Erfolg-/Fehlerfall referenzieren; eine reine sprachliche Zusicherung erfüllt den Vertrag nicht. P09 gibt keine P04-Releasefreigabe.

### P09-REP-008 — Endliche Repair-Budgets, Stagnation und Eskalation

**P00 Requirement:** `YYSCC-REP-008` · **Owner:** `PHASE_LOOP_GUARD.md` · **Level:** MUST.

**Verpflichtung:** Loop-Guard mit Budget und Fortschritt. **Abnahme:** Fingerprint-Repeats und Stop Gründe modelliert. **Negativfall:** Endlose identische Auto-Retry-Schleife.

**Auditregel:** Der Nachweis muss explizit eine unveränderte P00/P02-Quelle, den passenden Input-/Output-Vertrag und einen reproduzierbaren Erfolg-/Fehlerfall referenzieren; eine reine sprachliche Zusicherung erfüllt den Vertrag nicht. P09 gibt keine P04-Releasefreigabe.

### P09-REP-009 — Portabler Austausch ohne Anbieterpflicht

**P00 Requirement:** `YYSCC-REP-009` · **Owner:** `PHASE_TRANSPORT_AND_RECEIPTS.md` · **Level:** MUST.

**Verpflichtung:** Agentenneutraler Handoff-Transport. **Abnahme:** JSON-Datei/stdout/REST optional, keine Vendorprotokolle. **Negativfall:** Proprietärer Prompt-Endpoint Pflicht.

**Auditregel:** Der Nachweis muss explizit eine unveränderte P00/P02-Quelle, den passenden Input-/Output-Vertrag und einen reproduzierbaren Erfolg-/Fehlerfall referenzieren; eine reine sprachliche Zusicherung erfüllt den Vertrag nicht. P09 gibt keine P04-Releasefreigabe.

### P09-REP-010 — Datenminimierung, Redaction und Prompt-Injection-Grenzen

**P00 Requirement:** `YYSCC-REP-010` · **Owner:** `PHASE_PRIVACY_AND_UNTRUSTED_INPUT.md` · **Level:** MUST.

**Verpflichtung:** Präzise Datenminimierung im Handoff. **Abnahme:** Keine Secrets/raw private Files und nur nötige Snippets. **Negativfall:** Upload kompletter Repository secrets.

**Auditregel:** Der Nachweis muss explizit eine unveränderte P00/P02-Quelle, den passenden Input-/Output-Vertrag und einen reproduzierbaren Erfolg-/Fehlerfall referenzieren; eine reine sprachliche Zusicherung erfüllt den Vertrag nicht. P09 gibt keine P04-Releasefreigabe.

### P09-REP-011 — Konkreter Test- und Vertrags-Nachprüfplan

**P00 Requirement:** `YYSCC-REP-011` · **Owner:** `PHASE_RECHECK_AND_VERIFICATION.md` · **Level:** MUST.

**Verpflichtung:** Konkreter Nachprüfungsplan je Finding. **Abnahme:** Betroffene Contract-/Test-IDs und expected outcome. **Negativfall:** Fix ohne erneute Verifikation.

**Auditregel:** Der Nachweis muss explizit eine unveränderte P00/P02-Quelle, den passenden Input-/Output-Vertrag und einen reproduzierbaren Erfolg-/Fehlerfall referenzieren; eine reine sprachliche Zusicherung erfüllt den Vertrag nicht. P09 gibt keine P04-Releasefreigabe.

### P09-REP-012 — False-Positive/False-Negative Review und Dispute-Prozess

**P00 Requirement:** `YYSCC-REP-012` · **Owner:** `PHASE_DISPUTES_AND_UNCERTAINTY.md` · **Level:** MUST.

**Verpflichtung:** Unklare False-Positive/False-Negative als REVIEW_REQUIRED. **Abnahme:** Evidence strength und Dispute-Prozess. **Negativfall:** Heuristik als finaler Vertragsbruch.

**Auditregel:** Der Nachweis muss explizit eine unveränderte P00/P02-Quelle, den passenden Input-/Output-Vertrag und einen reproduzierbaren Erfolg-/Fehlerfall referenzieren; eine reine sprachliche Zusicherung erfüllt den Vertrag nicht. P09 gibt keine P04-Releasefreigabe.

