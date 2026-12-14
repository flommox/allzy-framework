---
id: ifa.p07.03
phase: P07
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06
requirement_anchors: [IFA-DOC-001, IFA-DOC-002, IFA-DOC-003, IFA-DOC-004]
language: de
---

# P07.03 — DOCS_TASK_HANDOFF_AND_TRANSPORT

**Geltungsbereich:** Verbindlicher Architektur- und Übergabevertrag. Keine tatsächliche IFA-Implementierung, KI-Inferenz, Codeausführung oder erfolgreiche produktive Dokumentenabnahme wird behauptet. Bei Widerspruch haben P00 und die jeweils zuständigen P01–P06-Verträge Vorrang; eine neue normative Produktentscheidung darf P07 nicht stillschweigend setzen.

## Task-Typ
`IMPLEMENTATION_DOCS_CREATION` ist ein **externer** KI-Auftrag, kein Befehl an die IFA, dokumentarische Inhalte zu erzeugen. Der deterministische Packager erstellt `P07_DOCS_TASK.json`, Quellen-/Template-Inventar, `HANDOFF_INDEX.md`, einen providerneutralen Auftragstext und optional providerformatierte Copy-Prompts nach P04. Der Package-Inhalt wird dem externen Agenten manuell oder später über P08 übergeben. Der Export darf nicht als Zustellbestätigung verbucht werden.

## Paketinhalt
| Pfad / logische Rolle | Regel |
|---|---|
| `manifest/P07_DOCS_TASK.json` | Package-ID, Work-Unit-IDs, Plan-/Spec-Revisionen, Ziel-Output, Profile, Hashes, Vorbedingungen |
| `sources/` | genehmigte Yin/Yang-Bytes, ausgewählte Source-/Acceptance-Slices, nachweisbare Quellmanifest-Referenzen |
| `instructions/CREATE_IMPLEMENTATION_DOCS.md` | Anweisung, exakt die drei fachlichen Kanon-Dateien aus Quellen zu erstellen; keine Codeschreibung |
| `prompts/` | optionale modellspezifische Instruktionsvarianten, aber niemals neue Produktverträge |
| `HANDOFF_INDEX.md` | Auswahl des passenden Prompts/Transports, Rückgabeformat, Schritte, Blocker und Quellenliste |
| `manifest/CHECKSUMS.json` | Pfad/Size/SHA256 der tatsächlich transportierten Bytes, Versionen und zulässige Artefakttypen |

## Externe Ausgabe
Die externe KI liefert logisch **genau** `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md` in dieser Reihenfolge. Formatwahl: separate UTF-8-Dateien oder ein einziges Markdown-Bundle mit drei wohlgeformten `## FILE:`-Abschnitten. Das Bundle enthält niemals eine vierte fachliche Datei. Äußere JSON-Indizes, Return-Manifeste oder Auditberichte sind Transport-/Prüfartefakte, keine vierte kanonische Nutzlast. Mehrere Packages dürfen in einem Batch transportiert, aber nie versehentlich in einen gemeinsamen fachlichen Dokumentensatz gemischt werden.

## Inhaltliche Aufgabenstellung
Der Agent soll ein stabil eingefrorenes Ausführungsmanifest, den minimal vollständigen kanonischen Kontext und eine ausschließlich quellgebundene Definition of Done ausarbeiten. Alle P05-Work Units vollständig erhalten. Source-Manifeste und nicht auflösbare Quellen ausweisen. Sprachwahl für fachliche Inhalte folgt freigegebenem Projektvertrag, nicht einem zufälligen Modellprofil. Bei fehlendem Human/Product Intent `UNRESOLVED`, nicht `ASSUMED`.

## Unabhängige Promptvarianten
P04 rendert nur die **Instruktionshülle**: generischer Markdown-Block, XML, eigene DSL oder benutzerdefiniertes Profil. Die Input-Slice-Bytes werden unverändert mit Hash an die Hülle gebunden. Zielprofile können mehrere benannte Modelle umfassen; `HANDOFF_INDEX.md` sagt klar, welchen Prompt man für welches Profil kopiert. Alle Promptvarianten referenzieren dieselben fachlichen Quellen und die identische Expected-Output-Struktur.

## Größen- und Fehlerfälle
Wenn die Inputmenge Kontextgrenzen übersteigt, wird nicht still gekürzt. Die App bietet eine nachvollziehbare, durch Quellen-/Work-Unit-Grenzen gerechtfertigte Teilübergabe an oder markiert `BLOCKED_PROFILE_OR_SIZE`. Teilrückgaben sind Kandidaten, nie finaler vollständiger Package-Approval. Fehlender, unlizenzierter oder veralteter Input verhindert `READY`.
