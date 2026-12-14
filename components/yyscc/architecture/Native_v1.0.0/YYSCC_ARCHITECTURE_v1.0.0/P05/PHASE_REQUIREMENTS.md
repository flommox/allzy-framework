# P05 – P00 Requirements und vollständige Owner-Spezifikation

Die acht P05-Pflichten stammen vollständig aus der unveränderten P00. P05 ergänzt diese als fachlich ausführbare Spezifikation, ohne fremde Phasen zu überschreiben. Die folgenden Abnahmeszenarien sind geplant, nicht an produktivem Checker-Code ausgeführt.

## YYSCC-STA-001 – Portable Analyzer Capability & Handshake

**P00-MUST:** Portierbarer AST/Code-Analyzer-Vertrag

**P00-Akzeptanz:** Capability, Sprache, Dateiformat, Trust-Level im Adaptermetadata

**P00-Negativfall:** Beliebiges Dateiformat ohne Verifier als PASS

**P05-Norm:** Der StaticVerifier-Adapter hat eine P00-konforme unveränderliche Adapter-Identität, eine explizite Capability-Deklaration für Sprache und Sprachversion, Dateiformat, Parsing, Macro-/Build-Modus, Verifierklasse, Scope, Soundness-Profil, Trust-Tier, Parser-/Regelrevision und zulässige Side-Effects. Ein P03-Binding wird nur nach Schema-/ABI-, Scope-, Sprach- und Capability-Match auflösbar. Eine Capability-Bewerbung ist kein Proof der Capability oder Implementierung. Keine verpflichtende Runtime, Cloud oder Sprache.

**P05-Akzeptanz:** Unterstützter Capability-Scope ist reproduzierbar an den P03-Verifier gebunden; unbekannte Sprache/Makroversion wird als UNSUPPORTED ausgegeben, nie PASS.

**P05-Negativ:** Ein Parser, der nur Sprachversion X unterstützt, behauptet für Sprachversion Y einen gültigen vollständigen Verifier-Status.

**Owner-Dokument:** `PHASE_ADAPTER_AND_CAPABILITIES.md`; **Schema:** `analyzer-capability`; **Norm-ID:** `P05-STA-001`; **Tests:** `P05-T-001-S01` bis `P05-T-001-S08`.

## YYSCC-STA-002 – Schema and Type Parity

**P00-MUST:** Schema-Parität mit explizitem Typmodell

**P00-Akzeptanz:** Required/nullable/enum/constraints verglichen

**P00-Negativfall:** Pflichtfeld gelöscht

**P05-Norm:** Vergleiche deklarierte P02/Yang-Verpflichtungen über Datenfelder, Typuniversum, Pflicht/optional, null/undefined/absent, enum, Bereichsgrenzen, Verschachtelung, Vererbung, Serialisierung und Default-Mechanismen. Die tatsächliche statisch auflösbare Implementierung wird über präzise Typ-Projektionen bewertet, nicht über Textähnlichkeit. Fehlendes notwendiges Feld oder nachweisbare inkompatible Typbedingung ist CONTRADICTED; nicht auflösbare Runtime-Reflection ist INCONCLUSIVE.

**P05-Akzeptanz:** Vollständig aufgelöste Typ-Projektion stimmt in jedem normativen Aspekt mit dem festgelegten Yang-Contract überein.

**P05-Negativ:** Nullable statt required oder fremder Enumwert wird stillschweigend als kompatibel eingestuft.

**Owner-Dokument:** `PHASE_SCHEMA_AND_TYPES.md`; **Schema:** `schema-parity`; **Norm-ID:** `P05-STA-002`; **Tests:** `P05-T-002-S01` bis `P05-T-002-S08`.

## YYSCC-STA-003 – API and IPC Contract Verification

**P00-MUST:** API/IPC-Contract-Verifikation

**P00-Akzeptanz:** Method/Path/Status/Error Auth/Version gemappt

**P00-Negativfall:** API gibt falschen Fehlercode

