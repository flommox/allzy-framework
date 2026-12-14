# 24 — Integrationsprofile und Entscheidungsbaum ohne Abhängigkeiten

## 24.1 Kleinste vollständige Lösung

Die Nutzerfrage lautet nicht „Welcher Memory-Stack muss installiert werden?“, sondern „Welche Informationslücke entsteht im gewählten KI-Entwicklungsablauf und was ist die kleinste belegbar funktionierende Antwort?“ Alle Profile unten haben denselben Frameworkprozess: Genesis → Segmentation → Modularization → Yin/Yang → Execution.

| Profil | Zusatzbedarf | Aktivierungsnachweis | Geeignet für | Nicht behaupten |
|---|---|---|---|---|
| Z0 ohne Memory | kein neuer Speicher | nicht erforderlich | einfache/kurze Aufgaben | historische Entscheidung wäre verfügbar |
| M1 manueller Handoff | Markdown/Issue/Text | sichtbare tatsächliche Übernahme | universell, jedes Modell | Auto-Trigger |
| H1 hostnative Memoryfunktion | vorhandener Host, Rechte | Host- und Sessiontest | bereits unterstützte Hosts | gleiche Funktion bei allen Hosts |
| C1 bestehende CLI | installierte vertrauenswürdige CLI | protokollierter Abruf, Policycheck | skriptbare lokale Nutzung | CLI werde automatisch benutzt |
| L1 optionaler lokaler Toolserver | vom Nutzer gewählter Adapter | Toolaufruf und Output | mehrere lokale Clients | Privatrechte allein durch lokalen Port |
| R1 optionaler Remote-Zugang | vertrauenswürdiges Hosting, AuthN/AuthZ | Zugriff- und Negativtests | Geräte außerhalb lokaler Laufzeit | allgemeine Freigabe per Login |
| S1 optionaler Sync | definierte Daten-/Konflikt-/Löschregeln | Offline-/Restore-/Revocation-Tests | dauerhaft mehrere Geräte | Sync sei automatisches Backup |

Man kann `M1` mit `C1`, `R1` mit `S1` oder keines der Profile kombinieren; es entsteht kein implizites Liefermodell. Ein Export ist nicht dasselbe wie Sync. Eine Toolserver-Integration ist nicht dasselbe wie eine Host-Pflicht zur Nutzung.

## 24.2 Entscheidungsfragen

1. Hat die aktuelle Aufgabe überhaupt ein Kontinuitätsproblem? **Nein:** Z0.
2. Reicht ein begrenztes, belegtes Handoff? **Ja:** M1; keine weitere Installation.
3. Hat der Host verifizierte Memory-Funktionen? **Ja:** H1 mit Test; **nein/unklar:** M1.
4. Muss Zugriff durch andere Tools automatisiert werden? **Nur bei Bedarf:** bestehende CLI/Host-API (C1), sonst M1.
5. Muss ein anderer Rechner unabhängig zugreifen? **Nur dann:** optional R1 mit echten Sicherheitsgrenzen.
6. Müssen Geräte unabhängig offline schreiben und später abgleichen? **Nur dann:** S1 nach Konflikt-/Löschmodell.
7. Braucht man einen Standardadapter wie MCP? **Nur für nachweislich kompatible Hosts:** optional L1/R1; Version und Clients testen.
8. Sind Daten privat oder unverifiziert? **Dann:** Datenklasse prüfen, keine Freigabe als Nebenwirkung.

## 24.3 Warum eine Implementierung nicht automatisch nötig ist

Der universelle GitHub-Leitfaden selbst ist eine Dokumentation. Ein Team darf ein eigenes Memoryprodukt bauen, aber die Methodenarchitektur bleibt vollständig, wenn ein anderer Entwickler ausschließlich `README.md`, `AGENTS.md`-Anweisungen, ein normales GitHub-Issue oder manuelle Markdown-Dateien benutzt. Sie verbietet auch keinen selbstgehosteten Dienst, solange dessen zusätzliche Pflichten getrennt benannt werden.

## 24.4 Abbruchbedingungen

Bei fehlender ausdrücklicher Zustimmung, ungeklärtem Datenfluss, nicht verifiziertem Hosttool, nicht nachgewiesenem Quellstand oder unpassender Lizenz darf ein optionaler Schritt nicht still aktiviert werden. Die **eigentliche Softwareentwicklungsaufgabe** kann unter den geltenden Grundrechten und mit manuell vorliegenden aktuellen Quellen weiterhin fortgesetzt werden.
