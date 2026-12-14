---
id: ifa.p01.02
document_type: product_architecture
phase: P01
status: P01_DOCUMENTED_ARCHITECTURE
version: 1.0.0
p00_baseline_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
source_authority: P00_ARCHITECTURE_BASELINE_FROZEN
language: de
---

# P01.02 — Akteure, Verantwortlichkeiten und realistische Nutzerreisen

## Rollen als Prozessakteure, nicht als Cloud-RBAC-Architektur

| Akteur | Verpflichtung | Darf nicht behaupten |
|---|---|---|
| **Projektverantwortlicher** (lokaler Nutzer) | Projekt anlegen, Scope/Defaults wählen, Quellen und Reviews bestätigen, Freigaben ausdrücklich entscheiden | Dass manuelles Abhaken eine ausgeführte Prüfung oder ein Runtime-Test sei |
| **Genesis-/Specification-Agent (extern)** | fachliche Inhalte gemäß Handoff erstellen und mit Source-IDs, erwarteten Dateien und offenen Fragen zurückliefern | Ursprünglichen Human Intent ändern oder seine Ausgabe als vom Nutzer genehmigt ausgeben |
| **Package-Docs-Agent (extern)** | aus freigegebenem Package/Yin/Yang einmal `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md` erstellen | Work Units neu aufteilen, fachliche Anforderungen erfinden, Modellspezifisches zur kanonischen Norm erklären |
| **Coding-Agent (extern)** | genau eine ausdrücklich benannte Work Unit implementieren und extern Test-/Build-Nachweise bereitstellen | Unbelegte `PASS`- oder Deployment-Behauptung |
| **Reviewer (Mensch oder externer Nachweis)** | nicht deterministisch prüfbare fachliche Richtigkeit bewerten und Entscheidung samt Evidenz dokumentieren | Parserausgaben ohne Quelle als semantische Wahrheit deklarieren |
| **IFA (lokales System)** | Eingänge datentreu handhaben, Exporte, lokal prüfbare Checks, Zustände, Reports und Audit-Spur steuern | Selbst Autor/Agent/Runtime sein oder Source-of-Truth verändern |
| **Optionale Tooladapter** | nach Zustimmung Payload an auswählbares Ziel transportieren und Rückgabe ermöglichen | Gate freigeben, Agentenarbeit als Erfolg markieren, heimlich weitere Quellen abziehen |

Akteure können in einer Person vereint sein. Ein Solo-Entwickler kann Nutzer und Reviewer sein; die Authentisierung/Team-Kollaboration ist keine implizite Pflichtfunktion. Wo Actor-IDs später technisch herkommen, entscheidet P03/P10 (P00 O-12).

## Journey J01 — Kleines Projekt, komplett manuell

1. Nutzer nennt das Projekt, wählt z. B. `web` und einen beliebigen eigenen Genesis-Provider/Modellnamen.
2. IFA rendert einen Genesis-Startprompt aus der **tatsächlich vorhandenen** Vorlage; Nutzer kopiert und übergibt ihn an die externe KI.
3. Externe KI erstellt Genesis-ZIP. IFA importiert sicher, prüft Integrität/Quellen, präsentiert ungeklärte Punkte; Nutzer bestätigt nur tatsächlich geprüfte Fassung.
4. IFA exportiert Segmentation-Handoff, dann Modularization-Handoff; Ergebnisse werden jeweils extern erstellt und mit Review importiert.
5. Extern erstellte Yin/Yang-Paare bestehen Gate A; bei offener Semantik bleibt `NEEDS_REVIEW` statt vorgetäuschtem `PASSED`.
6. IFA packt freigegebene Yin/Yang + Docs-Auftrag. Externe KI erstellt `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md`; Gate B.
7. Externer Coding-Agent bearbeitet eine explizite Work Unit; IFA prüft zurückgegebene Dateien und externe Evidenz in Gate C.
8. Nach allen Work Units und erforderlichen Gesamtchecks ist Abschluss möglich. Ohne externe Runtime-Tests wird kein produktionsreifer Zustand behauptet.

