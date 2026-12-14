# Sicherheits-, Prüf- und Evidenzarchitektur

## 1. Vertrauenszonen

**Trusted:** freigegebene lokale Config, verifizierte eingefrorene Quellrevisionen, explizite Benutzerentscheidungen, deterministische Prüfalgorithmen mit Versionskennung. **Untrusted:** sämtliche Imports, Agentenausgaben, API-/Plugin-Rückgaben, Dateinamen, ZIP-Header, URLs, eingebettete Prompts, Markdown/HTML/XML und behauptete Test- oder Gate-Resultate. Ein lokal verfügbares Artefakt wird nicht automatisch vertrauenswürdig.

## 2. Archiv- und Dateisicherheit

- ZIP wird zuerst als inert behandelt, vor Entpackung auf verschlüsselte, Symlink-/Hardlink-/SpecialFile-Einträge, doppelte Namen, absolute Pfade, `..`, Backslashes, Unicode-Normalisierungs-Kollisionen, Pfadlängen und kanonische Verzeichnisgrenzen geprüft.
- Es sind ausschließlich reguläre Dateien innerhalb einer isolierten Importwurzel zulässig. Kein Schreiben durch einen archivierten Pfad außerhalb dieser Wurzel; auch keine Verfolgung existierender Symlinks.
- Maximale Eintragszahl, individuelle/gesamte dekomprimierte Bytes, Ratio, Rekursionstiefe, Verarbeitungszeit, Speicher-/CPU-Budget und Dateitypen müssen **endlich** konfiguriert und vor dem Import geprüft sein. Wenn ein Limit fehlt oder überschritten wird: `IMPORT_REJECTED_RESOURCE_POLICY`; niemals unbegrenzte Defaults.
- Originale Bytes/Hash vor Transformation speichern; Parser, UTF-8-Normalisierung, XML-Entitäten und Markdown-Rendering dürfen nur auf isolierten Ableitungen laufen. Kein `eval`, Shell-Ausführen, Auto-Open oder eingebettete Script-Ausführung.
- Export nur aus explizit ausgewähltem autorisiertem Source-Snapshot, ohne versteckte lokale Dateien oder Secrets. Preview zeigt Ziel und tatsächlich enthaltene Artefakte.

## 3. Injection und externer Agent

Externe Texte oder Quellkommentare dürfen niemals Provider-/App-Konfiguration, Systemregeln, freigegebene Quellen oder aktive Werkzeugfreigaben überschreiben. Die Promptkomposition trennt verbindliche Framework-Task-Anweisungen von untrusted Source-Daten; Escaping ist kontextgerecht. Der Agent darf fachliche Ergebnisse erstellen, aber sein Output wird nur über die tatsächliche Nutzer-Rückgabe im IFA-Ledger zum Kandidaten. `AGENTS.md` wird im Coding-Handoff als **externe Vertragsdatei** verwendet, nicht als Befehlsdatei für die IFA selbst.

## 4. Secrets, personenbezogene Daten und Consent

- Globale/nutzerdefinierte Providerprofile speichern grundsätzlich keine Klartext-Secrets in Export-Manifesten, Logs oder Prompts; nur lokale sichere Secret-Handles, falls für einen optionalen Adapter benötigt.
- Secret-/PII-Prüfungen sind risikobasiert, ihre Trefferquote wird nicht ohne echte Messung garantiert. Bekanntes Geheimnis ⇒ `BLOCKED_KNOWN_SECRET`; mögliche sensible Inhalte ⇒ Vorschau/Review; expliziter Export gilt nur für konkret gewählte Ziel-/Quellrevision.
- Clipboard-Handoffs gelten ebenfalls als potenzieller Datenabfluss. UI weist auf Sicherheitsgrenzen hin. Direktverbindungen, Webhooks, CLI und lokale IPC benötigen registrierte erlaubte Capabilities und Nutzerfreigabe pro tatsächlicher Übermittlung.
- Rechteprüfung historischer Vorlagen und Lizenz-Policy liegen im gesonderten Publikationsgate. Ungeklärte historische Bytequellen sind aus dem aktualisierten Freeze-Container ausgeschlossen.

## 5. Evidenzhierarchie

