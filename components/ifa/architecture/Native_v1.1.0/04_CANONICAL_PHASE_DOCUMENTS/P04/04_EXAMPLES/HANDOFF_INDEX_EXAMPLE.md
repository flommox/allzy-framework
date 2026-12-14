# Fiktives Multi-Model-Handoff — nur Referenz

Stage: IMPLEMENTATION_DOCS_TASK. Ausgangspunkt ist ein **bereits freigegebenes** Yin/Yang- und Work-Unit-Paket. Ein externer Agent würde die folgenden drei **einmaligen modellneutralen** Dokumente erstellen:

- `AGENTS.md`
- `CONTEXT.md`
- `ACCEPTANCE.md`

Für **Zielprofil A**: `prompts/target-a.xml` (XML-Hülle). Für **Zielprofil B**: `prompts/target-b.md` (universelles Markdown). Beide Prompts beziehen sich auf denselben freigegebenen Snapshot; ein Agent darf nicht neue Anforderungen ergänzen. Das Indexdokument definiert nur einen Dateitransport; die beiden Promptdateinamen sind beispielhaft, nicht ein vorgetäuschter realer Export.

Ergebnisdateien werden nach externer Erstellung importiert und in Gate B geprüft; dieser P04-Beispielindex führt weder ein Modell aus noch erstellt er die drei fachlichen Dokumente.
