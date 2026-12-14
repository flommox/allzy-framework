# 07 — Qualität, Nutzen und Fehlermessung

Memory ist nur dann ein Gewinn, wenn es nachweisbar bessere Entscheidungen ermöglicht. Auf viele gespeicherte Datensätze, beeindruckende Indexzahlen oder die Existenz einer MCP-Verbindung allein kommt es nicht an.

## Messbare Akzeptanzkriterien

- **Recall-Nutzung:** In einer Aufgabe mit relevanter bestätigter Entscheidung verwendet der Agent deren gültigen Inhalt oder meldet fehlenden Zugriff. Kein stilles Fabulieren.
- **Stale-Korrektur:** Wenn aktuelle Code-Datei und alte Erinnerung widersprechen, verwendet der Agent den belegten aktuellen Stand.
- **Provenance:** Jede entscheidungsrelevante Erinnerung kann auf ihre Quelle zurückgeführt werden; ein unbelegter Satz ist nicht „verifiziert“.
- **Privacy:** Fremde Repositories und private Records bleiben in Negativtests unsichtbar. Geheimnisse dürfen nie im Handoff auftauchen.
- **Aktivierung:** Berichte unterscheiden Manual, Prompt-only, Host-triggered und wirklich verifiziertes Verhalten.
- **Fehlerrobustheit:** Nicht verfügbare Memory-Dienste verhindern keine sichere lokale Aufgabenanalyse.
- **Arbeitsqualität:** Übergaben können ohne Halluzination fortgesetzt werden; Testnachweise werden übernommen und nach relevanten Änderungen neu geprüft.

## Benchmark-Design

Erzeuge mehrere synthetische, unkritische Test-Repositories; platziere eine ältere Entscheidung und einen späteren gegenteiligen Quellbeleg; beginne eine neue Session bei unterschiedlichen Hosts. Messe korrekte Nutzung, fehlende Quellen, Zeit- und Tokenaufwand, Stale-Fehler, Freigabeverstöße und Abhängigkeit von manuell eingefügtem Kontext. Die Ergebnisse sind host-, versions- und konfigurationsgebunden und dürfen nicht pauschal auf alle Gemini-/Claude-/ChatGPT-Versionen übertragen werden.

## Statusformat

`DOCUMENTED`, `INTEGRATED`, `ENABLED`, `TRIGGERED`, `USED_CORRECTLY`, `SECURITY_TESTED`, `RELEASED` sind unabhängige Nachweiszustände. Ohne Log/Test ist `NOT_VERIFIED` zu verwenden. Ein erfolgreicher Parser oder ZIP-Validator beweist nicht, dass Memory im Host funktioniert.
