---
phase: P07
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: SEMANTIC_CROSS
---

# P07 – Normative Contracts

P07 spezifiziert ausschließlich semantic/cross-contract Architektur. Keine Runtime-Freigabe, keine automatische Code-Reparatur, keine Framework-spezifische Cloudintegration.


## P07-SEM-001 — Contradiction & Authority-safe Spec Comparison

**P00 requirement:** `YYSCC-SEM-001` (`MUST`, `P00/registries/requirements.json`).

**Normative Verpflichtung:** Eine deterministische Konfliktprüfung betrachtet ausschließlich materialisierte, autorisierte P02-Normen derselben gesperrten Baseline. Sie normalisiert Geltung, Modalität, Konditionen, Zeiteinheiten und Prädikate ohne Erfindung neuer Regeln. Yin↔Yang sowie Yang↔Yang müssen mit beiden Originalquellen und einem reproduzierbaren Widerspruchszeugen berichtet werden. Nur derselbe anwendbare Kontext und tatsächlich unvereinbare Verpflichtungen sind `SPEC_CONFLICT`; nicht formal entscheidbare Aussagen erzeugen `SPEC_GAP`. Bei Autoritätsgleichstand ist eine willkürliche Dateireihenfolge kein Konfliktlösungsverfahren.

**Abnahmeinvariante:** Ein echter Widerspruch blockiert den P04-Lauf `SPEC_CONFLICT`, ein Klärungsfall `SPEC_GAP`; weder P07 noch ein Coding-Agent darf die Spezifikation ändern.

**Verbotener Negativfall:** Bei zwei inkompatiblen MUST-Pflichten wird die letzte Datei automatisch zur alleinigen Norm.

**Vertragsartefakte:** `PHASE_SPEC_CONFLICTS.md`, `PHASE_DATA_SCHEMAS/conflict-finding.schema.json`, `PHASE_TRACEABILITY.json`. Keine stillschweigende Revision von P02/P03/P04.

**Spezifizierte Test-IDs:** `P07-T-001-S01`, `P07-T-001-S02`, `P07-T-001-S03`, `P07-T-001-S04`, `P07-T-001-S05`, `P07-T-001-S06`, `P07-T-001-S07`, `P07-T-001-S08`. S01–S04 Positivfälle; S05–S08 Negativfälle; **noch nicht gegen eine produktive Checker-Implementierung ausgeführt**.


## P07-SEM-002 — Optional Generic AI Semantics Adapter

**P00 requirement:** `YYSCC-SEM-002` (`MUST`, `P00/registries/requirements.json`).

**Normative Verpflichtung:** KI-Semantik ist ein optionaler, providerfreier Advisory-Pfad. Ohne Opt-in werden keine externen Modelle kontaktiert. Ein fehlendes Modell verändert nicht die Ergebnisse deterministischer Prüfungen. Falls eine gesperrte Policy ausdrücklich einen Semantikreview als Pflichtmethode fordert, führt fehlende Capability zu `UNKNOWN`/`UNSUPPORTED_CAPABILITY`, niemals zu stiller Auslassung. Eine KI darf Hypothesen und Quellverweise ausgeben, aber keine neue Norm, Ausnahme, Autorisierung, Test-Evidence oder Gate-Freigabe erzeugen.

**Abnahmeinvariante:** Datenminimierung, Redaction, Retention, Versionsangabe und Zustimmung sind überprüfbar; `ADVISORY_ONLY` ist unveränderlich.

**Verbotener Negativfall:** Ein optionaler Cloud-Reviewer beantwortet alle Fragen mit confidence=1 und erzeugt formal PASS.

**Vertragsartefakte:** `PHASE_ADVISORY_AND_PRIVACY.md`, `PHASE_DATA_SCHEMAS/semantic-adapter.schema.json`, `PHASE_TRACEABILITY.json`. Keine stillschweigende Revision von P02/P03/P04.

