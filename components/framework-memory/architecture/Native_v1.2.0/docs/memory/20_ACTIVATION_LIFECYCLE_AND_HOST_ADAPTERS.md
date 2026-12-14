# 20 — Tatsächliche Aktivierung, Lebenszyklus und Host-Realität

## 20.1 Problem

Ein korrektes Markdown, eine AGENTS-Regel, eine CLI oder ein registriertes MCP-Tool ist **kein Nachweis**, dass ein Modell es zu Beginn der richtigen Aufgabe abruft. Host-Lifecycle, Toolfreigabe, Policy, Kontextbudget und Modellverhalten müssen getrennt untersucht werden. Der Weg eines Nutzers, der Gemini, Claude, ChatGPT, lokale Modelle oder ausschließlich ein Terminal verwendet, darf nicht von einer einzigen Anbieterintegration abhängen.

## 20.2 Zwei getrennte Statusachsen statt vermischter Labels

**Bereitstellung (Integrationslage):** `UNAVAILABLE` → `DOCUMENTED_INSTRUCTION` → `CONFIGURED` → `HOST_TRIGGER_SUPPORTED` → `EVENT_OBSERVED`. Eine manuelle Übergabe ist `MANUAL_HANDOFF`, ein paralleler Nutzungsweg, kein technischer Hook.

**Ergebnis der konkreten Sitzung:** `NOT_TESTED`, `NO_RECALL`, `TRIGGERED_NOT_USED`, `USED_CORRECTLY`, `USED_INCORRECTLY`, `DENIED_AS_EXPECTED`, `FAILED`. Belege: Testinput, Host-Version, Konfiguration, Triggerbeobachtung, autorisierter Recall, korrekte Antwort und Negativtest. **Ein A4/`VERIFIED_USED`-Claim verlangt das Ergebnis `USED_CORRECTLY` und passende Logs/Artefakte.**

Beispiele: `CONFIGURED + NO_RECALL` ist kein Erfolg. `DOCUMENTED_INSTRUCTION + USED_CORRECTLY` zeigt korrektes Verhalten in einem Versuch, aber noch keinen technischen Autotrigger. `MANUAL_HANDOFF + USED_CORRECTLY` ist vollständig legitim, jedoch nicht automatisch. `HOST_TRIGGER_SUPPORTED + TRIGGERED_NOT_USED` ist ein Fehlschlag der tatsächlichen Nutzung.

Die historischen A0–A4-Stufen werden als Kurzform beibehalten, aber nicht als Ersatz dieser zwei Achsen genutzt.

## 20.3 Lebenszyklusbeispiel mit beweisbaren Grenzen

| Ereignis | Beabsichtigter Memory-Nutzen | Wer löst aus? | Positiver Nachweis | Negativfall |
|---|---|---|---|---|
| Neue Aufgabe | frühere relevante Entscheidung finden | Mensch, Host-Hook oder nachgewiesener Toolaufruf | Entscheidung samt gültiger Quelle genutzt | kein Hook, fehlende Berechtigung |
| Stufenwechsel | aktuelles Ziel/Scope und relevante Risiken übernehmen | menschlicher Handoff oder Host | begrenztes, konsistentes Paket | falscher Stand aus alter Session |
| Vor risikoreicher Änderung | Source-Hashes und Konflikte erneut prüfen | Editor/Agentprozess, sofern verfügbar | aktuelle Datei gelesen, Versionscheck | Memory wird blind als Wahrheit benutzt |
| Nach echten Tests | geprüfte Lektion als Kandidat | Nutzer/Agent | Log referenziert, Kandidat unbestätigt | Fehler als Erfolg gespeichert |
| Modellwechsel | rehydrierbarer Handoff | Nutzer/Host | Modell setzt mit geprüften Quellen fort | alte Ereignisse unautorisiert übertragen |
| End-of-task | realen Stand und offenen Blocker übergeben | Nutzer/Host | Abschluss enthält `NOT_RUN` für fehlende Tests | erfundene CI-Ergebnisse |

## 20.4 Hostunabhängige Aktivierungsprüfung

1. Erstelle ein **synthetisches** Testprojekt mit einer bestätigten nichttrivialen Entscheidung und einem bewusst veralteten Dokument.
2. Nimm eine neue, vom alten Chat getrennte Sitzung. Dokumentiere Host, Version, tatsächliche verfügbare Tools und genehmigte Scopes.
3. Stelle eine Aufgabe, deren korrekte Antwort ohne Recall nicht eindeutig ist. Erlaube den relevanten Memory-Pfad oder übergib bewusst manuell.
4. Erfasse, **ob** überhaupt abgerufen wurde: Trace/Toollog/Handoff-Einfügung; fehlendes Toollog ist `NOT_VERIFIED`, nicht automatisch `FAILED`, sofern der Host keine Einsicht bietet.
5. Prüfe Antwort auf konkrete korrekte Entscheidung, Quellenanker und Stale-Behandlung.
6. Wiederhole mit deaktiviertem Recall, fremdem Projekt, widerrufener Berechtigung und irreführender Erinnerung. Erwartung: kein Datenleck und ehrlicher Fallback.
7. Melde Integrationsstatus und Sitzungsergebnis **getrennt**, einschließlich unbekannter Evidenz.

## 20.5 Regeln für Gemini-/Antigravity-Beispiele

Es wird **kein** konkreter Gemini-/Antigravity-Hook, keine Konfigurations-API und kein universeller automatischer Trigger behauptet, solange die aktuelle Version nicht selbst geprüft wurde. Die berichtete Erfahrung, dass eine ältere lokale Lösung nicht von Gemini verwendet wurde, ist ein **Problemhinweis**, kein allgemeiner Beweis für alle Gemini-Versionen. Behandlungsweg: Hostversion dokumentieren, Hookfähigkeit prüfen, positiven/negativen Test durchführen, ggf. manueller Handoff. Dasselbe gilt für andere Agentenprodukte.

## 20.6 Ausfall- und Wiederanlaufregeln

| Fehler | Konsequenz für Memory | Konsequenz für Framework |
|---|---|---|
| Memory nicht verfügbar | `NO_RECALL`; keine angenommene Historie | aktuelle Dateien/Anforderungen benutzen |
| Berechtigung fehlt | Zugriff verweigern; keine Existenzangabe über fremden Datensatz | nicht-privilegierte Arbeit fortsetzen |
| Host ignoriert Regel | `CONFIGURED + NO_RECALL` | klarer Handoff oder menschlicher Abruf |
| Index/Cache stale | markierter Quellzustand | Re-read des kanonischen Belegs |
| Kontextbudget erschöpft | Auslassungen und Nachladepunkte sichtbar | kritische Quellen priorisieren, nicht erfinden |
| Tools liefern Prompt-Injection | Daten/Instruktion trennen | Policy bleibt unverändert |
| Modellwechsel | neues Paket nach echter Rechteprüfung | Aufgabenstand bleibt nachvollziehbar |

Eine neue Hostintegration wird als *Beispieladapter* dokumentiert; sie darf die Kernmethodik nicht in eine Host-spezifische Produktarchitektur verwandeln.
