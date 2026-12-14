---
phase: P02
status: ARCHITECTURE_FINAL_FROZEN
version: 1.0.0
---
# P02 – Normative Verträge

Alle folgenden Verträge sind normative **Architektur**-Festlegungen für den späteren Checker. Sie verbürgen keine gegenwärtig vorhandene Runtime. P00 und P01 sind unverändert und gelten zusätzlich. Die Einzel-IDs sind die P02-Owner-Anker, nicht neue, übertragbare Code-Vertrags-IDs.

## P02-BC-001 · YYSCC-SPC-001 · Versionierter Baseline-Lock
Ein autorisierter Spec-Release muss Yin-Bytes, Yang-Bytes, Norminventar/SpecManifest, Scope-Vertrag und VerificationPolicy durch eigene Hashes und einen übergeordneten `BaselineLock` unveränderlich binden. Die Baseline ist vor einem autoritativen Prüflauf fixiert. Der `payload` enthält alle dafür nötigen Revisions- und Digest-Aussagen sowie einen dokumentierten, unveränderbaren Owner-/Trust-Entscheid. `lock_digest` ist SHA-256 der kanonischen Payloadbytes, nicht sein eigener Input. Keine zusätzliche Aufnahme einer Quelle unter demselben Lock ohne vollständige Neuberechnung. Werden Bytes nach Baseline-Erstellung verändert, muss der Checker den betroffenen Lauf als ungültig bzw. blockiert kennzeichnen; ein bereits vergangener PASS wird nicht auf eine andere Revision übertragen. Kein aktueller Git-Branchname ersetzt diese Bytebindung.

## P02-BC-002 · YYSCC-SPC-002 · Stabile eindeutige Contract-IDs
Eine Contract-ID benennt eine beständige semantische Verpflichtung und darf innerhalb eines aktiven Norminventars exakt eine Definition und `contract_revision` besitzen. Dasselbe ID-Token mit zwei verschiedenen Bedeutungen/Quellen/Revisionen im aktiven Scope erzeugt einen Konflikt. Semantische Revisionen verändern die Revisionsnummer, nicht still die ID. `supersedes`, `aliases` und `migration_from` werden in einem autorisierten Change-Protokoll deklariert, nicht anhand von Namensähnlichkeit geraten. ID-Parsing ist UTF-8/case-sensitive; ein Projekt kann URN oder URI nutzen, solange die gewählte Identifier-Norm im Manifest eindeutig ist. Legacy-IDs mit Versionssuffix benötigen für Umstellung einen expliziten Migrationsverweis; stummes Entfernen von Suffixen ist verboten.

## P02-BC-003 · YYSCC-SPC-003 · Yin-Intent und Yang-Norm
Für jeden im Inventar enthaltenen normativen Yin-Intent (MUST/MUST_NOT) existiert eine oder mehrere explizit autorisierte `yang_contract_ids`-Referenzen, deren Normanker im selben aktiven SpecManifest vorhanden sind. Ein Yin-Intent kann mehrere technische Normen adressieren, eine Norm mehrere Yin-Intents; die Kanten werden mit Typ `yin_to_yang`, Source-Revision und Owner-Metadaten geführt. Eine Referenz auf eine lediglich historische oder ausgeschlossene Yang-Norm erfüllt die Pflicht nicht. Nicht entscheidbare Mappings erzeugen `SPEC_GAP` für P03/P04. Neue normative Yin-Anforderungen dürfen nicht allein deshalb ignoriert werden, weil ihre Yang-Entsprechungen noch nicht geschrieben sind. Yang-exklusive technische Sicherheitsnormen sind nur bei eigenständiger normativer Autorisierung erlaubt.

## P02-BC-004 · YYSCC-SPC-004 · Vollständige technische Yang-Interpretierbarkeit
Ein Yang-Obligation-Record muss den unveränderten P00 Contract Anchor validieren und seine formalen Prüfaspekte entweder mit expliziter, typisierter `declaration` samt Verifikationsmethode ausfüllen oder mit `not_applicable` + überprüfbarer fachlicher Begründung kennzeichnen. Prüfaspekte: `config`, `state`, `input`, `result`, `schema`, `logic`, `error`, `transition`, `test`, `trace`, `security` und `pattern`, jeweils soweit für den Contract sinnvoll. Für harte Pflichtverträge darf eine erforderliche Kategorie nicht kommentarlos fehlen, leer, `TBD` oder `TODO` sein. Nichtformalisierbare Abschnitte sind dokumentierte `SPEC_GAP`s mit Owner-Klärung; eine KI-Erklärung ersetzt keine fehlenden Normfelder. Yang-Schemainhalte müssen eine deterministische Validierungsregel oder zulässige externe, revisionsgebundene Schema-URI besitzen, nicht bloß einen beschreibenden Namen.

