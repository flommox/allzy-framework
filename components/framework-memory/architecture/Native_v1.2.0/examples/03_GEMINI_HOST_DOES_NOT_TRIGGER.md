# Beispiel 03 — Host unterstützt die Anleitung, aktiviert aber keine Memory-Abfrage

Ein Nutzer legt eine Memory-Anweisung in einer vom Host lesbaren Datei ab. Es existiert außerdem irgendeine lokale Memory-CLI. Trotzdem zeigt die Session **keinen verifizierten Toolabruf** und die Antwort nutzt die gespeicherte relevante Entscheidung nicht. Das ist `INSTRUCTION_ONLY` oder `FAILED`, nicht `VERIFIED_USED`.

Der Nutzer kann einen manuellen Task-Handoff einfügen. Eine automatische Lösung erfordert eine für **diesen Host tatsächlich unterstützte** Lifecycle-/Toolintegration und End-to-End-Test. Das Framework verspricht keine erfundene Gemini-Konfigurationsoption und baut keinen weiteren Harness, um dies zu kaschieren.

**Ergebnis:** Aktivierungsrealität statt Toolbesitz-Illusion.
