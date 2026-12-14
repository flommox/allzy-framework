# P05 – States Errors And Cfg


## State/Error-Kontrakte
P02/Yang definiert Zustände, Code-Klassen, Allowed/Forbidden Edges, Termination, Timeouts, Locks, Retry-Regeln und Fail-Closed-Default. P05 analysiert nur die statisch modellierbaren Teile; P04 besitzt seinen eigenen Engine-State-Automaten und wird durch P05 nicht redefiniert.

## Graphmodell
Knoten: `state_id`, `symbol_ref`, `entry_guards`, `terminal` (wenn normativ). Kanten: `from`, `to`, `trigger`, `guard`, `error_code`, `witness_path`. Ein statischer Witness für verbotene Transition benötigt gebundene Kontroll-/Datenflüsse, nicht einen einzelnen AST-Knoten. Die Abschlussaussage `all required transitions handled` erfordert, dass alle relevanten Dispatch-/Callback-/Extension-Pfade geprüft wurden und der Source-Bereich geschlossen ist.

## Precedence
- `MUST` Transition vorhanden, aber nicht statisch als erreichbar beweisbar → `INCONCLUSIVE`; nicht automatisch `CONTRADICTED`.
- `MUST_NOT` Transition ist nachweislich erreichbar → `CONTRADICTED` mit Witness.
- Normative Transition im als vollständig modellierten CFG fehlt → `CONTRADICTED`, sofern dies eine verlässliche Fehlimplementierungs-Aussage erlaubt.
- Error mapping `E_UNAUTHORIZED` zu `E_UNEXPECTED` → nach belegter Edge `CONTRADICTED`.
- Unmodellierte Reflection/Native ABI/Codegen/async scheduling → `INCONCLUSIVE`.
- Parsing-/Resolverfehler → `EXECUTION_ERROR` oder `INCONCLUSIVE`, je nach Fehlerart; niemals semantisches FAIL ohne Proof.

## Konsistenz P04
Ein statischer `CONTRADICTED` benötigt vertrauenswürdige P08-Evidenz bevor P04 eine implementierungsseitige `FAIL` ausgeben darf. Ein statischer `PROVEN` reicht nur für die nach P03 geforderte Methode `static`, nicht für andere Methoden. Nicht ausgeführter static Task ist bei P04 `NOT_RUN`; unentscheidbar `UNKNOWN`, crashed `ERROR`.
