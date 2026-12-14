# P02 — Verbindliche Beispielreisen und Korrekturschleifen

## Journey A — Ein kleines manuelles Tool
Start in Projektliste → Name `Sample Tool` anlegen → Zielplattform Web und Windows wählen → freies lokales Modelprofil `custom-provider/model-1` anlegen → echte Genesis-Vorlage auswählen → vollständig gerenderten Genesis-Prompt kopieren. UI bestätigt nur „kopiert“ und zeigt „Genesis extern erstellen“. Nach externem Ergebnis: ZIP auswählen; Files/Hashes kontrollieren; Source als Candidate importieren; anschließenden Segmentation-Handoff exportieren. Blockliste als Datei importieren und nachvollziehen; aus Blocks externer Modularization-Agent erstellt Modul/Ownership-Plan; erst nach Review darf Yin/Yang-Handoff vorbereitet werden. Gates A/B/C und Project-Close werden in der Timeline als unterschiedliche Stationen geführt.

## Journey B — Mehr Plattformen und wechselnde Modelle
Projekt wählt Desktop (Windows + macOS) und Web, Mobile explizit aus. Für Genesis wird ein XML-formatierendes Profil gewählt, für Specification ein universelles generisches Profil, für Coding zwei auswählbare Agentmodelle. Ein Export zeigt alle drei Zielplattformen; der Handoff enthält keine nicht gewählten Mobile-Vorgaben. Nach Gate A erstellt externer Agent aus spec-bound Docs-Handoff das einzige kanonische Triple AGENTS/CONTEXT/ACCEPTANCE. Es folgen für jedes der zwei Modelle unterschiedliche Promptvarianten und ein Index; `AGENTS.md` bleibt identisch. Eine Unit wird nur mit konkret gewähltem Modell gehandhabt.

## Journey C — Viele Fragmente und unvollständige Rückgabe
Genehmigter Package-Plan enthält 50 Fragmente. Nutzer selektiert 50, UI zeigt Zielgruppen, Quellen/IDs und Limits, exportiert mehrere Handoffs plus Batchindex. Ein externer Dokumentenprozessor liefert zuerst 42; IFA zeigt `42 returned`, `8 missing` und eine Reviewliste. Nach Rückgabe der acht übrigen Dateien werden diese revisions- und fragmentgenau zugeordnet; erst danach ist der Batch vollständig. Ein einziger falscher Parent-Hash blockiert nur betroffene eindeutig abhängige Items oder löst Unklarheit-Review aus; keine automatische Umorganisation.

## Journey D — Gate B mit fehlendem Dokument
Ein Docs-Agent sendet nur AGENTS und CONTEXT. Import akzeptiert Kandidaten nach sicheren Checks, Gate B meldet fehlende ACCEPTANCE und zugehörige Work-Unit-Evidence. UI erzeugt auf Nutzeraktion Korrektur-Handoff, nicht neue `ACCEPTANCE.md` aus eigener KI. Die reparierte Datei wird als neue Candidate-Revision hochgeladen; alter Bericht bleibt referenzierbar. Erst bei voller Pflichtabdeckung und nötigem Review kann Coding-Handoff erscheinen.

## Journey E — Stale Source und Rollen
Ein Yin/Yang-Vertrag wechselt nach Gate-B-Approval auf einen neuen Quellhash. Beim Projektöffnen zeigt die App den betroffenen Docs-/Code-Bereich mit `STALE`; der Nutzer kann dennoch sehen, was zuvor geprüft war, aber nicht dessen alte Freigabe als aktuell ausgeben. Ein manuell gesetztes Häkchen „erledigt“ ändert daran nichts. Der nächste erlaubte Schritt ist Impact Review und gegebenenfalls gezielter Repair statt allgegenwärtigem Reset.

## Journey F — Netzwerk offline
Die Anwendung läuft ohne Provider-Login, optionales Zieltool fehlt, Nutzer entscheidet sich für Copy/ZIP. Sämtliche lokalen Handoff-, Import-, Quarantäne- und Prüfanzeigen bleiben verfügbar. Ohne extern belegte Runtime-Tests bleibt Gate C möglicherweise blockiert, obwohl der Nutzer Code-Dateien importieren konnte. UI erklärt den Unterschied.
