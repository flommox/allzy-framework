# 02 — Erfassen, prüfen, dauerhaft speichern und löschen

## Capture

Am Ende eines sinnvollen Schritts kann ein Agent oder Mensch kurze Erkenntnisse festhalten: Entscheidung, Begründung, betroffene Quellen/Dateien, verifiziertes Ergebnis, verbleibendes Risiko, Gültigkeitsbereich. Es wird **nicht** ungefiltert jeder Token des Chats gespeichert. Transkripte sind nicht der Standarddatenträger für dauerhaftes Wissen.

## Candidate → Review → Confirmed Knowledge

Eine Beobachtung wird als Kandidat mit `UNVERIFIED` markiert. Vor der dauerhaften Nutzung ist ein Review erforderlich: Quellenanker passt, Scope ist korrekt, Datenschutz wurde geprüft, Gegenbelege wurden berücksichtigt, Nutzer/Repository-Policy erlaubt die Promotion. Ein Agent darf Kandidaten vorschlagen; das Modell allein ist nicht die Instanz, die sich dauerhaftes Wissen selbst bestätigt.

Erfolgskorrektur: Eine Lektion aus einem Fehlversuch darf erst nach belegter erfolgreicher Korrektur als Kandidat erscheinen. Eine frühere fehlgeschlagene Strategie wird nicht als Best Practice gespeichert. Unbekannte und unvollständige Ergebnisse bleiben als offene Punkte erhalten.

## Konsolidierung

Mehrere Episoden können für die Kontextnutzung zu einem Thema zusammengefasst werden. Der Ausgangsbeleg bleibt nachvollziehbar; die Verdichtung ersetzt weder die Rohquelle noch den bestätigten Sachstand. Nicht die Menge der gespeicherten Erlebnisse, sondern die Belegqualität entscheidet über den Nutzen.

## Rücknahme/Löschung

Retention und Gültigkeit sind getrennt. Nutzer können Einträge korrigieren, deaktivieren oder löschen. Eine echte Löschung darf nicht als „nur im Suchindex ausgeblendet“ dargestellt werden. Wenn eine tatsächliche Sync-Lösung Kopien besitzt, ist die Löschfortpflanzung mit sicheren Wiederanlaufregeln Teil **dieser optionalen Lösung**, nicht eine Voraussetzung zur Nutzung des allgemeinen Frameworks.

## Minimales Akzeptanzszenario

Ein Agent lernt aus einem erfolgreichen Test, dass ein Repository ein bestimmtes Buildkommando nutzt. Er dokumentiert den tatsächlichen Testbeleg, schlägt die Regel vor, aber stellt sie nicht als bestätigte projektweite Wahrheit dar, bis sie geprüft ist. Ein später geändertes Buildskript markiert die alte Regel als stale statt blind ausgeführt zu werden.
