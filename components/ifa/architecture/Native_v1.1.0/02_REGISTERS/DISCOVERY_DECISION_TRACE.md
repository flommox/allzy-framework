# Discovery-zu-Architektur-Abgleich — sichtbare Nutzerentscheidungen

**Quelle:** der im aktuellen Gespräch sichtbare Prozess vom gezielten Handoff-Paket bis zum ausdrücklichen Auftrag zur vollständigen Abschlusskorrektur. Das ist eine nachprüfbare Strukturierung der hier sichtbaren Aussagen, **kein** fiktiv signierter Transkript-Export. Die 40 kanonischen Decisions bleiben separat und werden nicht durch diese Zusammenfassung ersetzt.

| Nr. | Entscheidung aus dem Gespräch | Verbindlicher Dokumentationsanker |
|---|---|---|
| 01 | Framework und App unabhängig von benutzereigenen Plattformen und proprietären Tools | P00/P01 Unabhängigkeit, Negativscope |
| 02 | Keine kommerzielle Architektur, keine fremden Domains oder Service-Pflichten | P00/P01 |
| 03 | Anwendung ist eigenständige, optionale Bedien- und Kontrolloberfläche, nicht das Framework selbst | P01 |
| 04 | Keine große zweite IDE, kein Doppelbau vorhandener Utilities | P01 |
| 05 | Praktischer Nutzen liegt in Package- und Conformance-Pipeline | P01/P05–P09 |
| 06 | Genesis-Prompt als erster Schritt; Genesis wird außerhalb der IFA erarbeitet | P02/P04/P05 |
| 07 | Fertige Genesis-ZIP oder Dateien werden importiert | P05 |
| 08 | Segmentierung, Modularisierung und Package-Plan entstehen über externe Agenten | P05 |
| 09 | Yin/Yang werden extern erstellt und gegen Genesis/Scope geprüft | P06 Gate A |
| 10 | Implementierungsdokumente entstehen extern, nicht durch die App | P07 Gate B |
| 11 | Kanonische Docs heißen AGENTS.md, CONTEXT.md und ACCEPTANCE.md | P07 |
| 12 | Freigegebene Yin/Yang werden mit Docs-Erstellungsauftrag als Handoff verpackt | P07 |
| 13 | Ein Coding-Handoff adressiert eine konkret benannte Work Unit | P07/P09 |
| 14 | Code entsteht extern und wird zurückgegeben | P09 |
| 15 | Spec-to-Code-Konformität, Evidence und Package-Abschluss sind eigene Prüfungen | P09 Gate C |
| 16 | Manueller Copy-/Datei-/ZIP-Modus reicht als vollständiger Default | P02/P08 |
| 17 | Manuelles Abhaken dient dem Fortschritt und ersetzt keine technische Abnahme | P02/P03/P10 |
| 18 | Projekt-Onboarding mit freiem Namen und frühen Model-/Prompt-Vorgaben | P02/P04 |
| 19 | Zielplattformen werden mehrfach gewählt, getrennt von Modellanbietern | P02/P04 |
| 20 | Freie, auch eigene/lokale Provider und Model-IDs mit konfigurierbaren Defaults | P04 |
| 21 | Unterschiedliche Modelle je Phase und mehrere Coding-Zielmodelle | P04/P07 |
| 22 | Modellangepasste Promptdarstellungen, u.a. XML; canonical Docs modellneutral | P04/P07 |
| 23 | Prompt Library, Custom-Vorlagen und frei auswählbare Modelle | P04 |
| 24 | Modellbezogene Handoff-Files plus neutraler Index/README statt fachlicher Mehrfachwahrheit | P07 |
| 25 | Optionale externe Tool-/Batch-/Fragmentverarbeitung | P08 |
| 26 | Rückimport mit hashgebundener Zuordnung und Korrektur-Handoffs | P06–P09 |
| 27 | Keine eigene KI-Ausführung, kein Programmcode-/Testcode-Start durch IFA | P01/P08/P09/P10 |
| 28 | Ausführlicher Dokumentationszyklus P00–P10 mit unabhängigen Quellprüfungen | Alle Phasen |
| 29 | Alle belastbaren Dokumentationsblocker sollen aktiv behoben werden | P02-Patch, P10-IDs, Interface-Patches, neues Freeze-Dokument |
| 30 | Kein falsches 100%-PASS für nicht existierende Runtime/unklare Rechte | P10 Governance und Nachweisgrenzen |

## Vollständigkeitsgrenze

Diese Liste bindet die im vorliegenden Gespräch tatsächlich sichtbaren Produktentscheidungen an die Korrekturfassung. Sie behauptet nicht, externe historische Konversationen oder unsichtbare Quellen vollständig reproduzieren zu können. Sämtliche normativen Produktanforderungen sind über das vollständige P00-132er-Register abzudecken, nicht über die Anzahl der Zeilen dieses Discovery-Registers.
