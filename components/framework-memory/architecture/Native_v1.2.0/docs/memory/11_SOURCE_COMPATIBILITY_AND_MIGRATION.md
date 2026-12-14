# 11 — Umgang mit älteren Systemen und Migration

**Korrektur zur früheren Phasenplanung:** Es ist nicht die Aufgabe des universellen Frameworks, das aktuell vorhandene System A oder System B weiterzuentwickeln. Diese Systeme sind alte lokale Referenzimplementierungen. Ihr Zustand sagt weder aus, wie das Framework Memory zwingend organisieren muss, noch ob die Methoden bei anderen Agenten tatsächlich aktiviert werden.

## Was aus Legacy nutzbar bleibt

- Strukturidee „laufende Aufgabe ist nicht langfristiges Gedächtnis“.
- Quellenpriorität, Provenance, explizite Wissenspromotion, bewusst begrenzte Rohtranskripte, nichtdestruktive Verdichtung.
- Praktische Erfahrungen mit Race Conditions, Indexstaleness, Projektgrenzen und Geheimnis-Scanner.

## Was *nicht* abgeleitet werden darf

- Verpflichtung zur Nutzung von Python, `ContinuityOrchestrator` oder einem vorhandenen CLI.
- Verpflichtung zu `.context-memory/` oder `.allzy/tasks/`.
- Verpflichtung, konkrete Legacy-Bugs zu reparieren, bevor ein neues Framework-Dokument veröffentlicht werden darf.
- Verpflichtung zu einer separaten System-A/B-Engine, einem Harness oder einem Server.
- Behauptung, dass ein vorhandenes Tool im Host automatisch getriggert und genutzt wird.

## Bei tatsächlicher Wiederverwendung

Nur ein separates, konkret beauftragtes Implementierungsprojekt darf alte Daten importieren oder altes API-Verhalten weiterführen. Dann ist vor einer Migration eine Bestandsaufnahme, Datensicherung, Transformations-/Verlustanalyse, Privacyprüfung, Rollback-Plan und echte Testausführung notwendig. Ein Dokumentationsprojekt veröffentlicht weder echte Nutzerdaten noch kopiert es historische private Quellen in ein öffentliches Repository.