## P02-BC-005 · YYSCC-SPC-005 · Normscope und Anwendbarkeit
Jede Pflicht enthält `modality`, logischen `scope`, definierte `applicability` und eine Autoritätsreferenz. `always` ist die explizite, vollständig angegebene Form; bedingte Geltung benötigt eine rein deklarative Predicate-AST mit validierten Variablen gegen einen geschlossenen `context_schema`-Katalog. Evaluation kann `IN_SCOPE`, `OUT_OF_SCOPE` oder `UNRESOLVED` ergeben. Unbekannte Variablen, fehlende Ownerentscheidung oder nicht erlaubte Operatoren werden **nicht** zu false/OUT_OF_SCOPE herabgestuft. Nur vollständig legitimiertes `OUT_OF_SCOPE` darf P03/P04 für `NOT_APPLICABLE` verwenden. Ein leerer gültiger Scope ist kein Release-PASS.

## P02-BC-006 · YYSCC-SPC-006 · Typisierte Schnittstellen
Wo eine Obligation konkrete Payloads, Zustände oder Konfigurationen regelt, werden typisierte, versionierte Schemas für die jeweils anwendbaren Kategorien `config`, `state`, `input`, `result` und Fehler/Übergänge referenziert. JSON Schema 2020-12 dient als universeller **Austauschprofilentwurf**, nicht als obligatorische Zielprojekt-Implementierungssprache. Externe Formate können über deklarierte Verifier-Profile und eigene Parseradapter eingebunden werden. Ein unbekanntes Payload-Schema darf nicht als unbeschränktes `any` akzeptiert werden; nicht deklarierte Eigenschaften unter Strict-Profil werden abgelehnt. Diskriminatoren, Required, Enums, Nullbarkeit, Grenzwerte und Seiteneffekte werden soweit relevant normiert. Fehlt ein anwendbares Schema, ist die Norm nicht ausreichend spezifiziert und wird nicht ersatzweise bewiesen.

## P02-BC-007 · YYSCC-SPC-007 · Schema-/Vertragsversionen strikt getrennt
Die Versionen `schema_version`, `contract_revision`, `manifest_revision`, `policy_revision`, `verification_profile_revision` sowie der `lock_digest` sind unabhängige Revisionsräume. Ein Parser kann ein Format rückwärtskompatibel lesen, ohne dadurch eine geänderte fachliche Norm wieder als bestanden auszuweisen. Schema-Major-Inkompatibilität erfordert Migration oder Blocker. Bei Normänderung muss eine neue Contractrevision mit Ownerentscheid erstellt werden; alle zur alten Revision gehörenden Proofs dürfen nicht ohne erneute zulässige Verifikation auf die neue Revision übertragen werden. Ein redaktioneller Bytewechsel ändert stets den Byte-Lock, selbst wenn die Bedeutung nach Ownerentscheidung gleich geblieben ist.

## P02-BC-008 · YYSCC-SPC-008 · Hash und Provenienz ≠ Authority
Jedes normative SourceArtifact deklariert Quelle, Digest, behaupteten Herausgeber/Owner und Trust-Methode. Eine bloße SHA-256-Summe beweist Integrität der vorliegenden Bytes, nicht den berechtigten Ersteller. Trust-Möglichkeiten sind z. B. explizit lokaler Owner-Trust, extern verifizierte Signatur oder vertrauenswürdiges Repository-Commit; sie werden nicht als globale Produktbindung vorgeschrieben. Ein `signature_present`-Boolean ohne Verifikation führt **nicht** zu `TRUSTED`. P08/P11 entscheiden über Trust-Policy, Schlüsselauswahl, Signaturprüfung und Replay-Sicherheit; P02 fordert nur die notwendige deklarative Information und den sicheren Blocker bei unbestätigter Provenienz.

