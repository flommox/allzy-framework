---
phase: P07
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: SEMANTIC_CROSS
---

# Normative Konflikte und Constraint-Semantik

## Vergleichsnormalform
Ein Claim besteht aus stabilem Contract-/Revision-/Source-Bezug, Modalität, Scope, Subjekt, Prädikat, Operator, Typ/Einheit/Operand, Bedingung und zeitlichem Geltungsfenster. Nur autoritativ materialisierte P02-Sources können normative Claims ergeben. Kommentare, Tests, historische P00-Beispiele oder LLM-Vorschläge sind keine automatisch gültigen Normen.

## Konfliktbegriff
Gleiche bzw. nachgewiesen überlappende Geltung, zusammen unerfüllbare MUSS/VERBOTS-Pflichten und vollständig materialisierter Kontext ⇒ `CONFIRMED_CONFLICT` mit konstruktivem Witness. Widersprüche können direkte EQ/NEQ-Kollisionen, leere Intervall-Schnitte, unauflösbare Security-Policy-Verknüpfungen, unerreichbare Muss-Zustände und inkompatible Versionsintervalle umfassen. `MUST_NOT` wird als harte negative Pflicht bewertet. `SHOULD` und `MAY` werden ausschließlich dann harte Prüfnormen, wenn die gesperrte Policy sie ausdrücklich härtet.

## Kanonischer Vergleich
A = (id,revision,scope,predicate,condition,temporal,modality,source). B analog. Prüfe zunächst Authorität, dann Anwendbarkeit, Scope-Intersection, Zeit-/Einheiten-Normalisierungsprofil, Condition-Satisfiability und erst danach Constraint-Conjunction. Werden konditionale Überschneidung oder Einheitenumrechnung nicht begründbar, dann `SPEC_GAP` und keine erfundene Gleichsetzung. Bei ungleichen Sourcelevels gilt ausschließlich die P02-autorisierte Normativität, **keine** heuristische Dateireihenfolge oder natürliche „neuester gewinnt“-Regel.

## Beweise und Begrenzung
Ein Witness benennt die originale normative Passage, den Vergleichskontext, konkrete Werte/Transitionen oder eine reproduzierbare SAT/SMT-Kontradiktion sowie deren Scope. Ein Modelloutput allein ist kein Witness. Ein heuristisches mögliches Problem wird als `REVIEW_REQUIRED` mit source_refs gespeichert. Widersprüchliche Aussagen unterschiedlicher gültiger Authority ohne Entscheidungsregel sind `SPEC_CONFLICT`; keine stillschweigende Umformung. Erfolgreiche Prüfung einer Teilmenge bedeutet nicht unbeschränkte Konsistenz des gesamten Projekts.

## Unsicherheitsfälle
Formale Constraint-Lösung kann unentscheidbar, zeitbegrenzt oder abhängig von unmodellierten externen Zuständen sein: explizit `UNKNOWN`/`SPEC_GAP` oder `UNSUPPORTED_CAPABILITY` melden. Eine abgebrochene Pairwise-Suche wird anhand der vollständigen P03-Cross-Relations gegen ein endliches Analysebudget berichtet; nie `NO_CONFLICTS` für nicht gescannte Bereiche ausgeben.
