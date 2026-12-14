---
project: Yin/Yang Spec-to-Code Conformance Checker
phase: P01
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
language: de
machine_keys: en
P00_version: 1.0.0
P00_sha256: e4870728abd5979e7eb738ed1808da5b2ab0392a53c2b09a80f79c47542faa78
---
# P01 – vollständige Requirement-Detailausarbeitung

## Geltung
Die zwölf `YYSCC-FND-*` sind exakt die P01-Owner-Anforderungen der normativen P00. Diese Datei vertieft jede einzeln; die Anforderung wird nicht durch eine neue, eigens erfundene Featureliste ersetzt. Alle hier aufgeführten positiven und negativen Fälle sind **Spezifikationsakzeptanz**, keine fälschlich als durchgeführt deklarierten Implementierungstests. Details anderer Phasen werden nicht normativ neu definiert.

## YYSCC-FND-001 – Core-/Consumer-Trennung und Zero Vendor Dependency

**P00-Verpflichtung:** Unabhängiger Framework-Core ohne proprietäre Produktvoraussetzung  
**P00-Akzeptanz:** Lokale Prüfung nur mit offenen eigenen Artefakten möglich  
**P00-Negativfall:** Import eines proprietären SDKs als Core-Pflicht blockiert  
**Normativer P01-Contract:** `P01-BC-001`.

### Normative Auslegung
Der produktweit gültige Kern muss ohne Account, SDK oder Dienst eines konkreten Herstellers bereitstellbar sein. Externe Consumers können sich an den Core anbinden, die Richtung darf nicht umgekehrt werden. Eine bloße optionale Adapterintegration darf weder das lokale Core-Binary unbenutzbar machen noch Status/Policy semantisch verändern.

### Positive Vertragsszenarien

1. Eine lokale Baseline mit vorhandenem Code, Policy und Evidence erzeugt ohne Serverkontakt einen interpretierbaren lokalen Prüfbericht.

2. Eine externe IDE bindet einen austauschbaren Adapter an; der Core prüft dessen Capability, nicht die Marke.

3. Der Core erzeugt bei fehlender erforderlicher Capability einen offenen Blocker statt eines PASS.


### Vertragswidrige Gegenbeispiele

1. Import eines proprietären SDKs als Pflicht-Dependency für Core-Start.

2. Core kann nur nach Login beim Hersteller betrieben werden.

3. Provider-spezifische Statuscodes verdrängen die kanonische Gate-Semantik.


### Verantwortungsübergang
P02/P10 konkretisieren portable Datentransporte; P11 führt Dependency-, Telemetrie- und Security-Review.


### Abnahmeanker
`TEST-YYSCC-FND-001` plus drei differenzierte Szenarien `P01-AT-001-A/B/C` und die drei Ablehnungsfälle `P01-NT-001-A/B/C` in `PHASE_ACCEPTANCE_TESTS.md`.

## YYSCC-FND-002 – Prüfung ausschließlich gegen vorab autorisierte Norm und realen Code

**P00-Verpflichtung:** Checker wird nach Codeerstellung gegen fixierte Yin/Yang-Revision eingesetzt  
**P00-Akzeptanz:** Process Flow spezifiziert eindeutigen Prüfzeitpunkt  
**P00-Negativfall:** Prüfer entscheidet vor Spezifikation über Code  
**Normativer P01-Contract:** `P01-BC-002`.

### Normative Auslegung
Die Verifikation ist ein nachgelagertes Release-/Review-Gate. Yin und Yang sind zuvor unter Owner-Autorität abgeschlossen; geprüft wird eine konkrete Code-Revision, nicht die Absicht eines Prompts. Frühe Preflight-Kontrollen sind zulässig, dürfen aber kein Gate-PASS für eine noch nicht vorhandene Implementierung ausgeben.

### Positive Vertragsszenarien

1. Run-Scope referenziert autorisierte Spec-Baseline und getrennte Source-Revision.

2. Prüfplan verlangt vor Gateauswertung beide Identitäten; ohne Code-Snapshot nur Blockade/Diagnose.

