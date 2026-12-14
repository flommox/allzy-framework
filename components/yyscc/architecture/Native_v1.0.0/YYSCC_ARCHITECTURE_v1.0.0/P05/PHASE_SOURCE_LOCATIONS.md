# P05 – Source Locations


## Source Location als geprüfte Aussage
`source-index` ist referenziell zum exakten Snapshot gebunden. Ein `source-location` ist URI + Source-Blob-Digest + 1-basierter Zeilen-/Spaltenbereich; optional `symbol_id` / AST-Identifier und SourceMap-Chain. Range nur verifiziert, wenn URI sicher innerhalb Workspace-Wurzel liegt, Datei hashgleich vorliegt und range gegen den tatsächlichen Linecount/Textoffset plausibel ist. P00 Finding-Location hat `uri`, optionale `line_start/end`, optional `symbol`/`digest`; P05 Details dürfen als Zusatz in `extensions` liegen, ohne P00-Schema zu ändern.

### Generierter Code
Eine Position in generiertem Source darf nur auf Originalcode projiziert werden, wenn eine korrekte, revisionsgebundene Transformationskette existiert. Sonst wird die echte generierte Datei angegeben oder die Position unverifiziert gelassen. Kein Erfinden einer „wahrscheinlichen“ Originalzeile. SourceMaps sind Daten und müssen wie andere untrusted Input geprüft werden.

### Verschiebungen und Rechecks
Eine neue Code-Revision invalidiert Source-Locations aus dem alten Snapshot. Reparaturreports dürfen `old_location` referenzieren, müssen aber auf neuer Revision neu auflösen. Renames, Symlinks, unterschiedliche EOL-/Encoding-Strategien und Monorepo-Roots dürfen keine Pfadidentitätskollision erzeugen. Codezeilen und Kommentarstrings sind untrusted und müssen vor Export escaped/redacted werden (P10/P11).

### Diagnosen ohne präzise Position
Ein unauflösbarer Fundort kann `source_ref` + `location_status=UNRESOLVED` erhalten; darf nicht als gesicherte Datei:Zeile behauptet werden. Ist der Befund auf einen Contract statt einen konkreten Codepfad bezogen, muss er als Spec-Gap oder Review statt als bewiesener Code-FAIL erscheinen.
