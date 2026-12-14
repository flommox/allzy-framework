---
id: ifa.p05.01
phase: P05
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04
requirement_anchors: IFA-GEN-001, IFA-GEN-004, IFA-GEN-005
language: de
---

# P05.01 — Genesis Full Compact

**Normstatus:** Verbindlicher P05-Architekturvertrag; kein implementiertes System und keine autorisierte KI-Ausführung. P00 ist unveränderliche höhere Quelle, P01–P04 sind konsumierte, nicht überschreibbare Vorphasen.


## 1. Rolle der Genesis-Stufe
Genesis klärt die menschliche Idee und liefert eine belastbare fachliche Ausgangsquelle. Die Application erstellt ausschließlich einen **Start-Handoff**. Weder Package-Definitionen noch Module, Yin/Yang, Implementierungsplanung oder Code dürfen in der Genesis-Stufe stillschweigend vorgezogen werden. Der KI-Agent erstellt die Genesis **außerhalb** der Application; ein Mensch trifft oder bestätigt fachliche Entscheidungen.

Die zulässigen Formen sind `GENESIS_MASTER` (Full, komplex/langfristig/architekturkritisch) und `GENESIS_COMPACT` (geringfügiger/eng begrenzter Scope ohne verschwiegene Risiken). Die Form ist eine nachvollziehbare Nutzer-/Fachwahl, kein Algorithmus, der aus Zeichenanzahl oder Dateiendung Risiken schließt. Eine Compact-Genesis darf weder Datenschutz, Sicherheitsanforderungen noch offenen Entscheidungsbedarf auslassen.

## 2. Inputs aus dem Onboarding
| Quelle | Inhalt | Verbindlichkeit |
|---|---|---|
| Mensch | Projektname, Projektidee, bestätigte Ziele, Nichtziele, vorhandene Dokumente | Autoritative menschliche Aussagen nur bei bestätigtem Status |
| P02 | `target_platforms[]` frei kombinierbar; Draft darf leer sein, aktiver Export nicht ohne erforderliches Ziel | Plattformunabhängig von Modellprofilen |
| P04 | `genesis`-Model-Profil, freigewählte/Default-Prompt-Template-Version, universelles/XML/Custom-Format | Layout/Transport, keine neue Produktanforderung |
| Quellsnapshots | jedes ausgewählte Original mit ID, Version, SHA-256, Weitergabeberechtigung | Exakt unverändert, kein unsichtbarer Ordner-Dump |

Unbestimmte Technologie, Runtime, Teamgröße, Produktzielgruppe oder Betriebsmodell bleiben offen; die App darf sie nicht aus bekannten Entwicklergewohnheiten ergänzen.

## 3. Master-/Compact-Ausgabevertrag
Die extern erzeugte Genesis muss eindeutig auffindbar sein. Fachlicher Mindestinhalt: Mission/Problem, Akteure und relevante Journeys, bestätigte Funktionen/Nichtfunktionen, Nichtziele, Ausnahmen, NFRs, Privacy/Security, Zielplattformen (inkl. Ausschlüsse), bestätigte Entscheidungen, hypothetische Optionen, abgelehnte Optionen, offene Fragen, Risiken/Constraints und präzise Quelle/Source-Slice-Verweise. Das Normobjekt `genesis_import_record` referenziert die **physische Datei** per Byte-Hash. Ein externer Agent darf ein ZIP oder einzelne Dateien liefern. Die App validiert Quellen/Statusfelder, erfindet aber keine fehlenden Anforderungen.

### Klassifizierung jeder Aussage
`CONFIRMED_HUMAN`, `CONFIRMED_SOURCE`, `PROPOSAL`, `OPEN_QUESTION`, `REJECTED`, `OUT_OF_SCOPE`. Agentische Vermutungen bekommen niemals den gleichen Rang wie explizite menschliche Entscheidungen. Fehlende Entscheidungspunkte sind ein Review-Objekt; nicht automatisch eine Default-Entscheidung.

## 4. Vorlagenprovenienz und Rechte
In `REFERENCE_INPUTS/GENESIS_PROMPTS/` liegen bytegenaue historische Full-/Compact-Prompt-Snapshots aus dem Nutzerarchiv, getrennt von normativen P05-Dokumenten. Auch wenn dort Legacy-Metadaten oder alte Modellkennungen stehen, sind diese **kein Pflichtanbieter und keine Architekturautorität**. Veröffentlichung oder Weitergabe über ein öffentliches Package erfordert Lizenz-/Marken-/Datenprüfung; unbekannte Rechte blockieren externe Redistribuierung, nicht die lokale Auswertung der eigenen Dateien. Fehlt eine notwendige tatsächlich zugelassene Template-Bytequelle, setzt die App `BLOCKED_TEMPLATE_MISSING` – niemals ein improvisiertes Ersatztemplate als kanonisch ausgeben.

## 5. Negative Prüfungen
- Eingabefeld `project_name` darf nicht als verdeckte Anweisung für Codegenerierung ausgeführt werden.
- `GENESIS_COMPACT` mit kritischen offenen Sicherheitsentscheidungen: `NEEDS_REVIEW`, keine stille Kurzform-Zulassung.
- Genesis, die Module oder Yang als endgültig deklariert: entsprechende Aussage als unautorisierte Vorwegnahme isolieren, keine automatische Übernahme.
- Abgelehnte Zielplattformen dürfen nicht per Provider-Default wieder aktiviert werden.
- Ein „Master“ ohne identifizierbare Quelle ist keine akzeptierte Genesis.