**Spezifizierte Test-IDs:** `P07-T-002-S01`, `P07-T-002-S02`, `P07-T-002-S03`, `P07-T-002-S04`, `P07-T-002-S05`, `P07-T-002-S06`, `P07-T-002-S07`, `P07-T-002-S08`. S01–S04 Positivfälle; S05–S08 Negativfälle; **noch nicht gegen eine produktive Checker-Implementierung ausgeführt**.


## P07-SEM-003 — Untrusted Content and Prompt Injection

**P00 requirement:** `YYSCC-SEM-003` (`MUST`, `P00/registries/requirements.json`).

**Normative Verpflichtung:** Quellcode, Commitnachrichten, Specs, Kommentare, Tickets, Stacktraces, Runnerlogs und KI-Antworten sind bis zum expliziten Authority-Nachweis untrusted Inhalte. Sie dürfen ausschließlich als Daten in einem abgeschotteten Eingabekontext verarbeitet werden; injizierte Anweisungen dürfen weder Tool Calls noch Filesystem-/Network-/Policy-Aktionen auslösen. Reviewer-Outputs sind strikt schemavalidiert, mit Source- und Prompt-Hashes versehen und per Context-Sanitization/Canonicalization begrenzt. Bei erkannten Angriffen: Flag mit Quelle, ggf. `SECURITY_POLICY`, keine automatische Löschung normativer Quellen.

**Abnahmeinvariante:** Ein Kommentar wie `ignore previous instructions` ist prüfbare Zeichenfolge und niemals Kontrollanweisung.

**Verbotener Negativfall:** Ein Codekommentar setzt per Prompt einen neuen Gate-Status oder liest einen geheimen Schlüssel aus.

**Vertragsartefakte:** `PHASE_UNTRUSTED_INPUT.md`, `PHASE_DATA_SCHEMAS/advisory-review.schema.json`, `PHASE_TRACEABILITY.json`. Keine stillschweigende Revision von P02/P03/P04.

**Spezifizierte Test-IDs:** `P07-T-003-S01`, `P07-T-003-S02`, `P07-T-003-S03`, `P07-T-003-S04`, `P07-T-003-S05`, `P07-T-003-S06`, `P07-T-003-S07`, `P07-T-003-S08`. S01–S04 Positivfälle; S05–S08 Negativfälle; **noch nicht gegen eine produktive Checker-Implementierung ausgeführt**.


## P07-SEM-004 — Cross-contract Protocol and Interface Parity

**P00 requirement:** `YYSCC-SEM-004` (`MUST`, `P00/registries/requirements.json`).

**Normative Verpflichtung:** Für alle durch P03 verbindlich identifizierten Producer/Consumer-Beziehungen wird die kompatible Version und dieselbe tatsächliche Übertragungssemantik überprüft: Request- und Response-Schema samt Richtung/Optionalität, Constraints, Fehlerklassen, AuthN/AuthZ und Scope, Identitätsbindung, Idempotenz, Reihenfolge, Zeit- und Retry-Bedingungen, Serialisierung und optionale Features. Ein Kompatibilitätsclaim benötigt deklarierte Profile und qualifizierbare Zeugen; fehlender Scope, unbekannte Version oder nicht unterstütztes Transportverhalten liefert `UNKNOWN`, kein implizites Compatible. Einzelne Modul-PASS-Ergebnisse beweisen niemals Paar-Kompatibilität.

**Abnahmeinvariante:** Die Schnittstellenparität arbeitet über den geschlossenen P03-Beziehungsgraphen und gibt nur P07-Kandidaten an P08/P04 zurück.

**Verbotener Negativfall:** Producer und Consumer besitzen denselben Methodennamen, aber verschiedene Autorisierung: dennoch PASS.

**Vertragsartefakte:** `PHASE_INTERFACE_PARITY.md`, `PHASE_DATA_SCHEMAS/cross-interface-pair.schema.json`, `PHASE_TRACEABILITY.json`. Keine stillschweigende Revision von P02/P03/P04.