3. Neuer Code-Commit erfordert eine neue auf diese Code-Revision bezogene Aussage.


### Vertragswidrige Gegenbeispiele

1. Yin/Yang-Text allein erzeugt einen Implementierungs-PASS.

2. Provisorischer nicht gemergter Agenten-Patch gilt ohne Code-Snapshot als verifizierte Implementierung.

3. Checker „fixiert“ die Spezifikation erst nach dem Testausgang.


### Verantwortungsübergang
P02 Baseline-Schema, P04 Preflight-/Gate-States, P08 Snapshot-Bindung.


### Abnahmeanker
`TEST-YYSCC-FND-002` plus drei differenzierte Szenarien `P01-AT-002-A/B/C` und die drei Ablehnungsfälle `P01-NT-002-A/B/C` in `PHASE_ACCEPTANCE_TESTS.md`.

## YYSCC-FND-003 – Prüfer diagnostiziert und schreibt nicht den zu prüfenden Code

**P00-Verpflichtung:** Trennung von Prüfen, Diagnostizieren und Implementieren  
**P00-Akzeptanz:** Keine Write-Operation auf Code/Spezifikation im Checker-Core  
**P00-Negativfall:** Checker schreibt Quelltext während des Checks um  
**Normativer P01-Contract:** `P01-BC-003`.

### Normative Auslegung
Der Core konsumiert Source und Norm read-only. Er darf eigene private Reports und kontrollierte Testoutputs erzeugen, aber keine stille Änderung im geprüften Snapshot. Änderungen in einer isolierten Test-Arbeitskopie sind nur als Testnebenwirkung erlaubt und werden nicht zurückgespiegelt. Reparatur erfolgt extern.

### Positive Vertragsszenarien

1. Ein validierter Finding-Report beschreibt die gewünschte Korrektur ohne automatische Codeänderung.

2. Eine eingeschränkte Test-Arbeitskopie kann nach bewusstem Grant verändert werden, während Source-Revision erhalten bleibt.

3. Ein als Diagnose deklarierter Lauf erzeugt nur private Audit-/Reportdaten.


### Vertragswidrige Gegenbeispiele

1. Core commitet einen Fix oder pusht ihn ins Remote.

2. Checker ändert normative Contract-Tests, um bestehende Implementierung „grün“ zu machen.

3. Test-Runner überschreibt den Source-Snapshot stillschweigend.


### Verantwortungsübergang
P06 Sandbox-Kopien, P08 Source-Fingerprints, P09 Repair-Rollen, P11 Side-Effect-Security.


### Abnahmeanker
`TEST-YYSCC-FND-003` plus drei differenzierte Szenarien `P01-AT-003-A/B/C` und die drei Ablehnungsfälle `P01-NT-003-A/B/C` in `PHASE_ACCEPTANCE_TESTS.md`.

## YYSCC-FND-004 – Menschen-, KI- und CI-neutrale Handoffs

**P00-Verpflichtung:** Generische Nutzung durch Menschen und beliebige Agenten  
**P00-Akzeptanz:** Neutraler CLI/JSON-Contract und nicht-agentenspezifische Fehler  
**P00-Negativfall:** Agentenspezifische Identität wird verlangt  
**Normativer P01-Contract:** `P01-BC-004`.

### Normative Auslegung
Keine agentenspezifische Identität, Konversations-ID, proprietäres API-Schema oder Modellprovider darf Bestandteil eines erforderlichen Checks sein. Ein identischer Fehler wird als maschinenlesbare Contract-/Evidence-/Statusstruktur sowie optional menschenlesbar geliefert.

### Positive Vertragsszenarien

1. Menschlicher Entwickler und zwei voneinander unabhängige Agenten können denselben Report verarbeiten.

2. Ein CI-Consumer kann durch einen eigenen neutralen Exitstatus/Reportadapter denselben Gatezustand erhalten.

3. Ein öffentlicher neutraler JSON-Contract erlaubt strukturierte Reparatur unabhängig vom Implementierer.