## P02-BC-009 · YYSCC-SPC-009 · Docs-first, Owner-Freigabe und Handoff
Eine erkannte Lücke oder Widerspruch zwischen Yin und Yang wird als Spec-Finding an den zuständigen Contract Owner eskaliert, nicht durch automatische Änderung der Spezifikation kaschiert. Zulässiger Change-Prozess: Issue → betroffene Contracts/Quellen → begründeter Vorschlag → autorisierte Entscheidung → neue Revision/Lock → Reverification. Der Checker selbst ist Read-only. Ein Coding-Agent darf seine Codeänderung nicht zum Anlass nehmen, den Sollvertrag abzuschwächen. Ein zurückgewiesener, wartender oder unbestätigter ChangeRequest verändert den aktiven Normumfang **nicht**. P09 darf konkrete Korrekturhinweise liefern, die Autorität für Spec-Änderungen bleibt extern.

## P02-BC-010 · YYSCC-SPC-010 · Maschinenlesbare Invarianten und Fehlercodes
Eine technisch bindende Invariante muss Objekt-/Zustandskontext, Predicate-/Schema-/Verifier-Referenz, Geltungsbereich und erwartetes/prohibiertes Verhalten benennen. Error-Codes haben stabile IDs, Bedingungen, erlaubte und verbotene Outputs, Recoverability und zugeordneten Test-/Evidencebedarf. Reine Prosa ist als Ergänzung erlaubt, kann aber keinen maschinenbewiesenen Vertragszustand behaupten. Ein Requirement ist nur dann als prüfbar einzustufen, wenn seine formale Norm und sein gültiges Orakel die konkrete Eigenschaft abdecken. P05–P07 entscheiden über echte Prüfung/Beweisstärke; P02 legt den erforderlichen Input fest.

## P02-BC-011 · YYSCC-SPC-011 · Pattern nur bei normativer Wahl
Struktur- oder Architekturpattern dürfen nur dann als prüfverbindlich erscheinen, wenn ein vor dem Codecheck autorisierter Yang-Contract konkrete prüfbare Bedingungen dazu benennt. Allgemeine Beispiele wie Ports & Adapters, Actor oder Functional Core/Imperative Shell sind nicht global vorgeschrieben. Ein LLM, Adapter oder Checker darf während des Runs kein besser erscheinendes Pattern als neue Pflicht wählen. Wird ein Pattern gewechselt, ist zu prüfen, ob der freigegebene Contract semantisch geändert werden muss; die Entscheidung erfolgt im Change-Prozess und mit neuer Baseline. Stilpräferenz ohne verbindlichen Contract erzeugt höchstens informatives Feedback, niemals einen Hard-Fail.

## Querschnitt – Fehlerklassifikation für P02-Preflight
| Klasse | Bedingung | Owner/Weitergabe | Statuswirkung |
|---|---|---|---|
| SPEC_GAP | Fehlende Yin→Yang-Norm, fehlende Pflichtfelder, nicht spezifiziertes Orakel | Contract Owner | blockiert Autoritätsprüfung |
| SPEC_CONFLICT | Mehrdeutige ID/Revision, widersprüchliche normative Aussagen, unklare Authority | Contract Owner | blockiert |
| BASELINE_DRIFT | Bytes/Manifest/Policy stimmen nicht mit Lock überein | Baseline Publisher | Lauf invalidieren/blockieren |
| SCHEMA_INCOMPATIBLE | Format nicht verständlich oder Schema verletzt | Spec Publisher | blockiert, keine stillen Defaults |
| TRUST_UNVERIFIED | Herkunft/Signatur/Owner nicht zureichend bestätigt | Trust Owner (P08/P11) | blockiert strict |
| UNSUPPORTED_FORMALISM | Typisiertes Schema/Predicate/Verifier nicht verfügbar | Method-/Adapter-Owner | UNKNOWN, nicht PASS |
| NON_NORMATIVE | Beispiel/Notiz ausdrücklich kein Hard Gate | – | keine Pflichtzählung |

Diese Namen sind **Preflight-Klassen der Architektur**; der finale gemeinsame Runtime-Fehlerkatalog wird von P04/P08 konsolidiert. P02 darf keine konkurrierenden Gate-Status-Enume festlegen.
