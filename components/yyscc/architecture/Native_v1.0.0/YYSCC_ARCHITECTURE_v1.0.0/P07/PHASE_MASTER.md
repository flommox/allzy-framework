---
phase: P07
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: SEMANTIC_CROSS
---

# P07 – Semantic & Cross-Contract Consistency: Gesamtspezifikation

## Mission
P07 ist der universelle, toolneutrale Architekturteil des Yin/Yang Spec-to-Code Conformance Checkers, der Vertragswidersprüche, Semantik-Gaps und intermodulare Inkonsistenzen auf einer immutable locked Baseline identifiziert. P07 steht **zwischen** P02 (Specs/Autorität), P03 (geschlossener Pflicht-/Beziehungsgraph) und P04 (Release-Gate). Er darf weder Programmiersprache, IDE, Agent, Backend, SaaS, Datenbank noch externen Provider voraussetzen.

## Eingänge, Pflichten, Ausgänge
- Eingänge: `SemanticReviewRequest` mit vollständigem P04 `run_id` und Code/Spec/Policy-Digest, P02-normative Source-/Contract-Register, P03 Relation-/Method-/Applicability-Inventar, optionale P05 statische und P06 dynamische Findings, deklarierte Reviewer-Adapter.
- Outputs: gebundene normierte Claims (nur aus autorisierten Quellen), widerspruchsbeweisende Findings oder ungelöste Klärungsfälle, Cross-Interface-Kandidaten, Cross-State-Invarianten, rein advisory KI-Review-Resultate, ein vollständiges `SemanticAssessment` ohne Release-PASS, ein referenziertes `SemanticBatch`.
- P07 besitzt weder den Canonical-Vertragseditor noch die finalen Gate-Status. Der aufrufende Workflow kann den P04-Blocker erzwingen. Ungeklärte Pflichtbereiche bleiben sichtbar und blockierend.

## Pipeline
1. P04 Preflight und Lock prüfen, P02/P03-Identitäten materialisieren; keine Arbeit auf gemischten Revisionen.
2. Normative Sources ohne heuristische Authority-Übernahme auswählen; Quellenlokatoren und Digest vor Analyse binden.
3. Exakte Normprädikate, Konditionen, Temporalität, Modality, Einheiten und Geltungsräume atomar normalisieren; unentscheidbares Mapping als SPEC_GAP halten.
4. Einfache formale Widersprüche und partielle überlappende Anforderungen mit belastbaren Zeugen prüfen; kompletten paarweisen Scope nicht ohne transparentes Budget überbeanspruchen.
5. P03-relationsgebunden Cross-Interface- und Cross-State/Security-Konflikte suchen, auch wenn zwei Module isoliert PASS haben.
6. Bei ausdrücklichem Opt-in: optionalen semantischen Reviewer via generisches Adapterprotokoll auf redigierte Quellen beschränken. Externe Einsendungen bleiben optional. Keine AI-Authority oder native Tool Actions.
7. Findings nach Beweisqualität und ihrem präzisen Scope trennen: FORMAL, OWNER_REVIEW, ADVISORY. Keine Mehrheitsentscheidung, keine automatische Spec-Korrektur.
8. Assessment deterministisch aggregieren, alle ungelösten Pflichtmethoden, Scan-Limits, Source-Konflikte und Widersprüche an P04/P08 weitergeben; erzeugte Reportartefakte enthalten nur Referenzen, keine erfundenen Proofs.

## Entscheidend: Beweisgrenzen
Ein normativer Widerspruch ist ein **Spec-Problem**, nicht ein bewiesener Codefehler. Ein P05-Parsertreffer ist nur innerhalb seines ausgewiesenen Gültigkeitsrahmens beweiskräftig. Ein P06-Test benötigt die zuständige Oracle- und Evidence-Qualifikation. Ein P07-Advisory kann als Hypothese einen zusätzlichen Review veranlassen, aber weder einen formal qualifizierten Verstoß löschen noch allein eine solche Verletzung behaupten. P08 wird später Proof-Trust/Evidence attestieren, P04 bleibt Gate-Owner. `NO_NEW_BLOCKER` ist kein Release-PASS.

## Geltung und Closed-World
Der Pflichtnenner kommt ausschließlich aus dem autorisierten P03-Inventar. Dieser darf durch P07 weder schrumpfen noch wachsen. Unterschiedliche Contract-Revisions oder N/A-Behauptungen werden an ihre Eigentümer zurückgegeben. P07 muss alle obligatorischen Cross-Edges prüfen; vorzeitig beendete Analysen, unbekannte Beziehungen und nicht erfüllte zwingende Review-Methods werden als UNKNOWN sichtbar. 100 % des bereits bearbeiteten Teilumfangs sind kein 100-%-Releasebeweis.

## Failure taxonomy
- `SPEC_CONFLICT`: bestätigter Norm-Widerspruch mit belastbarem Zeugen.
- `SPEC_GAP`: unbestimmte/fehlende/unentscheidbare Norm oder nicht autorisierte Formalisierung.
- `UNSUPPORTED_CAPABILITY`: benötigte Methode/Adapter fehlt.
- `COVERAGE_INCOMPLETE`: Beziehungsinventar, Pflicht-Methoden oder Scan-Closure fehlt.
- `EVIDENCE_INVALID`: widersprüchliche oder unqualifizierte Belege; an P08 zur Bewertung.
- `RUNTIME_ERROR`: technischer Analyzer-/Adapterfehler, **kein** Code-FAIL.
- `SECURITY_POLICY`: Verletzung von Trust-/Privacy-/Sandboxvorgaben.
Diese Tokens sind Teil des P04-Block-Reasons-Vertrags; P07 erfindet keine neuen normativen Gate-Enums.

## Härtung gegen selbstreferenzielle Fehlschlüsse
Das Ergebnis wird an ein exakt definiertes Claim-/Norm-/Source-/Run-Tupel gebunden. Gleiche inhaltliche Antwort von zwei Modellen ist kein zweiter unabhängiger Beweis. Implizit von KI erzeugte Tests, Widerspruchsauflösungen oder Priorisierungsentscheidungen zählen nicht als autorisierte Source-Verträge. Abweichende Model-Temperaturen oder Parserimpliziten sind Daten, keine neue Normautorität.

## Eigentümer und Nichtziele
P02: Spec-Authority, Identitäten und Updates. P03: Denominator, Relation Graph, Trace und Diff. P04: Run-State, Pflichtstatus, Release-Gate. P05: statische qualifizierbare Analyzer-Outputs. P06: Test-Run-/Oracle-Prozesse. P07: semantische Querschnittsdiagnose und Vorschläge. P08: Evidence-Trust. P09: Repair-Handoff. P10: CLI/API/Exports. P11: vollständige Bedrohungs- und Betriebskontrollen. P12: unabhängiger Gesamt-Cross-Audit. P07 darf keinen dieser Owner ersetzen.
