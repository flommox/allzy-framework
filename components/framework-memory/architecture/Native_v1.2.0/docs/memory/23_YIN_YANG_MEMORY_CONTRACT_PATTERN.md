# 23 — Yin/Yang-Muster für Memory in Entwicklungsaufgaben

## 23.1 Kein eigenes Memory-Produkt spezifizieren

Die Framework-Stufe **Specification (Yin/Yang)** übersetzt eine konkrete Softwareaufgabe in menschliche Absicht und maschinenprüfbare Bedingungen. Memory unterstützt das durch die korrekte Übernahme historischer Entscheidungen. Es diktiert der fremden Software keine Memory-Engine. Eine Spezifikation kann ausdrücklich `MEMORY_NOT_REQUIRED` bestimmen; das ist ein gültiger, vollständiger Vertrag.

## 23.2 Yin — menschliche Intention

Yin beantwortet: Was möchte der Mensch erreichen? Welches frühere Wissen ist hilfreich, aber heute erneut zu prüfen? Wer darf sich auf eine Entscheidung berufen? Welche Folgen hat eine falsche Erinnerung? Welche Teile sind out of scope? Ein gutes Yin formuliert Erfolg ohne Annahme einer besonderen KI, eines SDK oder einer Plattform.

**Beispiel (synthetisch):** „Nach einem Agentenwechsel soll ein Entwickler den Exporthandler fertigstellen. Die vereinbarte Offline-Nutzung bleibt bestehen; der neue Agent soll wissen, welche Tests wirklich bestanden haben, ohne private Sitzungsdaten mitzunehmen.“

## 23.3 Yang — prüfbarer Methodenvertrag

Yang für diese konkrete Aufgabe enthält:

- **Input:** aktuelle Aufgabenbeschreibung, erlaubter Scope, aktuelle Source-of-Truth, optional autorisierte Memory-Notizen.
- **Vorbedingung:** Source-/Revisionsprüfung und Datenberechtigungen erfolgt; bei fehlendem Memory ist Fallback definiert.
- **Invarianten:** alte Erinnerung überschreibt keinen aktuellen Code; Kandidat ist nicht bestätigt; Teststatus folgt ausgeführten Tests.
- **Aktion:** Agent erstellt einen kleinen, scopegetreuen Patch oder einen nachweisbaren Plan, je nach Frameworkstufe.
- **Output:** Liste geänderter Dateien, Testbefehle und Ergebnisse, Entscheidungen/Unsicherheiten, Handoff.
- **Fehlerfälle:** Stale-Quelle, fehlende Erinnerung, unzulässige Weitergabe, widersprüchliche Owner-Entscheidung, fehlgeschlagener Test.
- **Negative Tests:** manipulierte alte Entscheidung; private Daten in Rückgabe; keine Toolaktivierung trotz Konfiguration.
- **Abnahme:** prüfbare Belege statt LLM-Selbstbehauptung.

Diese Liste ist ein **Vertragsmuster**, keine normative JSON-Schema-/MCP-Tooldefinition.

## 23.4 Paarspezifikation — Beispiel

| Yin: Erwartung | Yang: objektives Kriterium |
|---|---|
| „Der nächste Agent kennt den Stand.“ | Handoff nennt Auftrag, Versionsanker, aktuelle Quellen, echte Tests, offenen Blocker |
| „Eine falsche alte Regel soll nicht schaden.“ | Bei Konflikt gewinnt aktueller belegter Source-Stand; Konflikt sichtbar |
| „Memory ist optional.“ | Das gleiche Ziel lässt sich mit manueller Übergabe ohne Memoryprovider erreichen |
| „Keine privaten Chats in externe KI.“ | Ausgabepaket schließt private Daten aus, ungeprüfter Egress verweigert |
| „Gemini soll es nutzen, wenn wirklich möglich.“ | Host/version-spezifischer End-to-End-Test; kein generischer Auto-Claim |
| „Lernen ohne Halluzination.“ | Langzeit-Kandidat erst nach Testbeleg und gültigem Review bestätigt |

## 23.5 Keine Entscheidung erfinden

Wenn im bestehenden Projekt eine Fachentscheidung offen ist, darf Memory allenfalls die früheren **Argumente** zugänglich machen. Yang markiert `DECISION_PENDING` mit Entscheidungseigner. Der Agent trifft nicht autonom eine Produktentscheidung, nur weil ein altes Beispiel eine scheinbar passende Lösung enthält.

## 23.6 Cross-Audit in der Methode

Yin/Ziele und Yang/Tests werden in beide Richtungen geprüft: Jedes bestätigte Nutzerziel besitzt ein testbares Kriterium; jedes technische Kriterium lässt sich auf ein aktuelles Ziel, eine Risikoentscheidung oder eine belegte Sicherheitsregel zurückführen. Memory ist **Beweismaterial**, nicht der automatische Owner der Anforderungen. Der unabhängige Prüfer benutzt aktuelle Dateien/Logs und vermerkt ausdrücklich, ob das Memory tatsächlich zur Korrektheit beigetragen hat.