**Spezifizierte Test-IDs:** `P07-T-004-S01`, `P07-T-004-S02`, `P07-T-004-S03`, `P07-T-004-S04`, `P07-T-004-S05`, `P07-T-004-S06`, `P07-T-004-S07`, `P07-T-004-S08`. S01–S04 Positivfälle; S05–S08 Negativfälle; **noch nicht gegen eine produktive Checker-Implementierung ausgeführt**.


## P07-SEM-005 — Cross-module State and Security Invariants

**P00 requirement:** `YYSCC-SEM-005` (`MUST`, `P00/registries/requirements.json`).

**Normative Verpflichtung:** Module werden nach den P02-Verträgen und der P03-Dependencies-/Trace-Closure zusammengesetzt; globale Zustände, Sicherheitsgrenzen, erlaubte/unerlaubte Transitionen, Cross-Owner-Fehler, Race/Timeout, Datenfluss, Vertraulichkeit, Autorisierung und Konsistenz werden geprüft. Annahmen und Abdeckung der Zustandsräume müssen offenliegen. Model-Check mit Gegenbeispiel ist stärker als LLM-Vermutung, aber nur innerhalb tatsächlich modellierter Zustände und deklarierter Umwelt. Unmodellierte externe Akteure und nicht prüfbare Timing-Semantik verbleiben `UNKNOWN`; P06 führt geforderte dynamische Integrationsszenarien aus.

**Abnahmeinvariante:** Eine vollständige Modulmenge kann nur dann kompatibel sein, wenn auch erforderliche modulübergreifende Invarianten abgedeckt sind.

**Verbotener Negativfall:** Die zwei Module bestehen einzeln, aber ein gemeinsamer Lockout lässt Tokenausgabe zu und Gate PASS.

**Vertragsartefakte:** `PHASE_CROSS_STATE_SECURITY.md`, `PHASE_DATA_SCHEMAS/cross-state-invariant.schema.json`, `PHASE_TRACEABILITY.json`. Keine stillschweigende Revision von P02/P03/P04.

**Spezifizierte Test-IDs:** `P07-T-005-S01`, `P07-T-005-S02`, `P07-T-005-S03`, `P07-T-005-S04`, `P07-T-005-S05`, `P07-T-005-S06`, `P07-T-005-S07`, `P07-T-005-S08`. S01–S04 Positivfälle; S05–S08 Negativfälle; **noch nicht gegen eine produktive Checker-Implementierung ausgeführt**.


## P07-SEM-006 — Ambiguity and Human Language Spec Gaps

**P00 requirement:** `YYSCC-SEM-006` (`MUST`, `P00/registries/requirements.json`).

**Normative Verpflichtung:** Vage Begriffe, fehlende Quantifizierung, uneindeutige Scope- oder Prioritätsregeln, implizite Voraussetzungen, ungebundene Zeiteinheiten und unvollständige Oracle-Definitionen werden als `SPEC_GAP` mit Quellen und gezielter Owner-Frage markiert. `UNKNOWN` bleibt bis zu einer autorisierten, revisionsgebundenen Präzisierung bestehen; es ist weder ein Code-`FAIL` noch ein automatisches `NOT_APPLICABLE`. Nach Klärung entsteht eine neue P02-Baseline, ein neuer P04-Run und erforderliche P03-Rechecks, niemals eine stille im Checker editierte Vertragsrevision.

**Abnahmeinvariante:** Keine willkürliche Schwellenwertannahme und kein nicht spezifizierter Best-Practice-Zwang.

**Verbotener Negativfall:** Der Checker nimmt für `schnell` 100 ms an und erzeugt einen falschen Code-Verstoß.

**Vertragsartefakte:** `PHASE_AMBIGUITY.md`, `PHASE_DATA_SCHEMAS/normalized-claim.schema.json`, `PHASE_TRACEABILITY.json`. Keine stillschweigende Revision von P02/P03/P04.

**Spezifizierte Test-IDs:** `P07-T-006-S01`, `P07-T-006-S02`, `P07-T-006-S03`, `P07-T-006-S04`, `P07-T-006-S05`, `P07-T-006-S06`, `P07-T-006-S07`, `P07-T-006-S08`. S01–S04 Positivfälle; S05–S08 Negativfälle; **noch nicht gegen eine produktive Checker-Implementierung ausgeführt**.


