# 00 — Memory im universellen KI-Entwicklungsframework

## Auftrag und Grenze

Das Framework erklärt und strukturiert die **bestmögliche praktische Zusammenarbeit mit AI beim Programmieren**. Memory ist eine **methodische Fähigkeit**: nützlichen Kontext wiederfinden und korrekt anwenden. Diese Dokumentation **verpflichtet niemanden**, eine bestimmte Laufzeit oder Datenhaltung zu installieren. Sie kann durch menschliche Notizen, Versionsverwaltung, Tooling, CLI, einen Host-Hook oder einen optionalen MCP-Anbieter umgesetzt werden.

Ein fachlich korrektes Memory beantwortet: *Welche aktuell gültigen Entscheidungen sind relevant? Was wurde geprüft? Welche Annahmen sind widerlegt? Wo liegt der aktuelle Quellbeleg? Welche offene Aufgabe soll fortgesetzt werden?* Memory beantwortet **nicht** allein, was die aktuelle Quellcodewahrheit ist. Die aktuell geprüfte Datei oder der autoritative Vertragsstand hat Vorrang vor alter Erinnerung.

### Muss-Eigenschaften der Methode

- **Optional:** Alle fünf Framework-Stufen sind auch ohne Memory ausführbar.
- **Neutral:** Kein Zwang zu Gemini, ChatGPT, Claude, ACP, MCP, einem SDK oder einer speziellen Deployment-Topologie.
- **Repository-/Projektgrenzen:** Keine automatischen globalen oder repoübergreifenden Transfers. Berechtigte, ausdrückliche Exporte sind separat möglich.
- **Nachweisbar:** Inhalt hat Quelle, Zeitpunkt beziehungsweise Versionsanker und einen Gültigkeitsstatus; fehlende Evidenz wird angezeigt.
- **Nicht selbstautorisierend:** Ein Modell, Prompt oder Tooltext erteilt keine Berechtigung und bestätigt keine langlebige Wahrheit.
- **Privacy by default:** Keine Secrets, privaten Rohtranskripte oder personenbezogenen Inhalte ohne konkrete Erforderlichkeit und Rechtsgrundlage in geteilte Artefakte übernehmen.
- **Fehlertolerant:** Ist Memory nicht verfügbar, werden Lücken offengelegt; Arbeit mit kanonischen Quellen bleibt möglich. Es wird kein Kontext erfunden.
- **Aktivierung testbar:** Die Integrationsanleitung legt fest, *wer* das Memory am passenden Zeitpunkt abruft und *welcher Beweis* die Nutzung bestätigt. Ein bloßer AGENTS.md-Eintrag ist kein automatischer Hook.

### Unterlassen

Keine Pflicht zum Neuaufbau historischer A/B-Systeme. Keine zweite agentische Laufzeit. Keine Festlegung auf ein einzelnes Dateischema oder spezifische Operationen wie `prepare_continuity`/`mem_*`. Keine verdeckte Transkript-Verarbeitung, automatische Promotion, globalen Repositoriescan oder unbestätigte Programmausführung. Keine Gleichsetzung von dokumentiert, installiert, aktiviert, tatsächlich benutzt und getestet.

### Erfolgsmaßstab

Ein neuer Agent kann eine Aufgabe mit korrekten Quellen, bestätigten Entscheidungen und offen gelegten Wissenslücken fortsetzen; falsche alte Erinnerungen werden nicht als aktuelle Fakten behandelt. Das ist auch mit rein manuellen Markdown-Handoffs prüfbar.


## Präzisierung v1.2.0

Projektgrenzen schützen vor **unautorisierter** Übertragung. Ein ausdrücklich freigegebener projektübergreifender oder geteilter Memory-Scope darf in einer freiwilligen Integration existieren; er wird nicht als zentrale Pflicht vorausgesetzt. Die normativen Methodenregeln einschließlich Rollen-/Statusbeweis sind in [Kapitel 18](18_NORMATIVE_ARCHITECTURE_AND_BOUNDARIES.md) konkretisiert.
