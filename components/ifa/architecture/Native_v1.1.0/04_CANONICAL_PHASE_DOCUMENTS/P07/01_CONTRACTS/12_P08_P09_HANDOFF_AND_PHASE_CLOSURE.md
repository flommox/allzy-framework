---
id: ifa.p07.12
phase: P07
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06
requirement_anchors: [IFA-DOC-008, IFA-DOC-010, IFA-DOC-011]
language: de
---

# P07.12 — P08_P09_HANDOFF_AND_PHASE_CLOSURE

**Geltungsbereich:** Verbindlicher Architektur- und Übergabevertrag. Keine tatsächliche IFA-Implementierung, KI-Inferenz, Codeausführung oder erfolgreiche produktive Dokumentenabnahme wird behauptet. Bei Widerspruch haben P00 und die jeweils zuständigen P01–P06-Verträge Vorrang; eine neue normative Produktentscheidung darf P07 nicht stillschweigend setzen.

## P07-Ausgang
Nach genehmigtem Gate B stellt P07 einen `APPROVED_IMPLEMENTATION_DOCSET` mit drei exakten Bytesätzen/Hashes, genehmigten Source-Refs, Scope-Graph, Work-Unit-Map, Testkriterien und Approval-Ref bereit. Das Docset enthält keine Code-Implementierung und keine Behauptung, dass Runtime-/Release-Tests ausgeführt wurden.

## P08 Transportgrenze
P08 darf Copy, ZIP, Fragment-/Batch-/Adapter-Handoffs definieren und implementieren. P07 liefert neutrale Package-/Artifact-Identitäten, keine proprietären Tool-Abhängigkeiten. Bei direkter Adapterübergabe darf die IFA nicht zum selbständigen KI-Ausführer werden; tatsächlicher Versand muss eine Nutzeraktion bzw. ausdrücklich erlaubte fremde Capability und die nötige Consent-Grenze berücksichtigen. Manuelle Übergabe bleibt vollwertig.

## P09 Coding-Handoff
Jeder autorisierte Implementation-Handoff benennt genau **eine** Work Unit, deren `package_id`, `work_unit_id`, `approved_docs_digest`, `approved_specs_digest`, `package_plan_revision`, `prerequisite_refs[]`, `test_refs[]`, `target_profile_ref`, `render_hash` und Bearbeitungsgrenze. Alle als Preconditions verlangten Upstream-Units müssen in der laut Plan erforderlichen Revision bereits abgeschlossen sein. Ein `AGENTS.md` mit zehn Units führt nie automatisch zu zehn Code-Aufrufen; jeder Coding-Aufruf braucht eine explizite einzelne Unit-Auswahl.

## Agentenwechsel
Der Implementierungsagent kann unabhängig vom Agenten für Genesis, Yin/Yang und die Docs ausgewählt werden. Mehrere bevorzugte Zielmodelle sind erlaubt, der Handoff-Index zeigt für jede Variante exakt die korrekte Promptdatei. Der Wechsel ändert weder die kanonischen Docs noch die geprüfte Spec-Authority. Fremde Agenten dürfen keine implizite Package-Umplanung oder Freigabe vornehmen.

## Projektzustand
Ein freigegebenes Docset ist **nicht** `WORK_UNIT_ACCEPTED`, `PACKAGE_ACCEPTED` oder `PROJECT_ACCEPTED`. P09 übernimmt später Code-Rückgabe, Prüfgate C und pro Unit Evidence. P10 übernimmt Security-/finalen Cross-Audit; kein Fake Final-Freeze dieser späteren Phasen. Wenn P07-Abnahme nicht CURRENT, kein P09-Handoff.

## P07 Abschluss-DoD
- Die zwölf P07-Anforderungen sind 1:1 in Contracts, Schemas, Szenarien und Trace-Tabelle auffindbar.
- P00–P06 stehen byteidentisch bereit. P03/P04/P05/P06-Contracts sind als verifizierbare, klar versionierte Schnittstellen verknüpft.
- Gültige/ungültige Schemas und Semantikcases sind getestet, aber als **P07-Dokumentations-/Validator-Tests**, nicht als Laufzeittests der Application.
- Keine KI-/Codeausführung, keine fremde Produktkopplung, keine ungeklärte Template-Rechtefreigabe behauptet.
- Audit dokumentiert alle offenen Fragen und Abhängigkeiten, Handoff an P08 und P09 mit klarer Ownership.
