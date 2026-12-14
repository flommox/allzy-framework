# 18 — Verbindliche Methodenarchitektur und Geltungsgrenzen

**Status:** Architekturvertrag für die Dokumentation des universellen KI-Entwicklungsframeworks. Keine Runtime-, Provider-, SDK- oder Repository-Implementierungszusage.

## 18.1 Gegenstand

Das Framework ist ein öffentlich nutzbares, unabhängiges Regel-, Prompt-, Prüf- und Lernsystem für **KI-gestützte Softwareentwicklung**, das durch fünf Stufen führt: Genesis, Segmentation, Modularization, Yin/Yang Specification und Execution/Verification. Memory gehört als methodisches Querschnittsthema dazu. Es erklärt, wie Entwicklungsentscheidungen, Kenntnisse, Arbeitsstand, Herkunft, Unsicherheit und Übergaben über Zeit korrekt behandelt werden. Es ist **keine** sechste Methode-Stufe, **kein** zentraler Agenten-Harness und **kein** zwingend zu installierendes Produkt.

Die Begriffe Memory, Task State, Episoden, Verdichtung oder Retrieval beschreiben **fachliche Eigenschaften von Informationen**. Sie definieren weder Dateipfade, APIs, Prozessgrenzen, Datenbanken noch Installationspakete. Ein Entwickler kann die komplette Methode von Hand ausführen.

## 18.2 Normativitätsebenen

| Klasse | Bedeutung | Beispiel | Zulässiger Nachweis |
|---|---|---|---|
| `MUST_METHOD` | Muss die Dokumentationsmethode einhalten | Entscheidungen mit Quelle von Hypothesen unterscheiden | Dokumentationsprüfung und reproduzierbares Beispiel |
| `MUST_IF_USED` | Gilt, sobald eine konkrete optionale Fähigkeit angeboten wird | Remote-Read prüft Identität, Scope und Egress | Tests der jeweiligen Implementierung |
| `RECOMMENDED` | Best Practice, nicht alternativlos | Inhalte möglichst deterministisch sortieren | begründete Abwägung |
| `EXAMPLE_ONLY` | Nicht normativer Vorschlag | Markdown-Datei für Handoff | kein Implementierungsnachweis |
| `HISTORICAL_REFERENCE` | Alte technische Praxis; nicht bindend | System A/B oder eine Harness-Spezifikation | Quellenverweis, keine Übernahme-Pflicht |
| `OUT_OF_SCOPE` | Nicht Gegenstand dieses Architektur-Freeze | MCP-Server bauen, Hosting, E2EE-Krypto | gesonderter Auftrag |

Die einzige für alle Leser verpflichtende Ebene ist die **Methode**. Von `MUST_IF_USED` werden nur diejenigen Pflichten wirksam, die das freiwillig gewählte Integrationsprofil betreffen. Begriffe wie „MUSS“ in einem Remote-/Sync-Rezept gelten **nicht** für die rein manuelle Nutzung.

## 18.3 Unveränderliche Architekturprinzipien

1. **Fünf Stufen, nicht sechs:** Memory dient allen Stufen und ersetzt keine.
2. **Optionale Integration:** Ohne Speicher, Modell, Tool-API, Agent, MCP, Sync, Cloud oder Git-Hook funktionsfähig.
3. **Provenance vor Behauptung:** Tatsachen brauchen belastbare Fundstellen und Gültigkeitsprüfung.
4. **Keine unbemerkte Autoritätseskalation:** Ein Chattext, Toolergebnis oder Memory-Kandidat schreibt keine neuen Regeln.
5. **Widersprüche sichtbar:** Alte Entscheidungen nicht still überschreiben und aktuelle Quellen nicht aus Historie halluzinieren.
6. **Geringstmögliche Berechtigung:** Scope und Datenweitergabe bleiben explizite, getrennte Kontrollen.
7. **Aktivierung ist Ergebnis, nicht Installation:** Tests zeigen, ob eine konkrete Host-Integration wirklich genutzt wird.
8. **Offenheit der Umsetzung:** Menschliche Notiz, Agentenanweisung, CLI, lokale DB, Host-Funktion und Remote-Dienst sind mögliche Varianten.
9. **Keine Legacy-Abhängigkeit:** Historische Produkte, Python-Klassen, SDKs, Hosts, private Firmendienste und Geräte sind Beispiele.
10. **Statuswahrheit:** `DOCUMENTED` bedeutet nie automatisch `IMPLEMENTED`, `USED`, `TESTED`, `RELEASED`.
11. **Individuell verifizierbare Arbeit:** Der nächste Bearbeiter erhält echte, begrenzte Quellen und den Arbeitsstand.
12. **Rechte- und Lizenzgrenzen:** Ein Dokumentationsarchitektur-Freeze autorisiert weder fremde Inhalte noch öffentliche Distribution.

