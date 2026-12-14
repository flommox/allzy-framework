# P05 — Durchgängiges konkretes Beispiel (fiktiv)

**Menschliche Eingabe:** „Baue eine lokale Notiz-App für Desktop und Web. Private Notizen dürfen ausschließlich durch ihren Eigentümer gelöscht werden. Kein Mobile.“ Das ist ein Modellbeispiel, keine zusätzliche Framework-Produktvorgabe.

1. P02-Projekt `project-demo`, Ziele `desktop, web` und nicht `mobile`. Genesis: nutzerdefiniertes Claude-artiges XML-Format in P04 mit echter Full-Template-Revision.
2. Handoff `GENESIS_PROMPT` exportiert nur Projektidee, Ziele, Quell- und Ausgabevertrag. Externer Agent erzeugt `genesis/master.md` und das Inputmanifest. Importrecord enthält `source-master` sowie `slice-permission` (Löschautorisierung), `sha256` und `OPEN_QUESTION` für unbeantwortete Sync-Fragen.
3. `GENESIS_SOURCE_VERIFIED` durch strukturelles und menschliches Review, bindet Snapshot `snapshot-genesis`.
4. `SEGMENTATION_TASK`: Agent erzeugt `block-security`, bindet `slice-permission`. Die App prüft die Referenz und Coverage. Fachlich bestätigt ein Mensch die Topic-Grenze.
5. `MODULARIZATION_TASK`: Agent liefert `module-access` als einzigen Primary Owner von `slice-permission`. App prüft Kanten/Owner und unterstützt Review.
6. `PACKAGE_PLANNING_TASK`: Externer Agent schlägt `package-access` und `unit-access` vor, Scope `FULL_YIN_YANG` wegen Security, Acceptance Source `test-access`. Nach Approval werden nur Handoff-Container deterministisch materialisiert. Der Package-Plan ist ein Teilauftrag der P03-Stage `MODULARIZATION_TASK` mit P05 `task_kind=PACKAGE_PLAN`.
7. **P06** erstellt Yin/Yang durch externe Agenten, Gate A. **P07** erstellt AGENTS/CONTEXT/ACCEPTANCE extern und prüft Gate B. **P09** verarbeitet zurückgegebenen Code und externe Evidence mit Gate C.

## Fehlerweg
Wird der SourceSlice beim Rückimport plötzlich als `slice-unknown` bezeichnet, wird der Segmentation-Plan trotz syntaktisch gültiger JSON zu `BLOCKED_UNKNOWN_SOURCE`. Die App erzeugt einen Fehlerbericht und Korrektur-Handoff, aber schreibt `slice-permission` nicht eigenmächtig in der Agentenantwort um.

## Andere Zielmodelle
Ein anderes Modellprofil ändert nur XML/Markdown/Custom-Handoff-Format, nicht `slice-permission`, Module, Work Unit oder Acceptance Contract. `mobile` wird nicht automatisch durch ein Modell-Default eingeführt.
