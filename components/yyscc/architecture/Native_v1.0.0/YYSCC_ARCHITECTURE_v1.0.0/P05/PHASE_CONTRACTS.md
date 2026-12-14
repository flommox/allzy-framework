# P05 – Acht normative Static Verification Contracts

## Owner Scope
P05 verantwortet ausschließlich statische Verifier-Verträge und erläuterbare statische Belege nach P02/P03/P04. P00/P02 definieren Norm-/Spec-Wahrheit, P03 bestimmt Pflichtmenge, P04 den einzigen Gate-Status, P08 entscheidet Qualifikation von Evidence. Jeder `P05-STA-nnn` ist ein technischer Prüfvertrag für genau eine P00-Anforderung. Keine Verpflichtung zu einer bestimmten Sprache, Plattform, KI, IDE oder einem proprietären Dienst.

## Normative Terminologie
MUST, MUST_NOT sind nur gültig, wenn P02 revisioniert verbindlich definiert. `PROVEN` oder `CONTRADICTED` sind P05-interne, belegabhängige Aussagen; `INCONCLUSIVE`, `UNSUPPORTED` und `EXECUTION_ERROR` blockieren jeweils den anwendbaren Pflichtvertrag. Kein P05-Objekt darf ein Release-PASS autorisieren.

## P05-STA-001 – Portable Analyzer Capability & Handshake

**MUST:** Der StaticVerifier-Adapter hat eine P00-konforme unveränderliche Adapter-Identität, eine explizite Capability-Deklaration für Sprache und Sprachversion, Dateiformat, Parsing, Macro-/Build-Modus, Verifierklasse, Scope, Soundness-Profil, Trust-Tier, Parser-/Regelrevision und zulässige Side-Effects. Ein P03-Binding wird nur nach Schema-/ABI-, Scope-, Sprach- und Capability-Match auflösbar. Eine Capability-Bewerbung ist kein Proof der Capability oder Implementierung. Keine verpflichtende Runtime, Cloud oder Sprache.

**Akzeptanz:** Unterstützter Capability-Scope ist reproduzierbar an den P03-Verifier gebunden; unbekannte Sprache/Makroversion wird als UNSUPPORTED ausgegeben, nie PASS.

**Negativ:** Ein Parser, der nur Sprachversion X unterstützt, behauptet für Sprachversion Y einen gültigen vollständigen Verifier-Status.

**Source:** `YYSCC-STA-001`; **Owner:** `PHASE_ADAPTER_AND_CAPABILITIES.md`.

## P05-STA-002 – Schema and Type Parity

**MUST:** Vergleiche deklarierte P02/Yang-Verpflichtungen über Datenfelder, Typuniversum, Pflicht/optional, null/undefined/absent, enum, Bereichsgrenzen, Verschachtelung, Vererbung, Serialisierung und Default-Mechanismen. Die tatsächliche statisch auflösbare Implementierung wird über präzise Typ-Projektionen bewertet, nicht über Textähnlichkeit. Fehlendes notwendiges Feld oder nachweisbare inkompatible Typbedingung ist CONTRADICTED; nicht auflösbare Runtime-Reflection ist INCONCLUSIVE.

**Akzeptanz:** Vollständig aufgelöste Typ-Projektion stimmt in jedem normativen Aspekt mit dem festgelegten Yang-Contract überein.

**Negativ:** Nullable statt required oder fremder Enumwert wird stillschweigend als kompatibel eingestuft.

**Source:** `YYSCC-STA-002`; **Owner:** `PHASE_SCHEMA_AND_TYPES.md`.

## P05-STA-003 – API and IPC Contract Verification

**MUST:** Validiere nur in P02 verbindlich definierte HTTP-, Event-, RPC- und IPC-Contracts mit Method/Path/Operation, Versionsstatus, Request-/Response-Datenform, Fehlercode, Auth- und Idempotenzregeln anhand verifizierter API-Surfaces. Definierte dynamische Router, Middleware und Transportschichten müssen durch nachgewiesene Framework-Semantik oder deklarierte Analyzer-Pfade aufgelöst werden. Aus Source-Deklaration folgt ohne geeignete dynamische Evidence keine Aussage über tatsächliches Runtime-Verhalten.

**Akzeptanz:** Pro gebundenem Operation-Contract ergibt die Surface-Projektion eine überprüfbare Parität oder einen nachvollziehbaren und begrenzten Unbekannt-Status.

**Negativ:** Handler mit falschem Status/Error-Code oder fehlender Auth-Middleware wird bei klarer statischer Semantik als PASS gewertet.

**Source:** `YYSCC-STA-003`; **Owner:** `PHASE_API_AND_IPC.md`.

## P05-STA-004 – State and Error Code Parity