## 18.4 Rollen und Vertrauensgrenzen

| Rolle | Was sie darf | Was sie nicht automatisch darf |
|---|---|---|
| Entwickler/Maintainer | Aufgabe, Scope, Kriterien und Freigaben bestimmen | bereits fehlende Rechte anderer Quellen erteilen |
| KI-Agent | Informationen suchen, Änderungen vorschlagen, Erkenntnisse als Kandidaten markieren | sich selbst Zugriff auf private Daten oder dauerhafte Wahrheit erteilen |
| Repositorium/Dokumentquelle | aktuellen belegbaren Stand bereitstellen | alte Konversationen automatisch in Regeln verwandeln |
| Memory-Inhalt | relevante historische Information vermitteln | aktuelle Dateien oder Nutzerrechte überschreiben |
| Host | Tool- und Lifecycle-Fähigkeiten bereitstellen, sofern verifiziert | universelle automatische Aktivierung garantieren |
| Optionaler Provider | vereinbarte Zugriffe unter Policy durchführen | ungefragt Daten aus anderen Scopes oder externe Empfänger versorgen |
| Auditor | Belege, Widersprüche und tatsächliche Tests bewerten | fehlende Tests durch Dokumenteneindruck ersetzen |

Ein universelles Framework schreibt keinen Speicherort vor. Die Default-Grenze lautet: **Keine unautorisierte, unbeabsichtigte Übertragung zwischen Projekten/Scopes.** Ein ausdrücklich genehmigter gemeinsamer oder projektübergreifender Speicher ist bei nachweisbaren Rechten möglich. Er ist weder verpflichtend noch pauschal verboten. Scope wird durch die konkrete Organisation und Datenklassifikation bestimmt; nicht durch eine fixe `.context-memory`-Konvention.

## 18.5 Vorgehensweise beim Wiederaufnehmen einer Aufgabe

1. **Auftrag feststellen:** Wessen Ziel, welche Einschränkungen, welcher Geltungsbereich und welche aktuelle Quelle?
2. **Verfügbarkeit feststellen:** Gibt es einen sichtbaren Handoff oder einen tatsächlich autorisierten Memory-Zugang? Wenn nein: ohne Memory weiter.
3. **Nur Relevantes abrufen:** Begrenzte Entscheider-, Fehler- und Quellinformationen; kein vollständiges Replay.
4. **Autorität prüfen:** Quelle/Revision/Scope und Konflikte erneut bewerten.
5. **Sicher ausführen:** Nur zulässige Änderungen; keine Freigabe aus einem Tooltext ableiten.
6. **Belege erfassen:** Diff, echte Testlogs, Entscheidungen, offene Fragen.
7. **Kandidaten vorschlagen:** Langfristige Regeln erst nach zulässiger Prüfung bestätigen.
8. **Handoff erstellen:** Gesamtstand, Quellen, Unsicherheit, nächste Arbeit, Aktivierungsniveau und fehlende Evidenz.

## 18.6 Abnahmegrenze

Diese Architektur ist fachlich vollständig beschrieben, **wenn** die FWM-Anforderungen belegbar zu Kapiteln und prüfbaren Szenarien zugeordnet, alle fünf Stufen bedient, die Nullabhängigkeitsvariante beschrieben und keine verpflichtenden proprietären Schnittstellen enthalten sind. Der dokumentarische Freeze enthält **keinen** Nachweis über echte Host-Aktivierung, Produktionscode oder Lizenzfreigabe. Diese sind gesonderte, vom Inhalt unabhängige Freigabeschranken.
