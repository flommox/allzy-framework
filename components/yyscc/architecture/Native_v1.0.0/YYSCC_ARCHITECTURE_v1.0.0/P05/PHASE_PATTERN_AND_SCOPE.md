# P05 – Pattern And Scope


## Pattern Selection ist adaptiv
Yang wählt vor Implementierung die Pattern-/Architekturform situationsbezogen. Checker prüft ausschließlich die *verbindlich deklarierte* Pattern-Invariante im fixierten Scope. Es gibt keinen globalen Pattern-Katalog mit pauschaler Pflicht, kein verpflichtendes Clean Architecture/FC-IS und keine durch P05 erzeugten Normen.

## Auswahlregeln
1. Resolve P02 `yang-obligation` und `applicability_expression_id` mit exakter Revision.
2. Prüfe `modality`: Nur verbindliches MUST/MUST_NOT wird zum Pflichtprüfkriterium; SHOULD/MAY bleiben ohne autorisierte Pflicht-Hochstufung advisory.
3. Für ausdrücklich normative Patternbedingungen: evaluiere konkrete prüfbare Invarianten (`module boundaries`, `allowed_dependency_graph`, `state ownership`), nicht bloß Namenskonventionen.
4. Wird keine Patternnorm definiert, ist der Patterncheck **SKIPPED_NON_NORMATIVE**, und P03 muss das dokumentieren, ohne Pflichtinventar umzuschreiben.
5. Wird sie definiert, aber nicht sound verifiziert: `INCONCLUSIVE`, niemals automatische FAIL/PASS.

## Inkompatible Ausnahmen
Eine alternative Implementierung darf abgelehnt werden, wenn sie eine explizite normative Invariante verletzt, unabhängig davon, ob sie anders aussieht. Umgekehrt darf eine äquivalente, erlaubte Implementierung nicht wegen einer internen Patternpräferenz blockiert werden. Eine Inkonsistenz zwischen Patternnormen geht an P07 (Spec-Owner), nicht an den Coding-Agenten.