**MUST:** Prüfe normative P02-Zustandsräume, erlaubte/verbotsbelegte Transitionen, terminale Guards, Fehlermappings und Default-/Fail-Closed-Pfade mittels bounded CFG/dataflow/state-machine Analyse. Ein modelliertes Transition-Set ist nur bei geschlossenem und sound abgegrenztem Control-Flow vollständig; nicht modellierbare callbacks, reflection oder fremder Code führen INCONCLUSIVE. P04-/P00-Statuswerte werden nicht neu definiert.

**Akzeptanz:** Belegte Transitionen und Error-Codes stimmen mit Yang überein; unmodellierte Kanten blockieren entsprechende statische Pass-Claims.

**Negativ:** Fehlende Sperrtransition oder falsch behandelter Fehlerpfad wird als bestandene State-Parität ausgewiesen.

**Source:** `YYSCC-STA-004`; **Owner:** `PHASE_STATES_ERRORS_AND_CFG.md`.

## P05-STA-005 – Invariants, Boundaries and Prohibited Paths

**MUST:** MUST/MUST_NOT-Invarianten werden nur bei belastbarem Kontrollfluss-, Datenfluss- oder syntaktisch sound lokalem Beweis beurteilt. Für negative Universalbehauptungen (kein verbotener Pfad) braucht es eine geschlossene betrachtete Reachability-Domäne mit dokumentierter Soundness und geprüften Escape-Hatches; bloße fehlende Treffer beweisen kein Nichtvorhandensein. Keine globalen Pattern- oder Layer-Vorschriften; Grenzen basieren ausschließlich auf P02-normativen Constraints.

**Akzeptanz:** Belegte Gegenbeispiele referenzieren real geprüfte Pfade; vollständige Abwesenheitsbelege dokumentieren Domain, Annahmen und Grenzen.

**Negativ:** Fehlender Grep-Treffer wird als Beweis ausgegeben, dass keine unerlaubte Netzwerkoperation möglich ist.

**Source:** `YYSCC-STA-005`; **Owner:** `PHASE_INVARIANTS_AND_BOUNDARIES.md`.

## P05-STA-006 – Normative Pattern Selection Only

**MUST:** Pattern-Prüfungen werden nur ausgeführt, wenn die konkrete, revisionierte P02/Yang-Regel und der P03-Scope das entsprechende Pattern explizit normativ machen. Adapter dürfen alternatives, gleichwertiges Design nicht allein wegen sprachlicher Schablonen blockieren. Adaptive Pattern Selection und negative Beweise gelten nur innerhalb deklarierten Scopes und gültiger Autorität.

**Akzeptanz:** Nicht normatives Pattern wird nicht als Pflicht durchgesetzt; gebundenes MUST_NOT wird anhand konkret verifizierter Strukturen geprüft.

**Negativ:** FC/IS oder irgendeine Architekturklasse wird global für jedes Projekt erzwungen.

**Source:** `YYSCC-STA-006`; **Owner:** `PHASE_PATTERN_AND_SCOPE.md`.

## P05-STA-007 – Text Search Is Not Proof

**MUST:** AST-/Symbol-/Typ-/CFG-/Dataflow-/Formal-Assertions und reine Text-/Heuristikindikatoren bleiben getrennt. Ein Similarity-, Grep-, Kommentar-, LLM- oder Name-Match ist nur diagnostische Beobachtung, nie qualifizierter statischer Implementierungsbeweis. Unvollständige Syntax, Fehlparse, unaufgelöste Abhängigkeit, Method-Unsupported oder Soundness-Gap erzeugen INCONCLUSIVE/UNSUPPORTED/EXECUTION_ERROR, niemals automatisch PASS/FAIL.

**Akzeptanz:** Jeder Erfolgsbeleg erklärt zugrunde liegende nachgewiesene Semantik und eingeschränkten Scope; Heuristiken dürfen keinen P04-PASS stützen.

**Negativ:** Grep findet den Funktionsnamen und erzeugt automatisch `verified_methods=[static]`.

**Source:** `YYSCC-STA-007`; **Owner:** `PHASE_EVIDENCE_AND_OUTCOMES.md`.

## P05-STA-008 – Source Location and Revision Accuracy

**MUST:** Findings tragen geprüfte Workspace-relative URI, tatsächliche Snapshot-/Blob-Revisionsbindung, vorhandene Zeilen-/Spaltenbereiche (1-basiert), optionale Symbol-/AST-Ranges und Digests. Zeilen dürfen nur bei verifizierbarer Quelltextposition genannt werden. Generierter Code, SourceMaps, symbolische Referenzen und Symlinks brauchen sichere Provenienz, keine unzulässigen Workspace-Escapes. Unauflösbare Bereiche bleiben unbestätigte Hinweise ohne erfundene Dateizeilen.

**Akzeptanz:** Ein nachgewiesener Finding-Ort kann auf den identischen Source-Blob innerhalb desselben Code-Snapshots zurückgeführt werden.

**Negativ:** Zeile außerhalb des Dateienendes oder SourceMap zu anderem Blob wird als verifizierte Position angezeigt.

**Source:** `YYSCC-STA-008`; **Owner:** `PHASE_SOURCE_LOCATIONS.md`.
