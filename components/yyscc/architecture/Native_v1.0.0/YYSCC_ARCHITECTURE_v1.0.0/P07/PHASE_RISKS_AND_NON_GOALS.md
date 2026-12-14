---
phase: P07
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: SEMANTIC_CROSS
---

# Risiko- und Nichtzielregister

**R1 Unsoundness:** formale SAT/SMT-/State-Ergebnisse nur innerhalb zugelassener Logik, Annahmen, Invarianz- und Ressourcenlimits; durch unabhängige Implementierungsprüfungen zu testen. **R2 False Positive:** unterschiedliche zeitliche Kontexte/Scopes nicht blind vereinigen. **R3 False Negative:** unvollständig materialisierte P03-Edges oder ausgesparte Module nicht als geprüft behandeln. **R4 Reviewer Halluzination:** nur advisory plus SourceRefs und Modellunsicherheit. **R5 Prompt Injection:** externe Quelldaten nicht zu Steuerungsanweisungen erhöhen. **R6 Privacy:** Remote Opt-in, Redaction, Speicherung, Rückverfolgbarkeit. **R7 Scope Drift:** Revision-Lock auf Run/Spec/Policy/Code, keine Stale-Evidence. **R8 Incomplete Verification:** Budgetende/Undecidable/Methodenfehler mit UNKNOWN blockieren. **R9 Unauthorized Spec edit:** allein P02-Owner autorisiert Contractrevisionen. **R10 Evidence Laundering:** P08-Trust-Prüfung und P04-Gate sind unersetzbar.

**Nichtziele:** generisches Coding, automatische Spec-Reparatur, neue externe Provider-/Cloud-API, verpflichtende Modellnutzung, globale Registrierungs-IDs, vollständiger universeller Formalsicherheitsbeweis, direkte CI-Gate-Implementation (P10), runtime-test engine (P06), Evidence-Attestation (P08) oder ein neuer Quell-Authority-Standard (P02). Der P07-Freeze ist ein Spezifikations- und Dokumentationsstatus, kein produktiver Proof.
