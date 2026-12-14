---
phase: P07
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: SEMANTIC_CROSS
---

# Evidence Quality, Non-Override and P04/P08 Handoff

## Autoritätskette
Autorisierter P02 Contract/Source → P03 Pflicht-/Relation-Inventar → spezifikationsgebundene P05/P06/P07 Prüfnachweise → P08 Trust/Provenienz/Evidencequalifikation → P04 Gate-Aggregation. Ein LLM-Review ist kein Glied der beweisenden Kette, außer als Hypothesengenerator für nachfolgende autorisierte Methoden. Weder Editor, Coding-Agent noch Review-Adapter kann die Kette überspringen.

## Drei Aussageklassen
(A) `DETERMINISTIC_WITNESS`: überprüfbares, konkretes Gegenbeispiel oder formal begrenzter Beweis, nur Gültigkeit innerhalb Scope/Assumptions. (B) `OWNER_DECISION_REQUIRED`: semantischer oder normativer Gap, kein Code-Fehlerbeweis. (C) `ADVISORY_SUGGESTION`: mögliches Problem, keine beweisende Autorität. Schemas müssen die Klassen streng auseinanderhalten, keine Formatfield-Eskalation erlauben.

## Konfliktfälle
- LLM sagt PASS, nachweisbare statische Contract-Verletzung liegt vor → Verletzung bleibt; Release blockiert.
- LLM sagt FAIL, statischer Beweis deckt einen begrenzten Aspekt ab → KI-Hypothese als `REVIEW_REQUIRED` für eventuell unbelegte Bereiche; Parserbeweis im eigenen Scope bleibt unverändert.
- Zwei qualifizierte, widersprüchliche Evidence-Sätze → P08 `EVIDENCE_INVALID`/EVIDENCE_CONFLICT; weder Mehrheit noch Timestamp löst Widerspruch.
- Prüfer kann Norm nicht entscheiden → `UNKNOWN` mit Grund `SPEC_GAP`/`UNSUPPORTED_CAPABILITY`, niemals `NOT_APPLICABLE` ohne Owner-Autorität.

## Precedence und gate-boundary
Der P07 `semantic-assessment` enthält `handoff=NO_NEW_BLOCKER|BLOCKED`, aber **kein** `PASS`. Ein `NO_NEW_BLOCKER` heißt ausschließlich, dass P07 keine zusätzlichen Blocker festgestellt hat; ohne P03, P05/P06 und P08-Evidence kann P04 nicht freigeben. Alle Findings behalten ihren Original-Witness und werden vor P04 nach Source, Contract, Method und Revision validiert.
