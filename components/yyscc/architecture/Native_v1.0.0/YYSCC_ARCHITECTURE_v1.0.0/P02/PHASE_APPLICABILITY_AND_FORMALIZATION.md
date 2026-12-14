---
phase: P02
scope: applicability-and-formalization
status: ARCHITECTURE_FINAL_FROZEN
---
# P02 – Geltung, formale Normen, Schema- und Prüfpflichten

## 1. Deklaratives Prädikatmodell
Statt ausführbarer Skripte werden in Spec-Manifests **rein deklarative Ausdrücke** verwendet. Ein Expression-AST besteht aus `literal` (`true`/`false`), `equal` (Variablenname + skalarer Wert), `in` (Variablenname + endliche Skalarmenge), `not`, `and`, `or`. Verschachtelung ist beschränkt (Profil für spätere P11-Grenzwerte). Es gibt keine Funktionsaufrufe, keine Netzwerkzugriffe, keine Shell, keine dynamische Codeevaluierung und keine Benutzer-Prompts. Variablennamen müssen im vorab gebundenen `context_schema` bekannt und typkompatibel sein. Zahlen vergleichen exakt nach der gewählten Schema- und Zahlennorm; unklarer Vergleich führt zu UNRESOLVED, nicht zu false.

Die Semantik ist three-valued: `true`, `false`, `unknown`. `NOT unknown => unknown`; `true AND unknown => unknown`, `false AND unknown => false`; `true OR unknown => true`, `false OR unknown => unknown`. P03 definiert die Auswertung gegen das autorisierte Kontextinventar im Detail. Ein `false` kann nur dann `OUT_OF_SCOPE` legitimieren, wenn die autorisierte, eingefrorene Scope-Policy das Predicate einschließt und der Eingabekontext vollständig und vertrauenswürdig ist. Ein unbekanntes Feld, fehlerhafter Kontext oder unzureichende Scopeautorität führt zur Blockade, **nicht** zu einer optionalen Default-Geltung.

### Predicate-Katalog (für Parserprofile)
| Operation | Input | Ergebnis | Gefahren/Negativfall |
|---|---|---|---|
| `literal` | bool | bool | keine Strings wie `"maybe"` |
| `equal` | bekannter Variablenname + JSON-Skalar | bool/unknown | Typmismatch blockiert Klärung |
| `in` | bekannter Variablenname + nichtleere Skalarmenge | bool/unknown | fehlende Liste nicht als false |
| `not` | ein Expression-AST | dreiwertig | unknown bleibt unknown |
| `and` | mindestens zwei ASTs | dreiwertig | unknown darf nicht übersprungen werden |
| `or` | mindestens zwei ASTs | dreiwertig | false nur wenn alle false |

## 2. Yang-Facet-Katalog
P02 verwendet ein `facet`-Array, um die in P00 gewünschte Yang-Tiefe ohne erzwungene Domainfelder zu beschreiben. Die Facets `config`, `state`, `input`, `result`, `schema`, `logic`, `error`, `transition`, `test`, `trace`, `security`, `pattern` besitzen `declaration` (mit `schema_ref`/`invariant_ref`/`verification_profile_ref`) oder `not_applicable` + Begründung. Die **Anwendbarkeit einzelner Facets** ist nicht identisch mit der Vertragsgeltung insgesamt. Ein `not_applicable`-Facet begründet lediglich, warum z. B. eine reine Konfigurationsnorm keinen separaten state machine schema braucht.

Für ein API-Schema muss `input`/`result` tatsächlich spezifiziert werden; eine ausschließlich `not_applicable` markierte API ohne Input/Result wäre inhaltlich unvollständig und blockiert trotz rein syntaktisch gültigem JSON. Diese semantische Katalogprüfung erfolgt in der geplanten P02-Publikationsvalidierung; P05/P06 übernehmen die echte Code-/Runtimeinterpretation.

## 3. Verifikationsprofile
Ein Verifikationsprofil verlangt `verification_id`, `verification_profile_revision`, `method` aus dem P00-Katalog `static|runtime|formal|cross_contract|attested_review`, `required_capabilities`, `required_evidence_type`, `oracle` (deterministisch nachvollziehbare Assertion/Erwartung), `positive_cases` und `negative_cases`. Leere `negative_cases` sind nur bei nachweislich nicht sicherheitsrelevanten Normen und fachlicher Begründung zulässig. Ein Testfallname allein ist **kein Orakel**. Eine KI-Analyse kann Findings liefern; sie führt nicht selbstständig die Normrevision durch und ist ohne zulässige Attestation kein beweisender Gate-Nachweis.

Verifikationsprofile dürfen plattformübergreifende Resolver/Adapter spezifizieren. Ein Profil mit `required_capabilities=["typescript-compiler"]` ist eine **konkrete Zielprojektanforderung**, keine globale Framework-Voraussetzung; ein anderes Projekt kann andere Profile wählen. Eine fehlende Runtime-Capability bleibt `UNKNOWN`/Blocker.

## 4. Fehlermodelle und Invarianten
Jede normative Fehlerdefinition erhält einen stabilen projektspezifischen `error_code`, `when`, `expected_result`, `forbidden_result`, `recoverability` und `verification_profile_ref`. Sie darf nicht nur in Prosa stehen, wenn eine maschinenverifizierbare Fehlerbehandlung versprochen wird. Invarianten benennen `subject`, `predicate_ref` oder `schema_ref`, `scope` und relevante Negativfälle. Echte formale Beweise sind der Verantwortungsbereich eines methodisch geeigneten Verifiers, nicht des JSON-Schemas selbst.

## 5. Nicht-automatisch prüfbare Normen
Ein fachlicher Absatz wie „die Oberfläche fühlt sich modern an“ ist keine automatisch entscheidbare Pflicht, solange Owner keine objektiv verifizierbaren Kriterien autorisiert. P02 darf ihn als `SPEC_GAP` auflisten. Die Verantwortung, daraus gegebenenfalls Messgrößen, Reviews oder Testorakel abzuleiten, liegt bei Spec Owner und dem späteren Prüfsystem. Die Norm darf weder ignoriert noch von einem LLM als „bestanden“ interpretiert werden.

## 6. Stable-Contract-Parsing
IDs, Source-URI und Revision werden **nicht** aus einem Prompt, Dateinamen, LLM-Output oder AST-Pfad erraten. Ein Parser arbeitet mit deklarativem Source-Inventory. JSON-Duplikatschlüssel, Pfadtraversal, Symlink-Flucht, externe `$ref` ohne freigegebene Resolver-Policy und unbekannte Pflichtfelder sind harte Preflight-Fehler. Ein fremdes Projekt kann optional anderes deklaratives Schemasystem wählen; die normative Bedeutung muss explizit und revisionsgebunden importierbar bleiben.