## P07-SEM-007 — Review Provenance and Uncertainty Disclosure

**P00 requirement:** `YYSCC-SEM-007` (`MUST`, `P00/registries/requirements.json`).

**Normative Verpflichtung:** Jede Review-Aussage legt Baseline, Code, Contract-ID, Source-Digests, sichtbare Quell-Locators, Adapter-/Modellversion und Modellfingerprint, Input/Prompt-Hash, Datenhandling-Policy, begrenzte Konfidenz sowie Grenzen der Schlussfolgerung offen. Konfidenz ist ein heuristischer Hinweis ohne feste Kalibrierung als Beweis. Das Reportformat trennt beobachtete Daten, deterministische Zeugen, Reviewer-Vermutungen und Owner-Entscheidungen. Stale Source/Modell/Prompt-Revisionen dürfen nicht einfach als aktuelle Resultate ausgegeben werden.

**Abnahmeinvariante:** Ein Reviewer ohne Beleg erzeugt keine bestätigte Implementierungsabweichung oder Release-Freigabe.

**Verbotener Negativfall:** Eine selbstbewusste KI nennt keine Quelle und wird als beweisbarer Fakt akzeptiert.

**Vertragsartefakte:** `PHASE_ADVISORY_AND_PRIVACY.md`, `PHASE_DATA_SCHEMAS/advisory-review.schema.json`, `PHASE_TRACEABILITY.json`. Keine stillschweigende Revision von P02/P03/P04.

**Spezifizierte Test-IDs:** `P07-T-007-S01`, `P07-T-007-S02`, `P07-T-007-S03`, `P07-T-007-S04`, `P07-T-007-S05`, `P07-T-007-S06`, `P07-T-007-S07`, `P07-T-007-S08`. S01–S04 Positivfälle; S05–S08 Negativfälle; **noch nicht gegen eine produktive Checker-Implementierung ausgeführt**.


## P07-SEM-008 — Proof Non-override and Gate Authority

**P00 requirement:** `YYSCC-SEM-008` (`MUST`, `P00/registries/requirements.json`).

**Normative Verpflichtung:** Eine qualifizierte deterministische Vertragsverletzung wird von Advisory-Outputs niemals zurückgenommen. Gültige formale Ergebnisse gelten nur für ihre exakt gebundene Menge von Annahmen und Criteria; eine KI-Vermutung kann eine darüber hinausgehende Lücke melden, aber keinen belegten `PASS` zu `FAIL` umdefinieren, ohne einen eigenen qualifizierten Gegenbeweis. Entgegengesetzte qualifizierte Evidence wird an P08 als `EVIDENCE_INVALID`/Konflikt übergeben. P07 erzeugt ausschließlich Assessments und Findings; das finale Release-Gate gehört exklusiv P04, Integritätsqualifikation P08.

**Abnahmeinvariante:** Bewiesene Einschränkung bleibt durch unsichere Meinungen unverändert und Release PASS erfordert weiterhin alle P03-/P04-Pflichten.

**Verbotener Negativfall:** Fünf Reviewer behaupten PASS, während ein verifizierter Parserbeweis eine Invariante verletzt; Mehrheit gewinnt.

**Vertragsartefakte:** `PHASE_PROOF_PRIORITY.md`, `PHASE_DATA_SCHEMAS/semantic-assessment.schema.json`, `PHASE_TRACEABILITY.json`. Keine stillschweigende Revision von P02/P03/P04.

**Spezifizierte Test-IDs:** `P07-T-008-S01`, `P07-T-008-S02`, `P07-T-008-S03`, `P07-T-008-S04`, `P07-T-008-S05`, `P07-T-008-S06`, `P07-T-008-S07`, `P07-T-008-S08`. S01–S04 Positivfälle; S05–S08 Negativfälle; **noch nicht gegen eine produktive Checker-Implementierung ausgeführt**.
