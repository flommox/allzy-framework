---
id: ifa.p09.06
phase: P09
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07_P08
requirement_anchors: [IFA-COD-004, IFA-COD-005, IFA-COD-008]
language: de
---

# P09.06 — Yang–Code–Acceptance-Traceability & externe Runtime

**Normstatus:** Dies ist ein normativer P09-Architekturvertrag. Keine IFA-Implementierung, KI-Inferenz, Build-, Test- oder Fremdcodeausführung ist nachgewiesen. P00 bleibt höchste Baseline, P01–P08 bleiben unveränderte fachliche Owner. Unbelegte semantische Aussagen sind nicht automatisch verifizierbar; fehlende Pflichtbelege blockieren einen positiven Gate-C-Befund.

## Traceability-Kanten
Für jede im genehmigten Unit-Slice enthaltene normative Anforderung/Obligation wird eine nachvollziehbare Kette eingefordert: `genesis_req_ref → yin_ref → yang_obligation_id → accepted_docs_ref → work_unit_id → changed_code_file_ref/unchanged_code_ref → acceptance_id → test_ref → evidence_id`. Präzise nicht relevante Kanten können als explizit begründetes `NOT_APPLICABLE` mit Source-Authority markiert werden; nicht heimlich auslassen. Supporting-Contracts werden nur konsumiert, nicht im falschen Package neu owned.

## Abdeckung
Die Matrix `P09_TRACEABILITY_MAP` enthält eine Zeile je betroffener Pflichtobligation mit `coverage_status`, vollständiger Source-Revision, Code-/Test-/Evidence-Refs, `completion_signal_refs[]`, `risk_class`, `review_refs[]`. `COVERED` ist nur zulässig, wenn alle zugehörigen zwingenden Referenzen in der Eingabemenge auflösbar sind und deren Digest/Revision aktuell ist. `CLAIMED` und leere `evidence_refs` sind kein PASS. Mehrfacherfassung einer Obligation ist nur bei eindeutig geteiltem, aber explizit autorisiertem Ownership zulässig, keine Dubletten in derselben Unit-Matrix.

## Runtime-/Integrationstest
C06 Test-Evidence-Verifikation: Für jeden Pflicht-Test prüfen, ob ein realer externer Lauf vorliegt, zu der betrachteten Code-Revision gehört und seine tatsächlichen Artefaktbytes verifizierbar sind. C07 Side-Effect/Security/Failure Contracts: Soweit statisch unentscheidbar, gesonderte externe Test- oder dokumentierte Expertenreview-Evidenz verlangen. C08 Cross-Package-Handover: Upstream-/Downstream-Contract-Refs auf aktuelle Quellen und Ausgabeverträge prüfen. C09 Offene Abweichungen: bekannte Defizite dürfen nicht versteckt werden. C10 Human Review: semantische Restfragen konkret einem autorisierten Reviewer zuordnen.

## Testwiederholung nach Änderungen
Neue Code-Revision/Änderungen an testrelevanten Contracts invalidieren spezifische Testnachweise laut Impact-Graph. Ein kompletter Neubau aller Tests ist nur nötig, wenn der genehmigte Plan es vorsieht; Wiederverwendung muss nachvollziehbar fachlich und revisionsgebunden belegt werden. Fehlende Pflichttests bleiben `NOT_RUN`; optionale Tests können als `NOT_APPLICABLE` erscheinen, **wenn** die Quell-Authority sie nicht verlangt.
