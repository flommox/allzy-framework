# P08 – Testinventar, Scope Drift und Missing Evidence

## Geschlossene Pflichtmenge
P03 legt die vollständige anwendbare Menge fest; P08 konsumiert sie. `TestInventorySeal` führt Required-Test-IDs, Definition-Digests, Oracle-Digests, Approvals, Observed-Executions und Diffsets (changed, removed, unexecuted). Eine Test-ID ist nicht hinreichend: Die erwartete Assertion und die Negativfallsemantik sind Bestandteil des fixierten Digests. Die Ausführung einer umbenannten Testdefinition ohne autorisierte Migration deckt die alte Norm nicht ab.

## Entscheidbare Vollständigkeit
`inventory_complete` ist genau dann wahr, wenn erforderliche Tests mit unveränderten Definitionen/Orakeln geplant und im hier modellierten Beispiel mit einem expliziten und vom Testframework gemeldeten Ergebnis ausgeführt (auch `FAIL`, `ERROR` oder `UNKNOWN` können eine tatsächlich ausgeführte Prüfung bezeichnen, sind aber **keine** bestandenen Verifikationen) sind. In der produktiven Evidence-Engine ist die vollständige P03-Methode für zusätzliche formale Beweismethoden zu berücksichtigen; P08 darf keine programmatische Definition von „PASS“ über P04 hinweg neu festlegen. Ob die Testresultate vertrauenswürdig sind, steht auf einer getrennten Achse. In diesem Demo-Schema wird der einfachste Required-Runtime-Testfall modelliert.

## Löschen / Umgehen
Fehlende Testdatei, entfernte Assertion, Test-Framework-Skip, Test „nicht anwendbar“, alte Testversion oder „ungetesteter neuer Code“ werden nachvollziehbar angezeigt. Defekt im Host-Runner = `ERROR`/Evidenzproblem, nicht automatisch Code-FAIL; echte normverletzende Oracle-Witnesses = fachlicher FAIL-Kandidat. Beide blockieren letztlich die strikte Freigabe über P04.

## Versionierung
Ein neuer genehmigter Spec-Stand und neues Testinventar erzeugen neuen Lock/Run. Alte Evidence bleibt historische Evidenz, wird aber nicht unbemerkt wiederverwendet. Bei Baseline-Veränderungen muss Scope-Diff erzeugt werden; atomare Recheck-Pflichten werden in P04/P09 behandelt.
