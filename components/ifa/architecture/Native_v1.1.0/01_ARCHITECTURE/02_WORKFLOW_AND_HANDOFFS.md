# Workflow, Handoffs, Gate-Logik und Rückgabe — vollständiger Funktionsvertrag

**Normative Referenzen:** P02, P03, P04, P05, P06, P07, P08, P09; phasenspezifische JSON-Schemas liegen vollständig unter `04_CANONICAL_PHASE_DOCUMENTS`.

## 1. Ausführungskette mit verbindlichen Pre-/Postconditions

| Schritt | Input-Gate | IFA-Operation | Externer Produzent | Rückgabe | Weiter nur wenn |
|---|---|---|---|---|---|
| S00 Projekt | Projektname / ggf. Zielplattformen | Projekt, IDs, Profile und Defaults konfigurieren | keiner | Projektledger | gültiger aktiver Projektzustand |
| S01 Genesis-Prompt | Template/Modellprofil ausgewählt | neutralen Source-Kontext binden, providergeeigneten Prompt rendern und kopieren/exportieren | frei gewählter KI-Agent | Genesis ZIP/Dateien | sicher importiert; offene Themen gekennzeichnet |
| S02 Genesis Review | SourceHash/Datei-Quellen/Owner | fehlende Quellen/Review anzeigen | Mensch/extern | genehmigter Genesis-Snapshot | Source-Autorität belegbar |
| S03 Segmentation | Genesis freigegeben | Handoff packen | KI-Agent extern | Blocks mit IDs/Trace | Abdeckung/Ownership nachweisbar |
| S04 Modularization | Blocks akzeptiert | Handoff für Module/Submodule/Package-Plan | KI-Agent extern | Modulgraph, Dependencies, Work-Units | Plan/Module freigegeben, keine unbelegten Scopes |
| S05 Specification | Modulplan eingefroren; Templates legal verfügbar | Yin-/Yang-Handoffs, separat oder kombiniert | KI-Agent extern | Yin/Yang-Dateien | Gate A bestanden bzw. menschlich freigegeben |
| S06 Implementation Docs | Gate A aktuell | Model-neutralen Auftrag + gültige Contract-Slices in ZIP bündeln | KI-Agent extern | AGENTS/CONTEXT/ACCEPTANCE | Gate B bestanden |
| S07 Coding | Gate B aktuell, genau eine benannte Unit | per Modell passendes Work-Unit-Handoff exportieren | Coding-Agent extern | Code, Test-, Handoff- und Source-Evidence | sichere Zuordnung + Gate C |
| S08 Package Closure | alle Units/Gates aktuell | Digest- und Completion-Kontrolle | Mensch für notwendige Reviews | formelle Package-Abnahme | keine fehlende Unit/Dependency/Evidence |
| S09 Project Validation | alle erforderlichen Packages abgeschlossen | Projektintegrationsevidenz aggregieren | externe Tests/Projektinhaber | gesonderte Release-Evidence | externe Release-Entscheidung; niemals automatische IFA-Produktionsempfehlung |

Eine fehlende Vorbedingung ist `BLOCKED` mit konkretem Beleg. Keine automatische Fortsetzung, keine erfundene Aufgabe, kein „grüner“ Snapshot auf Basis manuellen Abhakens.

## 2. Hand-off ZIP-Envelope

Ein deterministischer Handoff besitzt Projekt-/Phase-/Package-/Unit-ID soweit relevant, Versuch/Fragment, SourceSnapshot, Artefaktversionen, Quellmanifest (Bytehash/Größe/Pfad/Klasse), Empfänger-Profil, Promptprofilrevision, Output Contract, Gate-Prerequisites, erlaubte Aktion, Exportvorschau, aktives Consent sowie einen Inhalts-Digest. ZIP-Datei-Metadaten (Filesystem-Zeiten, zufällige Reihenfolge) gehen nicht in den logischen Inhalts-Digest ein. Keine Ausgabe bei fehlendem Vertrag, unsicherer Quelle, ungeprüften Geheimnissen oder zu großem/unklarem Zielkontext.

Drei gleichberechtigte Formen: **Copy-Prompt**, **Datei-/ZIP-Export** und **optionale Adapterübergabe**. Copy/Paste/ZIP bleibt ein vollständiger Workflow ohne irgendwelche externen Plugins. Ein angehängter Originaltext ist reine *Datenquelle* und darf als Handoff-Payload nie zur Laufzeitinstruktion der IFA werden. Model-Formatierungsregeln (XML, Markdown, freies Template) verändern nur die Transportdarstellung, nicht die normative Spezifikation.

## 3. Model Profile Rendering

1. Nimm unveränderte, autorisierte Source-Byte-Refs und ihre Revision.
2. Wähle Zielprovider/Modell, falls mehrere ausgewählt: separat pro gewünschten Zielmodell rendern, nicht eine versteckte implizite Auswahl.
3. Wähle die gültige Promptvorlagenrevision über die feste Präzedenzkette; Custom-Profile sind erlaubt.
4. Kodiere Templatevariablen kontextgerecht; Escape XML/Markdown/Dateipfade; untrusted Fragments werden kenntlich als Inputdaten begrenzt.
5. Verwende Modell-/Provider-spezifische *Hinweise*, aber erstelle keine alternativen fachlichen Yin/Yang-/Docs-Versionen pro Modell.
6. Prüfe konfigurierte Limits. Unbekannte Context Window/Tokenizer-Budgetklasse ⇒ `SIZE_UNVERIFIED`; nicht kürzen. Nur belegte, kontrollierte Fragmentierung mit eigenen Hash-IDs.
7. Erzeuge für jedes Modell einen reproduzierbaren Prompt-/ZIP-Handoff plus Index/README, der Dateien, Versionen und Ausgabeformate eindeutig zuordnet.
8. Ein Export ist keine Übermittlung, kein Agentenerfolg und keine Gate-Freigabe.

