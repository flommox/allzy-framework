# 06 — Aufgabenstand und Übergabe

Der Aufgabenzustand ist kein Memory-Backend und kein Ersatz für den Quellcode. Er ist eine **Arbeitsnotiz** über Ziel, aktuellen Fortschritt, tatsächliche Änderungen und verbleibende Entscheidungen. Er darf Datei- oder Testwahrheit nicht überschreiben. Ein Team kann ihn in einer Issue, Datei, Datenbank oder Host-Session verwalten.

## Minimale Übergabe

- Ziel und abgegrenzter Umfang der Aufgabe.
- Ausgangsrevision/Dateien, wenn verfügbar.
- Tatsächlich durchgeführte Schritte; keine bloßen Pläne als „fertig“ ausgeben.
- Tests/Prüfungen mit konkret ausgeführtem Befehl und Ergebnis.
- Verifizierte Entscheidungen mit Quellen und offenen Entscheidungen ohne erfundene Freigabe.
- Gefundene Konflikte, Risiken, Scope-Grenzen.
- Exakter nächster Schritt und notwendiger Zugriff.

**Memory** ergänzt hier relevante historische Zusammenhänge, ersetzt aber die technische Übergabe nicht. Eine Memory-Zusammenfassung aus einem alten Chat darf einen aktuellen, belegten Buildfehler nicht verdecken.

## Parallele Agenten

Wenn mehrere Agenten arbeiten, sind Schreibberechtigung, Branch-/Dateiversion und Merge-Prüfung gesondert zu organisieren. Ein Memory-Eintrag darf nicht als Lock, transaktionaler Zustand oder Freigabe missverstanden werden. Nach parallelen Änderungen müssen betroffene Tests wiederholt werden; Konflikte werden sichtbar dokumentiert.

## Repository-Neutralität

Das Framework erklärt dieses Verhalten als Methode und enthält kein Pflichtformat `.allzy/tasks/`, keine verpflichtenden Tags oder Statusdateien. Beispiel-Markdown reicht für Teams ohne spezielle Werkzeuge aus.
