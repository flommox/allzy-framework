# 01 — Informationstypen, Grenzen und Rangfolge

Das Framework spricht von **Informationsrollen**, nicht von zwingenden technischen Systemen. Ein Anbieter kann alles in einem Datenspeicher halten; ein anderes Team verteilt es auf Dateien, Issue-Tracker und lokale Notizen.

| Rolle | Inhalt | Primäre Autorität | Typischer Geltungsbereich |
|---|---|---|---|
| Aktuelle Quellenwahrheit | Geprüfte Dateien, Spezifikationen, ausgeführte Tests | Autoritative aktuelle Quelle | Repository/Projekt |
| Aktueller Arbeitszustand | Ziel, Fortschritt, Blocker, nächste Schritte, Diff | Laufende Aufgabe + aktuelle Arbeitskopie | Aufgabe |
| Sitzungskontext | Wichtige Ereignisse, frühere Versuche, begrenzte Episode | Historischer Verlauf, kein aktueller Quellbeweis | Sitzung/Projekt |
| Kandidat | Mögliche langfristig relevante Erkenntnis | Noch nicht bestätigt | Begrenzt, bis Prüfung |
| Bestätigtes Wissen | Dauerhaft freigegebene Projektregel/Erkenntnis | Bestätigung und ggf. aktuelle Quelle | Autorisierter Projektbereich |
| Verdichtung | Themenbezogene Zusammenfassung mit Belegen | Abgeleitet, niemals höher als Quellen | Kontextbudget |
| Hypothese | Unverifizierte Vermutung | Keine Aussageautorität | Kurzlebig |
| Ergebnis-/Auditbeleg | Testlog, Diff, Review, Referenz | Der jeweilige tatsächliche Beleg | Änderung/Release |

**Rangfolge bei Tatsachen:** frische überprüfte Quelle vor bestätigtem Wissen vor abgeleitetem Verlauf vor Hypothesen. **Rangfolge bei Anweisungen:** explizite Nutzeranforderung innerhalb geltender Sicherheits-/Repository-Regeln; gespeicherte Inhalte dürfen keine höherrangigen Berechtigungen oder Vorgaben überstimmen.

Widersprüche zwischen alter Erinnerung und aktuellem Code erzeugen einen **sichtbaren Konflikt**, keinen automatischen Patch und keine verdeckte Löschung. Eine geänderte Quelle markiert abhängige Erinnerungen zunächst als möglicherweise veraltet; „veraltet“ bedeutet nicht automatisch „falsch“.

Historische Begriffe wie System A (Task State) und System B (Context Memory) illustrieren diese Rollen, definieren aber keine Norm. Auch ein moderner Harness ist nur ein möglicher Konsument dieses Arbeitsmodells. Der Framework-Text muss unabhängig von dessen internem Architekturstand bleiben.