### Vertragswidrige Gegenbeispiele

1. Ein bestimmter Chat-Sitzungstoken ist Pflicht im Request.

2. Nur ein Hersteller-Agent kann Repair-Handoff dekodieren.

3. Menschliche Nutzung benötigt einen KI-Account.


### Verantwortungsübergang
P09 Handoff-Schema, P10 CLI/JSON/CI-Adapter.


### Abnahmeanker
`TEST-YYSCC-FND-004` plus drei differenzierte Szenarien `P01-AT-004-A/B/C` und die drei Ablehnungsfälle `P01-NT-004-A/B/C` in `PHASE_ACCEPTANCE_TESTS.md`.

## YYSCC-FND-005 – Sprach-/Plattformneutralität und deklarierte Capability

**P00-Verpflichtung:** Plattform- und Sprachneutralität  
**P00-Akzeptanz:** Capability-basierte Adapter und explizite Unsupported-Ergebnisse  
**P00-Negativfall:** Nur eine Programmiersprache kann normative Contracts nutzen  
**Normativer P01-Contract:** `P01-BC-005`.

### Normative Auslegung
Eine Implementierung kann verschiedene Sprachen und Buildsysteme kombinieren. Die Core-Logik ist nicht auf Sprachsyntax einzelner Zielprojekte festgelegt; Verifier/Runner melden deklarativ, welche Contracts sie prüfbar bewerten. Nicht unterstützte Methoden sind Blocker statt nicht belegter Erfolge.

### Positive Vertragsszenarien

1. Python- und Rust-Verifier liefern über gemeinsame abstrahierte Contract-/Evidence-Ziele auswertbare Resultate.

2. Eine nicht unterstützte proprietäre Sprache bleibt prüfbar im Sinne fehlender Coverage und erzeugt UNKNOWN.

3. Ein zusätzlicher Adapter kann bei identischem Contract-Scope die Lücke schließen, ohne die Core-Policy zu ersetzen.


### Vertragswidrige Gegenbeispiele

1. Globale TypeScript-Pflicht im Kern.

2. Fehlender Analyzer führt zu „alle Checks PASS“.

3. Language-Adapter darf ungesichert beliebige neue Pflichtkriterien deklarieren.


### Verantwortungsübergang
P05/P06 genaue Analyzer/Runner-Profile, P10 Adapter-ABI, P08 Trust-Bindung.


### Abnahmeanker
`TEST-YYSCC-FND-005` plus drei differenzierte Szenarien `P01-AT-005-A/B/C` und die drei Ablehnungsfälle `P01-NT-005-A/B/C` in `PHASE_ACCEPTANCE_TESTS.md`.

## YYSCC-FND-006 – Lokaler und offlinefähiger Basisbetrieb

**P00-Verpflichtung:** Keine verpflichtende Cloud, Datenbank oder Internetverbindung  
**P00-Akzeptanz:** Offline-Prüfablauf und Dateireports spezifiziert  
**P00-Negativfall:** Netzzwang beim lokalen Preflight  
**Normativer P01-Contract:** `P01-BC-006`.

### Normative Auslegung
Verfügbare lokale Quell-/Norm-/Policy-/Evidence-Artefakte können ohne Netzwerk und ohne obligatorische zentrale Datenbank verarbeitet werden. Wenn eine optionale Remote-Prüfung bei einem Projekt tatsächlich als MUST festgelegt ist, bleibt deren Ausfall ein sichtbarer Blocker, ohne allgemeine Cloudpflicht zu begründen.

### Positive Vertragsszenarien

1. Lokale Dateien können in eine private Outputdatei überprüfbar ausgewertet werden.

2. Ausfall des Internets stoppt nicht die lokalen Core-Preflight-/Coverage-/Report-Operationen.

3. Optionaler Cloudadapter ist deaktivierbar und wird nie stillschweigend aktiviert.


### Vertragswidrige Gegenbeispiele

1. Im Core hinterlegter Cloud-Endpunkt ist stets erforderlich.