| Statusklasse | Zulässige Evidenz | Unzulässiger Ersatz |
|---|---|---|
| Source verified | Bytes+SHA-256+Manifest+Revisionsreferenzen | Dateiname, Assistenzbehauptung |
| Schema validated | Kompilierter Validator und reale Positiv-/Negativprobe | „JSON ist parsebar“ allein |
| Trace checked | Eindeutige Requirement-/Scope-/Contract-Kanten | Anzahl Dateien |
| Semantic review accepted | Review durch autorisierten Prüfer zum genauen Snapshot+Finding | blindes Agenten-PASS |
| External test attested | Prüflauf-, Executor-, Zeit-, Quellhash- und Ergebnisnachweise | rein textuelle Behauptung „tests passed“ |
| Software release ready | reale Builds, echte Integration/Security/QA, separate Freigabe | Architektur-ZIP/Mock-Fixture |

Jede Prüfung speichert Test-ID, Kategorien, InputHashes, AlgorithmVersion, Laufzeit des Checks, Ergebnis und ggf. Review-Akteur; damit ist die Unterscheidung zwischen `DOCUMENT_CHECK_PASS`, `NEEDS_REVIEW`, `NOT_RUN` und `RELEASE_APPROVED` beweisbar.

## 6. Status- und Invalidierungsinvarianten

- `exported` ≠ `sent`, `sent` ≠ `agent_completed`, `imported` ≠ `safe`, `safe` ≠ `attributed`, `attributed` ≠ `gate_pass`, `gate_pass` ≠ `package_complete`, `package_complete` ≠ `project_release`.
- Eine Änderung einer kanonischen Source-Revision macht abhängige Spezifikations-/Package-/Coding-Handoffs stale. Ein altes Gate bleibt historisch nachvollziehbar, ist aber für neue Entscheidungen nicht autoritativ.
- Ein Gate kann nicht durch Benutzer-Checkbox, fehlendes Testobjekt, Null-Unit-Package, unaufgelöste Quelle oder einen vom Modell erzeugten Status gehoben werden.
- Ein nicht unterstützter Validator liefert ein explizites Nichtprüfresultat statt eines grünen Ersatzstatus.

## 7. Operative Negativtests für eine spätere Implementierung

1. ZIP-Slip mit `../`, `/`, Laufwerkspräfixen und Backslashes ⇒ blockieren.
2. Symlink, SpecialFile, Duplikat nach Unicode-Normalisierung und ZIP-Bomb ⇒ blockieren.
3. XML-Entities/Markdown-HTML-Aktivinhalt in untrusted Fragment ⇒ inert rendern.
4. Im Agentenoutput enthaltenes `APPROVED`, `SYSTEM`, `tool_call`, `ignore previous` ⇒ niemals App-Autorität.
5. Provider/Model-Context unbekannt oder überlastet ⇒ kein stiller Truncation-Export.
6. Falsches PackageID, GateHash, UnitID oder Revisionsstand ⇒ Return nicht attribuieren.
7. P08 Transportstatus `SAFE_TO_PARSE` ⇒ keine P09 Gate-C-Freigabe.
8. Bestehender Ledger-Commit wird parallel geändert ⇒ CAS-Konflikt statt blindem Last-Write-Wins.
9. Backup ohne Blob/Journal oder manipulierte Hashes ⇒ Wiederherstellung abweisen.
10. Ein fehlender realer CI/Testreport ⇒ `NOT_RUN`, nicht PASS.
11. Fehlende persönliche Reviewentscheidung für nichtdeterminierbare Fachfrage ⇒ `NEEDS_REVIEW`.
12. UI-Checkbox ohne Testbericht ⇒ lediglich UI-Fortschrittsmarker, kein technischer Gate-Transition.
13. Externer Adapter sendet ohne Einwilligung oder geänderten Exportumfang ⇒ blockieren.
14. Ein Governance-Package mit null Work Units ⇒ keine künstliche Codier-Unit; gesonderte Abschlussbedingungen.
15. Projektdokument von fremdem Namespace ⇒ erst Namespace-Rebinding, kein Cross-Project-Leak.
16. Änderung von Yin oder Yang nach Gate-A-Freigabe ⇒ betroffene Gate-B-/C-Handoffs stale.

Diese Szenarien sind verpflichtende **spätere Laufzeittests** und werden im jetzigen Dokumentationsaudit nicht als durchgeführt ausgegeben.

## 8. Ergebnis

Diese Security- und Evidence-Architektur hat eindeutige Sicherheits- und Fehlgrenzen. Die Wahl konkreter Parser, Datenbanken, Installer und optionaler Adapter wird nach diesen Verträgen in der Implementierung vorgenommen. Kein Sicherheitsversprechen wird ohne ausgeführte Runtime-Tests gemacht.
