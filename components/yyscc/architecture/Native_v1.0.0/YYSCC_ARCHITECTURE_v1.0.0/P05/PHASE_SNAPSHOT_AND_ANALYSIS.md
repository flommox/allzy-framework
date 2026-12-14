# P05 – Snapshot And Analysis


## Revisionsidentität und Input-Capture
Statische Evidenz gilt nur über einen fixen P04 Code-Snapshot, der über P00/P02 Baseline-Hashes adressiert wird. Ein Snapshot umfasst alle für den jeweiligen Check erforderlichen Sourceblobs, explizit geprüfte Generierung, Build-Flags, conditional compilation, Packages/Lockfiles, Module-Resolution, dynamische Imports und relevante Konfigurationsstände. Falls das Set für eine normativ verlangte Ganzheitsbehauptung nicht schließbar ist: `INCONCLUSIVE`.

### Neutraler Snapshot- und Source-Index
`source-index` enthält `code_digest`, `workspace_id`, Sourceblobs `(uri,digest,line_count,is_generated)` und ggfs. `symbol_id`, `range`, `language`, `generated_from`. Pfade sind relativ zur deklarierten Workspace-Wurzel, canonical normalized, ohne Traversal/escape; URI-Form und symlink policy werden vom Host validiert (nicht durch Dateiname allein). Cross-file relocation muss über Blob-Digests und Transformationsprovenienz nachvollziehbar sein.

## Nicht ausführende Analysepipeline
1. Deklarierten Task, seine Pflichtmethoden, Scope und Lock prüfen (P02/P03/P04).
2. Capability/Trust für die benötigte Sprache, Grammar und Buildvariante matchen.
3. Snapshot dokumentiert und unverändert halten; Parser/Compiler nur in durch Host genehmigter Umgebung öffnen.
4. AST/Symbole/Typen/CFG/IR mit den konkret erforderlichen Semantikmodellen bauen; fehlende Module/Dynamic Resolver markieren.
5. Gebundene Yang-Obligation auf explizite Oracle-Assertions projizieren; kein ungebundener Text-Oracle.
6. Analysis-Completeness, Soundness-Prämissen und Scope-Abdeckung prüfen.
7. Static Assertions/Findings erzeugen, Provenienz und genutzte Symbole angeben; nur qualifizierte Belege weitergeben.
8. P03 Trace aktualisierbar machen, aber nie den Pflichtnenner verändern; P04 Status/Gate entscheiden lassen.

## Reproduzierbarkeit
Gleiches Snapshot-Tupel mit demselben deterministischen Algorithmus liefert dieselbe nominale Aussage; Nichtdeterminismus (z.B. inkonsistente Caches, Parallelität, Compiler-Plugins) muss in den Annahmen offengelegt werden. Content Hash ist Inhaltsintegrität, **kein Authentizitätsnachweis** (P08). Statische Analyse muss nicht ohne Compiler-Toolchains auskommen; diese dürfen jedoch weder exklusiver Anbieterzwang noch globale Runtime-Voraussetzung sein.

## Unsupported und unsound
Unzulässige Symbolauflösung, unsaubere Codegenerierung, Projekt-Plugins mit Seiteneffekten oder externe Metadaten ohne Provenienz blockieren an der betroffenen Verpflichtung. Potentiell ausführbare Build-Skripte laufen nicht als Nebeneffekt des bloßen statischen Scans; für jede notwendigen Ausführung ist eine P06/P11-Policy erforderlich.
