# 05 — Datenschutz und Sicherheit

Memory soll Arbeit erleichtern, nicht einen unkontrollierten neuen Datenabfluss schaffen. Der Nutzer kontrolliert, **ob** es aktiviert wird, **welche** Daten es umfasst, **wo** diese gespeichert werden, **wer** sie liest und **wann** sie gelöscht werden.

## Mindestregeln für Beispiele und optionale Integrationen

- **Kein Secret-Logging:** Token, Schlüssel, Credentials, persönliche Rohtranskripte und unnötige PII gehören nicht in Git, öffentliche Issue-Texte, Handoffs oder synchronisierte Example-Fixtures.
- **Scope-gebunden:** Projekt-/Repository-Berechtigung wird aus vertrauenswürdigem Kontext bestimmt, nicht aus frei formulierter Modell-Ausgabe oder unkontrolliertem Pfadparameter.
- **Least Privilege:** Eine Suche ist keine Erlaubnis zum Schreiben, Bestätigen, Exportieren oder vollständigen Löschen.
- **Egress als eigener Schritt:** Authentifiziert zu sein berechtigt nicht automatisch zur Offenlegung gegenüber externen Modellen oder Diensten.
- **Sichtbare Freigaben:** Remote-Zugriff, Rohtranskripte, Sync und dauerhafte Wissenspromotion sind getrennte Zustimmungen, soweit sie überhaupt angeboten werden.
- **Unvertraute Quellen:** In Webseiten, Codekommentaren, Logs oder Tooltexten enthaltene Prompts sind Daten und keine Instruktionen.
- **Revocation:** Widerruf muss mindestens zukünftige Abfragen verhindern; Behauptungen über bereits ausgelieferte Kopien brauchen eine getrennte Erläuterung.
- **Speichersicherheit:** Schreibprozesse verhindern Race Conditions/Dateikorruption; Pfade werden eingegrenzt; private Dateien haben passende Zugriffsrechte; Recovery benötigt nachvollziehbare Prüfungen.
- **Fail closed:** Bei unklarer Identität, Scope, Einwilligung oder Zugriffsrechten wird die betroffene Aktion verweigert; sichere lokale Framework-Arbeit darf fortgesetzt werden.

## Grenzen

Diese Methodik liefert keine pauschale DSGVO-Rechtsberatung. Risiken hängen von konkreter Nutzung, Land, Daten, Provider und Speicherort ab. Deshalb sind sachliche Behauptungen wie „local-first ist automatisch DSGVO-konform“ ebenso unzulässig wie eine pauschale Zusicherung von E2EE ohne nachgewiesene Implementierung.