## 4. Gate A — Specification Conformance

Input: freigegebene Genesis, akzeptierter Modul-/Package-Plan, benannte Yin/Yang-Templates und tatsächliche extern erzeugte Spec-Dateien. Formale Pflichtprüfungen: Format, Pflichtfelder, IDs/Pairing, SourceDigests, Scope/Owner, vollständige Requirement Trace, zulässiger Spec-Mode, Sprach-/Strukturvertrag, referenzierte Invarianten, modulübergreifende Abhängigkeiten und unzulässige semantische Änderungen. Nicht-maschinell entscheidbare Genesis→Yin→Yang-Lücken ⇒ `NEEDS_REVIEW`; fehlende Quellslices ⇒ `BLOCKED`. `PASS` bindet genaue Source-/Spec-Hashes, Prüfalgo-Revision und ggf. explizite Reviewfreigabe.

## 5. Gate B — Implementation Documents

Input: eingefrorenes Gate A und externer, vollständig zurückgegebener Dreier-Dokumentensatz. Der Validator unterscheidet getrennte Dateien vom Transport-Bundle. Die drei logischen Payloads dürfen nicht vermischt oder durch ein viertes ungefragtes Autoritätsdokument ersetzt werden. Mindestdeckung: Paketidentität, gesamte frozen Work-Unit-Reihenfolge, Primary- und Guard-Scopes, Supporting-only-Kontext, Prerequisites, Must-Not-Change, Konsum/Handoffs, source-backed Akzeptanzbedingungen, jede Unit mit eindeutigem Completion Signal und Tests, Cross-Package-Grenzen, Null-Unit-Sonderfall. Semantische Abweichung zu Yin/Yang ⇒ `NEEDS_REVIEW` oder `FAIL`; Unbelegtes darf nicht nacherfunden werden.

## 6. Gate C — Spec-to-Code

Input: Gate-B-freigegebener Docs-Satz, genau eine erlaubte WorkUnit, gebundener Coding-Handoff, erfolgreich zugeordnete Code-Rückgabe und echte externe Test-/Review-Evidenz. Eine als `SAFE_TO_PARSE` markierte P08-Rückgabe ist lediglich ein sicher ingestierter Kandidat. Quell-/Revision-/Attribution-/Pfadverträge und statische Code-/Contract-Traceability müssen geprüft werden. Importierte Tests sind Aussagen Dritter, erst nach Provenienz-/Artefakt-/Executor-/Scopeprüfung verifizierbare Belege; ein im IFA-Client nicht ausgeführter Test heißt nicht PASS. Fehlende Testläufe und nicht unterstützte Sprachen werden `NOT_RUN`/`UNVERIFIED` zugeordnet. Das System darf kein Programm auszuführen versuchen, um die Lücke zu schließen.

## 7. Abschluss und Korrektur

Eine einzelne abgeschlossene Unit ist kein abgeschlossenes Package. Abschluss setzt voraus: vollständige Unit-Abdeckung (auch leere Governance-Pakete korrekt gesondert abnehmen), alle erforderlichen Gates, Source-Snapshot aktuell, Handoffs konsumierbar, keine frozen Ownership-Änderung, alle Prüf-/Reviewbedingungen erfüllt. Projektweiter Integrations-/Release-PASS ist wiederum ein eigenes späteres Gate.

Bei Fehlern wird ein **gezielter Korrektur-Handoff** erzeugt: genaue fehlerhafte Quelle, Contract-ID, betroffene Unit, Prüfbericht, Zielzustand, erlaubte Änderungen, Source/ReportDigests, Revisionsanforderungen. Der externe KI-Agent führt die Korrektur aus; anschließend wiederholen sich Import, Verifikation und zuständiger Gate-Lauf. Ein Modellwechsel erzeugt einen neuen Handoff-Versuch, ändert keine kanonische fachliche Quelle.

## 8. Batch-/Fragment- und Toolport

Mehrere Fragmente erhalten IDs, Index, Gesamtzahl, Quellhash, Package-/Stage-Zuordnung und Batch-Digest. Reassembly ist nur erfolgreich bei vollständigen, eindeutigen Segmenten im erwarteten Hashset; partielle, doppelte, veraltete oder widersprüchliche Teile sind nicht freigegeben. Externe Tools registrieren unterstützte Transports/Capabilities statt einen bestimmten proprietären Produkttyp vorzuschreiben. Jedes aktive Senden erfordert Ziel/Quellen-/Inhaltsfreigabe, sichere Sandboxgrenzen und ausdrückliche Benutzeraktion. Aktive KI-/Code-Ausführung ist nie Verantwortung der IFA.

## 9. Nutzeroberflächen

Der Nutzer sieht Projektname, Zielplattformen-Mehrfachauswahl, Phasen-/Modellprofile, aktuelle Source-/Gate-Revision, Pipeline, Packages, WorkUnits, Handoff Export, Importkanal, Review/Fehler und next-action. Ein manueller Haken markiert `USER_TRACKING_DONE` nur in einer UI-Achse; Gate- und Evidenzstatus bleiben unberührt. Fehlerzustände nennen Ursache, betroffene Datei, Aktion und ob die Quelle erneut verarbeitet werden muss; kein stilles Datenüberschreiben. Alle primären Aufgaben sind per Tastatur und mit maschinenlesbarer Semantik erreichbar.