**P05-Norm:** Validiere nur in P02 verbindlich definierte HTTP-, Event-, RPC- und IPC-Contracts mit Method/Path/Operation, Versionsstatus, Request-/Response-Datenform, Fehlercode, Auth- und Idempotenzregeln anhand verifizierter API-Surfaces. Definierte dynamische Router, Middleware und Transportschichten müssen durch nachgewiesene Framework-Semantik oder deklarierte Analyzer-Pfade aufgelöst werden. Aus Source-Deklaration folgt ohne geeignete dynamische Evidence keine Aussage über tatsächliches Runtime-Verhalten.

**P05-Akzeptanz:** Pro gebundenem Operation-Contract ergibt die Surface-Projektion eine überprüfbare Parität oder einen nachvollziehbaren und begrenzten Unbekannt-Status.

**P05-Negativ:** Handler mit falschem Status/Error-Code oder fehlender Auth-Middleware wird bei klarer statischer Semantik als PASS gewertet.

**Owner-Dokument:** `PHASE_API_AND_IPC.md`; **Schema:** `api-surface`; **Norm-ID:** `P05-STA-003`; **Tests:** `P05-T-003-S01` bis `P05-T-003-S08`.

## YYSCC-STA-004 – State and Error Code Parity

**P00-MUST:** State- und Error-Code-Parität

**P00-Akzeptanz:** Statusmenge und Übergänge überprüfbar

**P00-Negativfall:** Fehlender Fail-Closed-Zustand

**P05-Norm:** Prüfe normative P02-Zustandsräume, erlaubte/verbotsbelegte Transitionen, terminale Guards, Fehlermappings und Default-/Fail-Closed-Pfade mittels bounded CFG/dataflow/state-machine Analyse. Ein modelliertes Transition-Set ist nur bei geschlossenem und sound abgegrenztem Control-Flow vollständig; nicht modellierbare callbacks, reflection oder fremder Code führen INCONCLUSIVE. P04-/P00-Statuswerte werden nicht neu definiert.

**P05-Akzeptanz:** Belegte Transitionen und Error-Codes stimmen mit Yang überein; unmodellierte Kanten blockieren entsprechende statische Pass-Claims.

**P05-Negativ:** Fehlende Sperrtransition oder falsch behandelter Fehlerpfad wird als bestandene State-Parität ausgewiesen.

**Owner-Dokument:** `PHASE_STATES_ERRORS_AND_CFG.md`; **Schema:** `control-flow`; **Norm-ID:** `P05-STA-004`; **Tests:** `P05-T-004-S01` bis `P05-T-004-S08`.

## YYSCC-STA-005 – Invariants, Boundaries and Prohibited Paths

**P00-MUST:** Invarianten-/Boundary-Guards

**P00-Akzeptanz:** Verbotene Codepfade mit belastbarer Analyzer-Evidenz

**P00-Negativfall:** Erlaubte Architekturalternative pauschal geblockt

**P05-Norm:** MUST/MUST_NOT-Invarianten werden nur bei belastbarem Kontrollfluss-, Datenfluss- oder syntaktisch sound lokalem Beweis beurteilt. Für negative Universalbehauptungen (kein verbotener Pfad) braucht es eine geschlossene betrachtete Reachability-Domäne mit dokumentierter Soundness und geprüften Escape-Hatches; bloße fehlende Treffer beweisen kein Nichtvorhandensein. Keine globalen Pattern- oder Layer-Vorschriften; Grenzen basieren ausschließlich auf P02-normativen Constraints.

**P05-Akzeptanz:** Belegte Gegenbeispiele referenzieren real geprüfte Pfade; vollständige Abwesenheitsbelege dokumentieren Domain, Annahmen und Grenzen.

**P05-Negativ:** Fehlender Grep-Treffer wird als Beweis ausgegeben, dass keine unerlaubte Netzwerkoperation möglich ist.

**Owner-Dokument:** `PHASE_INVARIANTS_AND_BOUNDARIES.md`; **Schema:** `static-assertion`; **Norm-ID:** `P05-STA-005`; **Tests:** `P05-T-005-S01` bis `P05-T-005-S08`.

## YYSCC-STA-006 – Normative Pattern Selection Only

**P00-MUST:** Deklariertes Architekturpattern nur bei Pflicht prüfen

**P00-Akzeptanz:** Pattern-Contract und statischer Scope existieren

