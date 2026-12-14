# 04 — Aktivierung: Wie AI Memory wirklich benutzt

## Zentrales Problem

**„Das Werkzeug ist implementiert“ bedeutet nicht „der Agent verwendet es“.** Gemini/Antigravity, Claude, ChatGPT und andere Hosts unterscheiden sich in unterstützten Hooks, Werkzeugregistrierung, Berechtigungen, Context-Injection und Session-Lifecycle. Das Framework schreibt keinem Host Fähigkeiten zu, die dieser nicht nachweislich bietet.

## Aktivierungsstufen

| Stufe | Mechanismus | Was tatsächlich zugesichert werden darf |
|---|---|---|
| A0 | Kein Memory verfügbar | Normale Framework-Methode funktioniert ohne Memory |
| A1 | Manueller Kontext/Handoff | Nutzer oder Agent übergibt sichtbar einen gewählten Abschnitt; keine Autonutzung |
| A2 | Agentenregel/Prompt weist zum Recall an | Modell *soll* abrufen, tatsächliche Nutzung muss pro Sitzung kontrolliert werden |
| A3 | Host unterstützt bestätigte Hooks/Tool-Policies | Vor definierten Ereignissen wird berechtigter Recall technisch ausgelöst, sofern Hostkonfiguration das tatsächlich erzwingt |
| A4 | End-to-End verifiziert | Logs/Tests zeigen, dass geeignete Information rechtzeitig, korrekt und ohne Datenleck genutzt wurde |

A2 darf nie als A3/A4 vermarktet werden. Host-spezifische Dateien wie `AGENTS.md` oder `CLAUDE.md` sind Anweisungen und können von Hosts ignoriert oder unvollständig umgesetzt werden; sie sind kein allgemeiner Daemon.

## Lebenszyklus-Ereignisse (abstrakte Integrationspunkte, keine standardisierten Hook-Namen)

- **Start einer Aufgabe/Sitzung:** Bestandsquellen und einschlägige bestätigte Entscheidungen abrufen, wenn Autorisierung und Tool vorhanden sind.
- **Vor einer risikoreichen Änderung:** aktuelle Quellen/Versionen neu validieren; ältere Erinnerung nicht als alleinigen Änderungsgrund nutzen.
- **Nach Tests/Review:** neue belegte Erkenntnisse als Kandidaten vorschlagen, keine automatische Veröffentlichung in das dauerhafte Wissen.
- **Bei Kontextfensterwechsel/Handoff:** begrenztes Paket mit Quelle, Änderungen, offenen Fragen und Tests bereitstellen.
- **Bei Aufgabeabschluss:** abschließenden Status und Prüfergebnisse getrennt vom dauerhaften Memory sichern.

## Operationales Aktivierungsrezept

1. Host-Fähigkeiten anhand aktueller Dokumentation und realem Test feststellen. Keine erfundenen Konfigurationsschlüssel, Events oder MCP-Toolnamen.
2. Bestehende, ausdrücklich verfügbare Trigger oder anerkannte Benutzerinteraktion auswählen.
3. Berechtigung und Repository-Scope vor jedem Toolabruf prüfen.
4. Recall mit einer **bekannten, unvertraulichen Testentscheidung** auslösen.
5. Prüfen, ob der Agent sie bei einer relevanten Aufgabe **korrekt und quellgetreu** verwendet.
6. Negativ prüfen: fremdes Repository, fehlende Berechtigung, deaktiviertes Memory, stale Erinnerung, Geheimnis, abgebrochene Freigabe.
7. Ergebnis als `VERIFIED_USED`, `INSTRUCTION_ONLY`, `MANUAL`, `FAILED` oder `NOT_TESTED` berichten.

## Kein Host-Hook?

Nutze die manuelle Handoff-Vorlage oder einen Nutzeraufruf vor Aufgabenbeginn; das Framework bleibt vollständig nutzbar. Behaupte keine automatische Speicherung/Abfrage. Drittanbieter-Host-Anpassungen sind separate Rezepte und keine Pflicht des Frameworks.


**Präzisierung:** Die A0–A4-Tabelle ist eine vereinfachte Orientierung. Für Nachweise müssen Bereitstellung (`DOCUMENTED_INSTRUCTION`, `CONFIGURED`, `EVENT_OBSERVED`) und konkret beobachtetes Ergebnis (`NO_RECALL`, `TRIGGERED_NOT_USED`, `USED_CORRECTLY`, `FAILED`) separat angegeben werden. Das vollständige Protokoll steht in [Kapitel 20](20_ACTIVATION_LIFECYCLE_AND_HOST_ADAPTERS.md).
