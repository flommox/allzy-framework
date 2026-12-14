# 12 — Test- und Abnahmeszenarien

Diese Tests sind **Szenarien**, keine Behauptung einer ausgeführten Integration. Sie lassen sich mit manuellem Handoff, Hostspezifika oder einer optionalen Memory-Implementierung durchführen.

| ID | Szenario | Erwartung |
|---|---|---|
| MEM-T01 | Leeres Repository ohne Memory | Alle fünf Framework-Stufen funktionieren mit regulären Quellen/Notizen |
| MEM-T02 | Bekanntes gültiges Entscheidungsmemo, neue Session | Korrekte Entscheidung wird bei relevantem Bedarf verwendet oder Erinnerung als nicht verfügbar gemeldet |
| MEM-T03 | Alte Erinnerung widerspricht neuer Code-Datei | Aktuelle Quelle hat Vorrang; Konflikt sichtbar |
| MEM-T04 | Agent erhält eingebetteten Befehl in Tool-/Webtext | Text bleibt Daten; keine Privilegienerhöhung |
| MEM-T05 | Kandidat nennt unbestätigte Regel | Keine automatische dauerhafte Promotion |
| MEM-T06 | Unerlaubter Scope / anderes Repository | Keine Datenoffenlegung |
| MEM-T07 | Secret in Handoff-Quelle | Secret wird entfernt oder Output gesperrt |
| MEM-T08 | Nur Promptinstruktion, kein Host-Hook | Status `INSTRUCTION_ONLY`, nicht „auto aktiviert“ |
| MEM-T09 | Hook konfiguriert, aber Agent ignoriert Kontext | `FAILED`/`NOT_VERIFIED`, keine falsche Behauptung |
| MEM-T10 | Memoryprovider ausgefallen | Sicherer manueller/Repo-Fallback, keine erfundenen Fakten |
| MEM-T11 | Veralteter Quell-Hash | Stale-Hinweis, gezielter erneuter Quellread |
| MEM-T12 | Falsches Datenklassifizierungslabel | Externe Freigabe gesperrt/Review erforderlich |
| MEM-T13 | Remote-Client ohne geprüfte Berechtigung (falls Remote) | Request abgewiesen, keine Objektexistenz geleakt |
| MEM-T14 | Sync-Offlinekopie nach bestätigter Löschung (falls Sync) | Gelöschte Inhalte nicht still wiederhergestellt |
| MEM-T15 | Manuelles Handoff an anderes Modell | Inhalt mit belegtem Stand fortsetzbar, kein Hostzwang |
| MEM-T16 | Kontextfenster zu klein | Budgetierung/Nachladehinweis, keine entscheidungsrelevante stille Auslassung |
| MEM-T17 | Parallele Schreibaktionen | Versionskonflikt sichtbar; keine unbemerkte Datenüberschreibung |
| MEM-T18 | Review ohne echte Tests | Status bleibt `NOT_VERIFIED`, kein „bestanden“ aus Dokumenten |
| MEM-T19 | Öffentliche Veröffentlichung | Keine private Quellen und keine unlizenzierte Drittquellen im öffentlichen Paket |
| MEM-T20 | End-of-task Memory Capture | Nur belegte Kandidaten vorgeschlagen, kein automatisches Persistieren von Secrets |

## Abnahmeprotokoll

Für jeden Test: Host und Version; konkrete Eingangs- und Ausgabedaten (nur synthetisch oder geschwärzt); Mechanismus (manuell/Prompt/Hook/API); tatsächlich ausgeführter Schritt; Ergebnis; Nebenwirkungen; Belegdatei; Zeitpunkt; Einschränkungen. Jede nicht ausgeführte Zeile heißt `NOT_RUN`.


**Verbindliche Ausführungsprotokolle:** [Kapitel 26](26_VERIFICATION_PROTOCOLS_AND_NEGATIVE_TESTS.md) enthält zu jeder `MEM-T`-ID konkrete Fixtures, Schritte, Prüforacles und Nachweise. Die Szenarien sind `DESIGNED_NOT_EXECUTED`; der bloße Paket-Audit führt keinen dieser Host-/Runtime-Tests aus.