2. Ein License-/Telemetry-Call blockiert jeden lokalen Start.

3. Der Core lädt Quelltext ohne Nutzerentscheidung hoch.


### Verantwortungsübergang
P10 Dateitransporte, P11 Offline/Netzwerk-Privacy, P08 lokale Evidenz.


### Abnahmeanker
`TEST-YYSCC-FND-006` plus drei differenzierte Szenarien `P01-AT-006-A/B/C` und die drei Ablehnungsfälle `P01-NT-006-A/B/C` in `PHASE_ACCEPTANCE_TESTS.md`.

## YYSCC-FND-007 – Yang-Pattern-Selection bleibt projektadaptiv

**P00-Verpflichtung:** Yang-Pattern Selection bleibt adaptiv  
**P00-Akzeptanz:** Prüfregeln beziehen sich auf deklarierte Pattern-Invarianten  
**P00-Negativfall:** Globale FC/IS-Pflicht für einfache UI  
**Normativer P01-Contract:** `P01-BC-007`.

### Normative Auslegung
Die technische Spezifikation darf für bestimmte fachliche Risiken und Plattformen Architekturpattern wählen. Der Checker bewertet ausschließlich die im konkreten Yang explizit normativ geforderten Pattern-Invarianten. Ein Style-/Pattern-Wunsch ohne binding Contract ist kein Code-Failure.

### Positive Vertragsszenarien

1. Ein Yang-Contract verlangt einen konkreten überprüfbaren Layer-Boundary; Verifier bewertet genau diesen Scope.

2. Eine einfache UI ohne Patternpflicht erhält allein wegen fehlenden FC/IS keinen Fehler.

3. Unbestätigte Musterempfehlung wird klar als advisory berichtet.


### Vertragswidrige Gegenbeispiele

1. Jede App muss Functional Core/Imperative Shell implementieren.

2. Globale Actor-Architektur wird für jede Codebasis erzwungen.

3. KI-Review macht allein aus Architekturgeschmack eine Pflicht.


### Verantwortungsübergang
P02 Normativitätsdeklaration, P05 Pattern-Anwendungsprüfer, P07 Advisory-Semantik.


### Abnahmeanker
`TEST-YYSCC-FND-007` plus drei differenzierte Szenarien `P01-AT-007-A/B/C` und die drei Ablehnungsfälle `P01-NT-007-A/B/C` in `PHASE_ACCEPTANCE_TESTS.md`.

## YYSCC-FND-008 – Keine Contract-Theater- oder unnötigen Schichten

**P00-Verpflichtung:** Kleine sichere Struktur statt Contract Theater  
**P00-Akzeptanz:** Keine Pseudo-Snapshots als generelle Norm  
**P00-Negativfall:** Durch Checker erzwungene künstliche Layer  
**Normativer P01-Contract:** `P01-BC-008`.

### Normative Auslegung
Der Checker fördert die kleinste sichere, nachvollziehbare Struktur für den konkreten Codevertrag. Seine eigenen Evidence-/Snapshot-Prüfanforderungen sind logisch notwendig; zusätzliche abstrakte Schichten oder künstliche Code-Artefakte im Zielprojekt sind ohne expliziten Contract unzulässig. Ein Projekt darf eine einfache Funktion oder deklarative UI bleiben.

### Positive Vertragsszenarien

1. Ein kleiner Source-Snapshot ohne überflüssige Adapterordner ist zulässig, wenn der Contract erfüllt ist.

2. Eine robuste Evidenzbindung benötigt keine vom Projekt künstlich erzeugten Pseudo-Snapshots.

3. Prüfadapter darf logische Grenzen intern modellieren, ohne das Quellprojekt umzustrukturieren.


### Vertragswidrige Gegenbeispiele

1. Checker verlangt immer mindestens fünf Programmarchitekturschichten.

2. Source muss einen unabhängig vom fachlichen Bedarf eingeführten Dummy-Port anlegen.

3. Ein fremdes Repository muss für einen Test in eine festgelegte Monorepo-Struktur umgebaut werden.


