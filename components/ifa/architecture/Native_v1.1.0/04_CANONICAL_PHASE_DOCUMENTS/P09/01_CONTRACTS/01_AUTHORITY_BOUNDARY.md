---
id: ifa.p09.01
phase: P09
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07_P08
requirement_anchors: [IFA-COD-001, IFA-COD-003, IFA-COD-004]
language: de
---

# P09.01 — Auftrag, Source Authority & Ownership

**Normstatus:** Dies ist ein normativer P09-Architekturvertrag. Keine IFA-Implementierung, KI-Inferenz, Build-, Test- oder Fremdcodeausführung ist nachgewiesen. P00 bleibt höchste Baseline, P01–P08 bleiben unveränderte fachliche Owner. Unbelegte semantische Aussagen sind nicht automatisch verifizierbar; fehlende Pflichtbelege blockieren einen positiven Gate-C-Befund.

## A. Was P09 übernimmt
P09 beginnt **erst**, wenn der konkrete P05-Modul-/Package-/Work-Unit-Plan CURRENT, die für diese Unit relevanten P06-Yin/Yang-Slices über Gate A genehmigt und das P07-Docset `AGENTS.md`/`CONTEXT.md`/`ACCEPTANCE.md` über Gate B genehmigt sind. P08 transportiert ausschließlich Handoffs/Return-Candidates ohne positive Code- oder Testbehauptung. P03 definiert alle IDs, Revisionen, Ledgereinträge, Zustandsachsen, Transaktions- und Stale-Regeln. P04 definiert Modellprofil und Rendering. P09 schafft **keinen zweiten Status-Owner**, sondern qualifizierte P09-Evidenzobjekte und Ledger-Transitions im P03-Modell.

## B. Ein einzelner Coding-Handoff
**Genau eine** ausdrücklich benannte Work Unit (`project_id`, `package_id`, `work_unit_id`) wird für jeden externen Coding-Auftrag ausgewählt. Die freigegebenen drei Dokumente und relevanten Yin/Yang-Verträge dürfen viele Units beschreiben; der Prompt und `P09_CODING_WORK_ORDER` enthalten trotzdem nur die eine aktuelle Unit als Ausführungsauftrag. Kein impliziter zweiter Unit-Aufruf, keine automatische parallele Ausführung, kein stilles Wechseln von `package_plan_revision`.

## C. Autoritätsmatrix
| Owner | P09 darf lesen | P09 darf nicht ändern |
|---|---|---|
| P00 | normative Methode / Gate C / Product Boundaries | Scope, Framework-Unabhängigkeit, Nichtausführungsregel |
| P01–P02 | Product Boundary und UI-Verträge | zusätzliche IDE, Agentenruntime, KIscheduler |
| P03 | referenzielle Integrität, Status und atomare Commits | unbekannte Ersatz-IDs/-Statusachsen |
| P04 | Prompt-Overlay / Profil | kanonisches Yin/Yang oder Docset beim Modellwechsel |
| P05 | Work-Unit-Plan und Dependency Graph | Work Unit erfinden, verschieben, aufteilen oder vermischen |
| P06 | Gate-A-Approval und Spezifikationsdigest | Yin-/Yang-Verträge nachträglich normalisieren |
| P07 | Gate-B-Approval, drei Docs, Acceptance/Completion Signals | Acceptance-Kriterien erfinden oder still streichen |
| P08 | transportierte Bytes und Attribution | `DELIVERED` in `VERIFIED` verwandeln |
| P09 | Code-Evidence, Gate-C-Report, Unit-/Package-Abnahmeantrag | impliziter Gesamtprodukt-Release |
| P10 | Security-/QA-/Final-Cross-Audit | P10 vorwegnehmen |

## D. Grenzen
Die IFA führt keine Agenten, keine Parser-Plugins mit Fremdcode, keine Compiler, Tests, Shell-Tools oder Zielsoftware selbst aus. Zulässig sind lokale, deterministische Datei-/Schema-/Hash-/Beziehungsprüfungen an sicheren Eingabedaten, die keine fremden Programme laden. Das Prüfergebnis kann Sicherheit, fachliche Korrektheit, Runtime oder Release nicht pauschal garantieren. Extern erzeugte Build-/Testreports sind unvertrauenswürdige Evidenz-Kandidaten bis zu Provenienz- und Scope-Verifikation.

## E. Erwartete Inputs und Outputs
Input: `P07_CODING_HANDOFF_INDEX` und aktuelle `P07_GATE_B_APPROVAL` + `P06_GATE_A_APPROVAL` + P05-Plan + `P08_RETURN_CANDIDATE` samt Attribution + tatsächliche Code-/Testbytes. Output: `P09_CODE_RETURN`, `P09_CHANGED_FILE_MANIFEST`, `P09_EVIDENCE_RECORD`, `P09_TRACEABILITY_MAP`, `P09_GATE_C_REPORT`, optional Review/Repair/Change, Unit Acceptance, Package Closure oder project-open Integration Result. Unvollständige Eingaben bleiben `BLOCKED`; Herkunftsbehauptungen werden nie still akzeptiert.
