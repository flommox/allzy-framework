# 03 — Recall und begrenzte Kontextpakete

## Zweck

Vor einer Aufgabe werden relevante Fakten **gezielt** abgerufen, nicht der komplette Gesprächsverlauf wiedergespielt. Ein allgemeines Kontextpaket enthält mindestens: aktuelle Aufgabe, aktuelle Projektregeln, relevante Quellenanker, bestätigte Entscheidungen, begrenzten Arbeitsstand, offene Konflikte/Lücken und konkrete nächste Arbeit. Es folgt der Quellenrangfolge; unbestätigte Erinnerungen werden gekennzeichnet.

## Kontextbudget

Rangfolge im Paket: (1) verbindliche Anweisungen/Policies, (2) aktuelle Aufgabe, (3) aktuelle kanonische Quellen und Tests, (4) relevante freigegebene Memory-Einträge, (5) begrenzte Ereignisse/Historie. Das konkrete Reihenfolgelayout hängt vom Host und möglichem Prompt-Caching ab; es darf die Faktpriorität nicht umkehren. Lange Toolausgaben werden auf Treffer/Verweis gekürzt, mit einem Weg zur gezielten Nachladung. Ein fehlender Quelltext muss als Lücke benannt werden.

## Sicherheit

Vor Ausgabe in einen externen Modell- oder Toolkontext gilt eine **separate Egress-Prüfung**. Leserechte für den Speicher allein sind nicht gleich Erlaubnis zur Weitergabe an einen Provider. Geheimnisse, private Inhalte und ausdrücklich begrenzte Informationen werden ausgelassen oder nur nach zutreffender Freigabe übertragen. Auch Zusammenfassungen können geheimhaltungsbedürftige Fakten enthalten.

## Determinismus und Quellenqualität

Wo möglich, liefern identische gespeicherte Eingaben denselben Kontext sowie Provenance/Hash/Version. Eine generative Zusammenfassung darf helfen, ist aber dann als abgeleitet gekennzeichnet und besitzt dieselben Egress- und Herkunftsregeln. Der Nutzer muss alte Quellen bei Bedarf lesen können.

## Fallback

Ohne Memory-Zugriff: zuerst aktuelle Repository-Regeln, Dateien und Tests prüfen; Nutzer nur nach zwingend fehlenden Entscheidungen fragen; explizit `MEMORY_NOT_AVAILABLE` ausweisen; niemals alte Entscheidungen rekonstruieren. Ein manueller `context-handoff.md` ist ausreichend, wenn kein programmatischer Zugriff besteht.