### Verantwortungsübergang
P05 Pattern- und Structure-Checks, P08 echte Revision-/Hash-Nachweise.


### Abnahmeanker
`TEST-YYSCC-FND-008` plus drei differenzierte Szenarien `P01-AT-008-A/B/C` und die drei Ablehnungsfälle `P01-NT-008-A/B/C` in `PHASE_ACCEPTANCE_TESTS.md`.

## YYSCC-FND-009 – Offene Distribution ohne kommerzielle Core-Gates

**P00-Verpflichtung:** Open-Source-Distribution ohne versteckte Produktabonnements  
**P00-Akzeptanz:** Kein Tarif-, Quota- oder Account-Gate im Core  
**P00-Negativfall:** Prüfung nur mit Zahlung möglich  
**Normativer P01-Contract:** `P01-BC-009`.

### Normative Auslegung
Das Projekt ist als vollständig unabhängige Open-Source-Komponente geplant. Core-Funktion, Laufstatus, normative Requirement-Coverage und Dateireport dürfen nicht von Zahlung, Tarif oder zentralen Credits abhängen. Die konkrete Lizenz ist noch nicht gewählt und bleibt separates, vor Public Release zu erfüllendes Governance-Gate.

### Positive Vertragsszenarien

1. Core-Funktionsablauf startet ohne Bezahldienst.

2. Dass ein optionaler externer AI-Dienst Kosten verlangt, wird nicht zur Pflicht für den Offline-Core.

3. Repository-Veröffentlichung bleibt solange blockiert, bis der Owner Lizenz/IP/Rechte explizit freigibt.


### Vertragswidrige Gegenbeispiele

1. Core verlangt aktives Abo für lokalen Report.

2. Open Source wird nur behauptet, obwohl die konkrete Lizenz noch als final ausgegeben wird.

3. Ein Markenaccount ist Pflicht, um den Gate-Reducer aufzurufen.


### Verantwortungsübergang
P10 Distribution/Adapters, P11 Security; Repository-Owner bearbeitet Lizenzfreigabe vor Veröffentlichung.


### Abnahmeanker
`TEST-YYSCC-FND-009` plus drei differenzierte Szenarien `P01-AT-009-A/B/C` und die drei Ablehnungsfälle `P01-NT-009-A/B/C` in `PHASE_ACCEPTANCE_TESTS.md`.

## YYSCC-FND-010 – Beliebige Workspace-/Repository-Strukturen

**P00-Verpflichtung:** Keine feste Repository-Struktur als Framework-Pflicht  
**P00-Akzeptanz:** Pfade/Identität relativ zum deklarativen Workspace  
**P00-Negativfall:** Vorgeschriebene proprietäre Ordnerhierarchie  
**Normativer P01-Contract:** `P01-BC-010`.

### Normative Auslegung
Der Checker nutzt deklarative Workspace-Roots und logische Source-Referenzen. Git ist nur eine von mehreren Provenienzquellen; Archiv, Dateisystem-Snapshot oder ein adaptergebundener VCS können genutzt werden. Portierbare Identitäten dürfen nicht von einer privaten Ordnerhierarchie abhängen.

### Positive Vertragsszenarien

1. Ein entpacktes ZIP ohne `.git` kann als identifizierter Code-Snapshot verwendet werden.

2. Zwei Source-Roots lassen sich ohne globales Monorepo-Layout logisch erklären.

3. Report verweist auf portable relative Pfade statt irrelevante private Hostabsolutpfade.


### Vertragswidrige Gegenbeispiele

1. Core sucht ausschließlich in einem fixierten Firmen-Ordner.

2. Sämtliche Prüfungen benötigen Git HEAD.

3. Pfade außerhalb des freigegebenen Roots werden stillschweigend als gültige Source behandelt.


### Verantwortungsübergang
P02 URI/Source-Identität, P08 Fingerprint/TOCTOU, P11 Root-Sandbox.