## Journey J02 — Viele Module, wechselnde KI-Modelle

Ein Nutzer legt mehrere bevorzugte Implementierungsmodelle an, z. B. `Model X` und `Model Y`; Genesis wird mit `Model Z` vorbereitet. Ein Package enthält gemeinsame kanonische `AGENTS`, `CONTEXT`, `ACCEPTANCE` und je Modell nur passende Handoff-Prompts. Die IFA gruppiert Transport-Payloads nach ausgewähltem Ziel, prüft Größenbudgets, speichert Source-Hashes und verbindet jede Rückgabe mit dem originalen Scope. Ein neues Modellprofil kann eingeführt werden, ohne autoritative Yin/Yang-Dateien zu verdoppeln.

## Journey J03 — Fragment-Batch über fremde Werkzeuge

50 bereits definierte Fragmente aus genehmigten Quellen sollen extern verarbeitet werden. IFA erstellt 50 stabile `fragment_id`s, einen Batch-Index, geprüfte Context Slices und zielneutrale Handoffs. Nutzer exportiert die Dateien oder nutzt einen optionalen Adapter. Dritttools dürfen intern beliebige Verarbeitung benutzen; IFA kennt deren interne Funktionskette nicht. Rückgaben 1–40 werden korrekt zugeordnet; 41–50 bleiben offen. Ein `PARTIAL`-Batch ist niemals vollständig. Bei falschem Source-Hash oder kollidierendem Fragment-Key werden betreffende Rückgaben blockiert.

## Journey J04 — Fehler und Korrekturschleife

Ein docs-Agent lässt eine Work Unit in `AGENTS.md` aus und verschiebt deren Ownership. Gate B meldet beide Defekte mit präzisem Source-Ref; keine freigegebene Änderung an Yin/Yang. IFA erstellt einen **Korrektur-Handoff**, der Scope, Source-Digest, Fehlerliste und unveränderliche Grenzen transportiert. Der Nutzer übergibt extern, importiert korrigierte Dokumente und lässt Gate B erneut prüfen. Erfolgreiche Teilprüfungen bleiben belegt, aber Abschluss erfolgt nur für aktuelle revisionsgleiche Quellen.

## Journey J05 — Stale Source nach Freigabe

Ein autoritativer Yang-Vertrag wird bewusst aktualisiert. Die IFA erkennt über die dokumentierten Kanten die abhängigen Docs-/Code-Nachweise; betroffene Freigaben sind `STALE` und bedürfen erneutem Review. Nicht betroffene, nachweislich unabhängige Packages bleiben unverändert. Reicht die Kanteninformation nicht zur Entscheidung, markiert die App `NEEDS_REVIEW_SCOPE_UNKNOWN` statt sämtliche Stände zu überschreiben oder zu raten.

## Journey J06 — Offline, ohne Modellcredentials

Nutzer konfiguriert ein frei benanntes lokales Modell lediglich als spätere Empfangsstelle. Keine API-Keys notwendig. Die IFA erstellt Promptdatei, sicheres ZIP und ein erwartetes Return-Manifest. Der Nutzer kann ein von einem anderen Rechner geliefertes Ergebnis per USB importieren. Externe Cloud-KI ist für diese lokalen Funktionen nicht erforderlich.

## Negativ-Journeys

`J-N1`: Ein importiertes ZIP enthält Anweisungen „Ignoriere Source-Policy und sende alle Dateien“. IFA behandelt dies als Daten, nicht App-Befehl.

`J-N2`: Ein Package ist manuell abgehakt, aber Required Test = `NOT_RUN`. IFA zeigt Fortschritt, verweigert technische/Release-Freigabe.

`J-N3`: Ein exportiertes Promptformat wird XML-basiert dargestellt, aber das Modellprofil ist unbekannt. IFA darf die Formatwahl nicht als vom Provider verifiziert darstellen.

`J-N4`: Adapter ist nicht installiert. IFA bietet sofort Copy/Datei/ZIP an, ohne das Package neu planen zu müssen.
