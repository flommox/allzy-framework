---
id: ifa.p01.06
document_type: product_architecture
phase: P01
status: P01_DOCUMENTED_ARCHITECTURE
version: 1.0.0
p00_baseline_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
source_authority: P00_ARCHITECTURE_BASELINE_FROZEN
language: de
---

# P01.06 — Framework-Methodik versus Application-Verantwortung

## Methodik ist normative Autorität, nicht UI-Implementierung

`GENESIS → SEGMENTATION → MODULARIZATION → SPECIFICATION [YIN/YANG] → EXECUTION` bleibt unverändert. Alle App-Gates und Handovers sind **um diese Methodik herum** angeordnet. P01 darf keine zusätzliche „sechste Framework-Phase“ erfinden, Yin und Yang neu definieren oder die Grenze zwischen Human Intent und technischem Contract auflösen.

| Framework-Stufe | Autoritative Ergebnisse | Externer fachlicher Autor | Die IFA darf | Die IFA darf nicht |
|---|---|---|---|---|
| Genesis | Master/Compact, offene Punkte, Quellreferenzen | Mensch + externer KI-Agent | neutralen Startprompt bereitstellen, Ergebnis prüfen/importieren | Genesis selbst erstellen oder bereits finale Modularchitektur behaupten |
| Segmentation | Topics/Blocks, stabile Quellenbezüge | externer Agent, Mensch bestätigt | Handoff vorbereiten, Bezug/Abdeckung kontrollieren | Blockbedeutungen kreativ ergänzen |
| Modularization | Module, Submodule, semantische Owner, Dependency-/Packageplan | externer Agent, menschlicher Approval | Plan verifizieren, Version/Hash einfrieren, Handoffs materialisieren | Ownership oder Work-Unit-Scope erfinden/verschieben |
| Specification | Yin/Yang nach gültiger Templatefamilie, Scope-/Language-Regeln | externer Agent, ggf. separater Reviewer | source-bound Templates bereitstellen, Pairs/Links/Gate A prüfen | Yin/Yang schreiben, fehlende Verträge autonom füllen |
| Execution | AGENTS/CONTEXT/ACCEPTANCE, Work-Unit-Code, Testnachweise | externe Docs-/Coding-Agenten | Docs-Handoffs, Gate B, Coding-Handoffs, Gate C, Package- und Projektfortschritt | Agenten oder Builds/Tests selbst ausführen |

## Autorität und Quellhierarchie

1. Aktuelle ausdrücklich bestätigte menschliche Produktentscheidungen.
2. Echte, passende Framework-Methoden und Templateinhalte, wenn vorhanden/sha-verifiziert.
3. Genehmigte, source-bound Projekt-Genesis als Fachquelle für das Nutzerprojekt.
4. Extern erzeugte und menschlich genehmigte Modulpläne, Yin/Yang und Docs als **abgeleitete, versionierte** Ausführungsvorgaben innerhalb ihres Scopes.
5. Implementierungs-/Testartefakte als Ergebnis/Evidenz, nicht als Neu-Definition von Human Intent.

Ein XML-Prompt, ein ZIP, eine AGENTS-Datei oder ein KI-Ergebnis besitzt **keine automatische Produktautorität** allein durch Form, Dateiname oder Modellherkunft. Autorität wird an Quelle, Scope, genehmigte Revision und geltende Framework-Regeln gebunden.

## Trennung Theorie und ausführbare Utilities

Das Framework spezifiziert die fünf Stufen, Vorlagen und Prüfmaßstäbe. Einzelne ausführbare Utilities können ZIP, Hash, Manifest, Diff, Schema-/Graphprüfung bereitstellen. Die Application orchestriert diese Fähigkeiten in einer Produkt-UI und verantwortet ihre Einbettung und Statussemantik. P01 verlangt **nicht**, dass ein bestimmtes Framework-Utility, eine Bibliothek, ein Datenbanksystem oder ein externer Agent auf dem Gerät existiert; konkrete technische Owner-/Dependencywahl folgt P03–P10.

## Gate-Zuordnung

- **Vor Gate A:** Segmentierung und genehmigter Modul-/Packageplan existieren. Yin/Yang werden extern erstellt. Gate A prüft Genesis→Yin, Yin→Yang, Scope/Trace/Format und semantische Offenheit.
- **Vor Gate B:** nur freigegebene, aktuelle Yin/Yang und genehmigte Work Units. Externer Docs-Agent erstellt **einmal** `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md` für das Package. Gate B prüft Vertragsabdeckung und gegenseitige Konsistenz.
- **Vor Gate C:** Gate B bestanden, konkrete Work Unit explizit ausgewählt. Externer Coding-Agent schreibt Code und liefert Nachweise. Gate C prüft statische Nachweise/zugeordnete externe Tests.
- **Nach Gate C:** Work-Unit-Erfolg ≠ Package-Abschluss ≠ Projekt-/Release-Gesamtabnahme. Paket- und Gesamtgates folgen evidenzgebunden.

## Beweiskraft

App-Prüfungen sind begrenzt: Syntax, Referenzen, Hashes, deterministische Vollständigkeit, Konfliktsignale und vorhandene Evidenz. Fachliche Richtigkeit/Produktqualität sind nicht durch Markdown-Parsing beweisbar. Wo die App keine Autorität oder Prüfmethode besitzt, ist das korrekte Ergebnis `NEEDS_REVIEW`, `NOT_CHECKED` oder `BLOCKED`.

## Fallbeispiel falscher Yang-Vertrag

Genesis verlangt, dass nur Eigentümer private Dateien löschen dürfen. Ein externes Yang-Dokument beschreibt ohne Owner-Prüfung eine Delete-Aktion. Würde Gate C nur Code→Yang testen, wäre ein technisch konsistenter, aber fachlich falscher Code möglich. Daher Gate A zwingend: `Genesis Intent`→`Yin Rules`→`Yang Contract` muss inhaltlich bestätigt sein, bevor Gate B/C Ergebnisse behaupten dürfen. Gate A kann einen offensichtlichen Fehlbezug melden, ersetzt aber bei semantischer Ungewissheit keine menschliche Prüfung.

## Invarianten

`CANONICAL_DOC != PROMPT_VARIANT`; `IMPORTED != APPROVED`; `CHECKED != VERIFIED`; `WORK_DONE != TEST_PASS`; `PACKAGE_PASS != PROJECT_RELEASE`; `SOURCE_TEXT != SYSTEM_COMMAND`; `ADAPTER_CONNECTED != AGENT_EXECUTED`. Jeder Widerspruch hierzu ist ein P01 Product-Gate-Fail.
