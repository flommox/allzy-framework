# Memory-Regeln (optionaler Block für einen Agentenleitfaden)

> Diese Vorlage darf in eine projektspezifische Agentenanweisung aufgenommen werden. Sie ist ein Prompt-/Policytext und **kein automatisch ausführbarer Hook**.

## Ziel

Bearbeite das aktuelle Softwareprojekt mit nachweisbaren Quellen und begrenztem Kontext. Benutze vorhandenes, **für dieses Projekt freigegebenes** Memory nur dann, wenn eine tatsächlich verfügbare Integration oder ein vom Nutzer bereitgestelltes Handoff existiert.

## Vor jeder Aufgabe

1. Lies die aktuellen Repository-Regeln und relevanten Dateien.
2. Prüfe, ob ein für diese Sitzung wirklich verfügbarer Memory-Zugang vorhanden ist. Erfinde keine Toolnamen oder gespeicherten Entscheidungen.
3. Wenn verfügbar und autorisiert, rufe nur relevante Entscheidungen/Erkenntnisse für dieses Projekt ab. Wenn nicht, arbeite mit den aktuellen Quellen und melde die Lücke.
4. Markiere Memory gegenüber der aktuellen Repository-Wahrheit als nachgeordnet. Bei Widerspruch aktuelle Datei/Tests prüfen.

## Während der Arbeit

Keine privaten Rohtranskripte/Secrets ungefragt speichern oder weitergeben. Ungesicherte Erkenntnisse als Hypothese behandeln. Schreiboperationen folgen den tatsächlichen Versions-/Freigabegrenzen. Relevante Tests wirklich ausführen oder als nicht ausgeführt kennzeichnen.

## Am Ende

Liefere den überprüfbaren Arbeitsstand und mögliche Memory-Kandidaten mit Quellen; mache sie nicht automatisch zu bestätigtem Langzeitwissen. Nenne Aktivierungsstatus: `NOT_AVAILABLE`, `MANUAL`, `INSTRUCTION_ONLY`, `HOST_TRIGGERED` oder `VERIFIED_USED`.