### Abnahmeanker
`TEST-YYSCC-FND-010` plus drei differenzierte Szenarien `P01-AT-010-A/B/C` und die drei Ablehnungsfälle `P01-NT-010-A/B/C` in `PHASE_ACCEPTANCE_TESTS.md`.

## YYSCC-FND-011 – Normative Quellen von Beispielen/Empfehlungen unterscheiden

**P00-Verpflichtung:** Rein normative Anforderungen von Beispielen trennen  
**P00-Akzeptanz:** Manifest unterscheidet binding/advisory/examples  
**P00-Negativfall:** Beispiel wird unbemerkt zum Pflichtvertrag  
**Normativer P01-Contract:** `P01-BC-011`.

### Normative Auslegung
Nur von einem legitimen Owner freigegebene, eindeutig als bindend ausgewiesene Yin/Yang-Kriterien sind Pflicht. Beispiele, Kommentare, historische Hinweise, KI-Vorschläge und untergeordnete Inspirationsdokumente sind keine Norm. Unklare Klassifikation verlangt Owner-Klärung.

### Positive Vertragsszenarien

1. Ein Contract-Manifest kann `binding`, `advisory` und `example` unterscheiden.

2. Ein Codebeispiel erzeugt ohne expliziten Owner-Status kein verpflichtendes Prüfkriterium.

3. Widersprüchliche Klassifikation blockiert eine falsche Gate-Aussage.


### Vertragswidrige Gegenbeispiele

1. Ein Markdown-Beispiel wird ungefragt als MUST in den Coverage-Denominator aufgenommen.

2. Ein KI-Vorschlag wird ohne Owner-Sign-off zur normativen Policy.

3. Fehlende Norm-Autorität wird stillschweigend aus Projekt-Dateinamen abgeleitet.


### Verantwortungsübergang
P02 Schema/Normativität, P03 Requirement-Denominator, P07 Spec-Konflikte.


### Abnahmeanker
`TEST-YYSCC-FND-011` plus drei differenzierte Szenarien `P01-AT-011-A/B/C` und die drei Ablehnungsfälle `P01-NT-011-A/B/C` in `PHASE_ACCEPTANCE_TESTS.md`.

## YYSCC-FND-012 – Änderungskontrolle über Owner und Revisionen

**P00-Verpflichtung:** Änderungen nur versions- und ownerkontrolliert  
**P00-Akzeptanz:** Change Record referenziert beide Revisionen  
**P00-Negativfall:** Silent Rebaseline mitten im Prüflauf  
**Normativer P01-Contract:** `P01-BC-012`.

### Normative Auslegung
Der Checker prüft gegen eine feststehende Revision; Owner-kontrollierte Änderungen sind revisionsübergreifend transparent zu dokumentieren. Änderungen an Source, Spec und Policy dürfen nicht unbemerkt zu einem laufenden oder bereits abgeschlossenen Prüfresultat umgebogen werden. Ein Change Record legt Vorher/Nachher, Autorisierung und Neubewertungspflicht dar.

### Positive Vertragsszenarien

1. Akzeptierte Spec-Änderung referenziert vorherige und neue Revision und löst neuen Run aus.

2. Offene Owner-Freigabe belässt die alte Norm und blockiert vorzeitige Anwendung.

3. Ein altes PASS bleibt historisch, wird aber nicht als Beweis für den neuen Source-Scope angesehen.


### Vertragswidrige Gegenbeispiele

1. Coding-Agent darf Spec während des Checks umschreiben, bis PASS entsteht.

2. Ein alter Report wird auf einen neuen Commit umetikettiert.

3. Ein stilles Rebaseline aktualisiert die Gatebasis ohne Owner-Decision.


### Verantwortungsübergang
P02 Spec-/Baseline-Verträge, P04 Run-State, P08 Evidence-Revision, P09 Recheck.


### Abnahmeanker
`TEST-YYSCC-FND-012` plus drei differenzierte Szenarien `P01-AT-012-A/B/C` und die drei Ablehnungsfälle `P01-NT-012-A/B/C` in `PHASE_ACCEPTANCE_TESTS.md`.
