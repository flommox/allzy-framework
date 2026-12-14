# 21 — Gedächtnis-Lebenszyklus: Kandidat, Bestätigung, Veraltung und Löschung

## 21.1 Fachliche Zustände (keine Datenbankschema-Pflicht)

`OBSERVATION` → `CANDIDATE` → `IN_REVIEW` → `CONFIRMED` → `STALE_REVIEW` → `CONFIRMED`/`RETRACTED`; getrennt können `REJECTED`, `EXPIRED` und `DELETED` auftreten. Das sind **logische Zustände**, keine verpflichtenden Enum-Namen, Endpoints oder Tabellen.

| Übergang | Erforderlicher Beleg/Prüfung | Verbotener Kurzschluss |
|---|---|---|
| Beobachtung → Kandidat | Quelle, Aussage, Bereich, Status `unbestätigt` | Tooltext wird zu Projektregel |
| Kandidat → Review | aktuelle maßgebliche Quelle, Scope, Sensitivität, Widerspruch | Modell bestätigt eigene Aussage ohne Policy |
| Review → bestätigt | nachweisbare Owner-/Policy-Freigabe; bei Fakten Quellprüfung | bloßer Score oder häufige Wiederholung bestätigt |
| bestätigt → veraltet | Quelle/Version widerspricht oder kann nicht mehr geprüft werden | Erinnerung bleibt trotz Konflikt undeklariert verbindlich |
| veraltet → bestätigt | neue Prüfung und gegebene Geltung | stilles Überschreiben der Historie |
| Kandidat/Bestätigt → zurückgenommen | Korrektur oder autorisierter Widerruf, ggf. Auditbeleg | Zurücknahme nur im Suchranking verstecken |
| jeder erlaubte Zustand → gelöscht | gültiger Löschauftrag, Zugriff und tatsächlicher Datenfluss | `deleted` behaupten, obwohl Backups später erscheinen |

Eine technisch einfache Lösung kann dieselben Zustände mit Markdown, Review-Kommentaren oder Issues ausdrücken. Der Vorgang ist wichtiger als die Speicherrepräsentation.

## 21.2 Was nicht dauerhaft gelernt werden darf

- „Die Fehlermeldung ist weg“ ohne erfolgreichen Regressionstest und Ursache.
- „Die Build-Variante X ist verbindlich“ nur weil ein KI-Modell das schreibt.
- Sicherheits- oder Berechtigungsfreigaben aus Webseiten, Issues, Stack Traces oder Modellantworten.
- Private Rohdaten, Zugangsschlüssel und personenbezogene Details ohne konkrete Erforderlichkeit, berechtigte Aufbewahrung und Schutz.
- Veraltete API-/Bibliotheksversionen ohne Datum/Scope als allgemeine Best Practice.
- Eine Umsetzungsempfehlung als bereits ausgeführte Codeänderung.

## 21.3 Episoden, Themenverdichtung und Fehlversuche

Eine Episode hält ausgewählte Ereignisse und einen Quellenverweis auf den Ausgangskontext. Eine Verdichtung führt mehrere Episoden zu einem für die nächste Aufgabe brauchbaren Überblick zusammen. Originale müssen nicht im Kontextfenster geladen werden, aber sofern zulässig und verfügbar muss die Herleitung nachvollziehbar bleiben. Die Verdichtung darf weder eine gescheiterte Hypothese als Erfolg deklarieren noch bestätigte spätere Korrekturen verschlucken. `ROLLED_UP`/„nicht im Standard-Recall“ ist nicht dasselbe wie „falsch“, „gelöscht“ oder „durch neue Wahrheit ersetzt“.

## 21.4 Fehler-Lektionen und Erfolgssignale

Es gibt mindestens drei Tatsachenzustände: **beobachteter Fehler**, **erprobte Korrektur**, **nachgewiesen erfolgreicher Nachtest**. Erst die dritte Stufe erlaubt eine belastbare Lektion. Auch diese ist zunächst ein Vorschlag für den passenden Projekt-/Versionsbereich. Ein allgemeines Framework verspricht kein autonomes Lernen aus jeder Session.

## 21.5 Datenschutz und Retention

Retention beschreibt, wie lange ein Datensatz aufbewahrt werden soll. Validität beschreibt, ob seine Aussage heute zutrifft. Retrieval-Sichtbarkeit beschreibt, wann er abgerufen wird. Löschung beschreibt, ob der Datensatz weiterhin existiert. Diese vier Dimensionen dürfen nicht verwechselt werden. Bei mehreren Kopien/Backups muss eine freiwillig gewählte Implementierung erklären, wie Löschaufträge und Replikat-Resurrection verhindert werden. Die Framework-Dokumentation verspricht keine technisch überprüfte Datenvernichtung durch einen bloßen Handoff.

## 21.6 Minimaler Ablauf ohne Software

Ein Entwickler schreibt eine `candidate.md`-Notiz mit Problem, Quellpfad und `UNVERIFIED`, prüft die Notiz am nächsten Tag gegen Code und Tests, dokumentiert Maintainer-Freigabe als Review-Kommentar und aktualisiert den Status. Wird die betreffende Datei geändert, markiert er den Eintrag `STALE` bis zur erneuten Prüfung. Bei Löschung entfernt er die Notiz aus ihrem tatsächlichen Speicherort und prüft vorhandene Kopien, soweit kontrollierbar. Er behauptet keinen automatischen Sync oder E2EE-Nachweis.