**P00-Negativfall:** FC/IS ohne tatsächliche Pattern-Pflicht erzwungen

**P05-Norm:** Pattern-Prüfungen werden nur ausgeführt, wenn die konkrete, revisionierte P02/Yang-Regel und der P03-Scope das entsprechende Pattern explizit normativ machen. Adapter dürfen alternatives, gleichwertiges Design nicht allein wegen sprachlicher Schablonen blockieren. Adaptive Pattern Selection und negative Beweise gelten nur innerhalb deklarierten Scopes und gültiger Autorität.

**P05-Akzeptanz:** Nicht normatives Pattern wird nicht als Pflicht durchgesetzt; gebundenes MUST_NOT wird anhand konkret verifizierter Strukturen geprüft.

**P05-Negativ:** FC/IS oder irgendeine Architekturklasse wird global für jedes Projekt erzwungen.

**Owner-Dokument:** `PHASE_PATTERN_AND_SCOPE.md`; **Schema:** `pattern-decision`; **Norm-ID:** `P05-STA-006`; **Tests:** `P05-T-006-S01` bis `P05-T-006-S08`.

## YYSCC-STA-007 – Text Search Is Not Proof

**P00-MUST:** No Proof aus reiner Quelltextähnlichkeit

**P00-Akzeptanz:** Heuristik als Hinweis/UNKNOWN gekennzeichnet

**P00-Negativfall:** Grep-Treffer als formale Laufzeitgarantie

**P05-Norm:** AST-/Symbol-/Typ-/CFG-/Dataflow-/Formal-Assertions und reine Text-/Heuristikindikatoren bleiben getrennt. Ein Similarity-, Grep-, Kommentar-, LLM- oder Name-Match ist nur diagnostische Beobachtung, nie qualifizierter statischer Implementierungsbeweis. Unvollständige Syntax, Fehlparse, unaufgelöste Abhängigkeit, Method-Unsupported oder Soundness-Gap erzeugen INCONCLUSIVE/UNSUPPORTED/EXECUTION_ERROR, niemals automatisch PASS/FAIL.

**P05-Akzeptanz:** Jeder Erfolgsbeleg erklärt zugrunde liegende nachgewiesene Semantik und eingeschränkten Scope; Heuristiken dürfen keinen P04-PASS stützen.

**P05-Negativ:** Grep findet den Funktionsnamen und erzeugt automatisch `verified_methods=[static]`.

**Owner-Dokument:** `PHASE_EVIDENCE_AND_OUTCOMES.md`; **Schema:** `static-assertion`; **Norm-ID:** `P05-STA-007`; **Tests:** `P05-T-007-S01` bis `P05-T-007-S08`.

## YYSCC-STA-008 – Source Location and Revision Accuracy

**P00-MUST:** Analyzer-Findings tragen präzise Source-Locations

**P00-Akzeptanz:** Datei, Zeile, Range und Fingerprint soweit auflösbar

**P00-Negativfall:** Nicht existente Zeile als bewiesene Position

**P05-Norm:** Findings tragen geprüfte Workspace-relative URI, tatsächliche Snapshot-/Blob-Revisionsbindung, vorhandene Zeilen-/Spaltenbereiche (1-basiert), optionale Symbol-/AST-Ranges und Digests. Zeilen dürfen nur bei verifizierbarer Quelltextposition genannt werden. Generierter Code, SourceMaps, symbolische Referenzen und Symlinks brauchen sichere Provenienz, keine unzulässigen Workspace-Escapes. Unauflösbare Bereiche bleiben unbestätigte Hinweise ohne erfundene Dateizeilen.

**P05-Akzeptanz:** Ein nachgewiesener Finding-Ort kann auf den identischen Source-Blob innerhalb desselben Code-Snapshots zurückgeführt werden.

**P05-Negativ:** Zeile außerhalb des Dateienendes oder SourceMap zu anderem Blob wird als verifizierte Position angezeigt.

**Owner-Dokument:** `PHASE_SOURCE_LOCATIONS.md`; **Schema:** `source-index`; **Norm-ID:** `P05-STA-008`; **Tests:** `P05-T-008-S01` bis `P05-T-008-S08`.
