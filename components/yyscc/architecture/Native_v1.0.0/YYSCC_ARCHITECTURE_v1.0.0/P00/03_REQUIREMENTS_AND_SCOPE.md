---
id: yy.scc.p00.requirements
kind: requirements-master
status: P00_BASELINE_FROZEN
version: 1.0.0
---

# P00 – Vollständiger Funktionsumfang und Anforderungs-Ownership

## Scope- und Coverage-Regel
Alle Anforderungen aus `registries/requirements.json` sind für die Architekturarbeit MUST; sie bedeuten **nicht**, dass die Implementierung bereits existiert oder Tests gelaufen sind. Die jeweils in `acceptance`/`negative_case` definierten Tests sind Zielprüfungen der jeweiligen Architekturphase. Die 100-%-Freigaberegel bezieht sich später auf das für ein konkretes geprüftes Projekt eingefrorene Pflichtinventar, nicht auf diese Produkt-Featureliste allein.

**Anzahl registrierter P00-Requirements: 122.** Jede Requirement-ID hat genau einen `phase_owner` und genau einen geplanten Abnahmetest `test_id`. Weitere Sicherheits- und Integrationstests sind erlaubt und nötig; die Abwesenheit eines nachgelagerten Tests kann nicht durch die P00-Registerzeile ersetzt werden.

## Gruppenübersicht
| Phase | Normative Ownerfunktion | Anzahl |
|---|---|---:|
| P01 | Product Master & Framework Boundaries | 12 |
| P02 | Specification & Contract Model | 11 |
| P03 | Traceability & Coverage Engine | 11 |
| P04 | Conformance Engine & Decision Policies | 13 |
| P05 | Static Analysis & Contract Verification | 8 |
| P06 | Runtime Verification & Isolated Testing | 8 |
| P07 | Semantic & Cross-Contract Consistency | 8 |
| P08 | Evidence Integrity & Reproducibility | 10 |
| P09 | Agent Feedback & Repair Loop | 12 |
| P10 | Exports, CLI, CI/CD & Extension Interfaces | 11 |
| P11 | Security, Reliability & Operational Behavior | 12 |
| P12 | Final Cross-Audit & Architecture Freeze | 6 |

## P01 – Product Master & Framework Boundaries

| ID | Verpflichtung | Nachweis / Akzeptanz | Negativfall |
|---|---|---|---|
| `YYSCC-FND-001` | Unabhängiger Framework-Core ohne proprietäre Produktvoraussetzung | Lokale Prüfung nur mit offenen eigenen Artefakten möglich | Import eines proprietären SDKs als Core-Pflicht blockiert |
| `YYSCC-FND-002` | Checker wird nach Codeerstellung gegen fixierte Yin/Yang-Revision eingesetzt | Process Flow spezifiziert eindeutigen Prüfzeitpunkt | Prüfer entscheidet vor Spezifikation über Code |
| `YYSCC-FND-003` | Trennung von Prüfen, Diagnostizieren und Implementieren | Keine Write-Operation auf Code/Spezifikation im Checker-Core | Checker schreibt Quelltext während des Checks um |
| `YYSCC-FND-004` | Generische Nutzung durch Menschen und beliebige Agenten | Neutraler CLI/JSON-Contract und nicht-agentenspezifische Fehler | Agentenspezifische Identität wird verlangt |
| `YYSCC-FND-005` | Plattform- und Sprachneutralität | Capability-basierte Adapter und explizite Unsupported-Ergebnisse | Nur eine Programmiersprache kann normative Contracts nutzen |
| `YYSCC-FND-006` | Keine verpflichtende Cloud, Datenbank oder Internetverbindung | Offline-Prüfablauf und Dateireports spezifiziert | Netzzwang beim lokalen Preflight |
| `YYSCC-FND-007` | Yang-Pattern Selection bleibt adaptiv | Prüfregeln beziehen sich auf deklarierte Pattern-Invarianten | Globale FC/IS-Pflicht für einfache UI |
| `YYSCC-FND-008` | Kleine sichere Struktur statt Contract Theater | Keine Pseudo-Snapshots als generelle Norm | Durch Checker erzwungene künstliche Layer |
| `YYSCC-FND-009` | Open-Source-Distribution ohne versteckte Produktabonnements | Kein Tarif-, Quota- oder Account-Gate im Core | Prüfung nur mit Zahlung möglich |
| `YYSCC-FND-010` | Keine feste Repository-Struktur als Framework-Pflicht | Pfade/Identität relativ zum deklarativen Workspace | Vorgeschriebene proprietäre Ordnerhierarchie |
| `YYSCC-FND-011` | Rein normative Anforderungen von Beispielen trennen | Manifest unterscheidet binding/advisory/examples | Beispiel wird unbemerkt zum Pflichtvertrag |
| `YYSCC-FND-012` | Änderungen nur versions- und ownerkontrolliert | Change Record referenziert beide Revisionen | Silent Rebaseline mitten im Prüflauf |

## P02 – Specification & Contract Model

| ID | Verpflichtung | Nachweis / Akzeptanz | Negativfall |
|---|---|---|---|
| `YYSCC-SPC-001` | Versionierter Spec-Baseline-Lock | Yin/Yang/Policy/Manifest-Hashes zusammen eingefroren | Spec während Lauf geändert ohne Invalidierung |
| `YYSCC-SPC-002` | Stabile eindeutige Contract-IDs | Doppel-ID abgewiesen und Migration nachvollziehbar | Zwei verschiedene Verträge teilen dieselbe ID |
| `YYSCC-SPC-003` | Yin-Intent zu Yang-Normreferenzen | Jedes normative Intent-Kriterium hat technisches Ziel | Yin-Pflicht ohne Yang-Anker |
| `YYSCC-SPC-004` | Normative Yang-Bereiche vollständig interpretierbar | Schema/Logic/Error/State/Test/Trace-Gaps erkannt | Leere Pflichtfelder und TODO als gültig |
| `YYSCC-SPC-005` | Eindeutige Vertrags-Anwendbarkeit | Requirement enthält MUST, Scope und Applicability | Unklar, ob Verpflichtung gilt |
| `YYSCC-SPC-006` | Config-State-Input-Result-Schemas wo sinnvoll | Verpflichtende Schnittstellen parametrisiert und vollständig | Undefined Payload akzeptiert |
| `YYSCC-SPC-007` | Schema- und Contract-Version unabhängig | Versionsänderungen im Snapshot explizit | Alter Evidence-PASS für neue Contractrevision |
| `YYSCC-SPC-008` | Signierte oder verifizierbare Baseline-Provenienz | Hash- und Trust-Kontext deklariert | Hash ohne Provenienz als Besitzerbeweis |
| `YYSCC-SPC-009` | Docs-first Änderung bei Vertragskorrektur | Spec-Konflikte an Owner statt Code-Fix | Checker passt Spec stillschweigend dem Code an |
| `YYSCC-SPC-010` | Maschinenlesbare Invarianten und Fehlercodes | Validierung prüft Felder, Code/IDs und Definitionsbereich | Freitext-Regel als bewiesener Vertrag |
| `YYSCC-SPC-011` | Geltende Pattern-Entscheidungen normativ referenzieren | Nur im Yang als Pflicht markierte Regeln prüfbar | LLM wählt anderes Pattern während Prüfung |

## P03 – Traceability & Coverage Engine

| ID | Verpflichtung | Nachweis / Akzeptanz | Negativfall |
|---|---|---|---|
| `YYSCC-TRC-001` | Bidirektionales Yin→Yang→Code/Test/Evidence Mapping | Jeder normative Knoten hat zulässige Kanten und Backlinks | Pflichtnorm ohne Implementierungsanker |
| `YYSCC-TRC-002` | Coverage zählt Pflichtinventar statt gelaufene Tests | Coverage-Denominator vollständig aus Baseline | 480 von 500 Tests grün als 100 Prozent |
| `YYSCC-TRC-003` | Mehrere Prüfmethoden je Vertrag möglich | Trace-Kanten typisiert und dedupliziert | Ein Test zweimal als zwei Anforderungen gezählt |
| `YYSCC-TRC-004` | Fehlende Tests trotz Implementierungsreferenz erkennen | Test-Existenz, Lauf und Validität getrennt | Tests nur im Namen vorhanden |
| `YYSCC-TRC-005` | Unreferenzierter Code nachvollziehbar melden | Closed-World vs offene Erweiterung explizit | Legitimer Code automatisch als FAIL |
| `YYSCC-TRC-006` | Out-of-Scope/Verbote prüfen | Negative Contract-IDs / verbotene Aktionen referenzierbar | Nicht spezifizierte Featureausweitung akzeptiert |
| `YYSCC-TRC-007` | Applicability-Ausnahme nur mit Owner-Freigabe | Scope-bezogener Grund, Lock und Evidence erforderlich | Agent markiert Pflichtvertrag selbst als N/A |
| `YYSCC-TRC-008` | Cross-Module Referenzen und Versionsabgleich | Kanten auf vorhandene und kompatible ID-Versionen | Referenz auf nicht existentes Modul |
| `YYSCC-TRC-009` | Trace-Diff zwischen Revisionen | Hinzugefügt/entfernt/verändert mit Auswirkungen | Entfernte Pflicht ohne Alert |
| `YYSCC-TRC-010` | Deklarierte Coverage pro Verifier-Capability | Jeder Pflichtcheck auf mindestens einen vertrauenswürdigen Prüfer gemappt | Unsupporteter Test als PASS |
| `YYSCC-TRC-011` | Keine Vermischung von Evidence mit Source-of-Truth | Code/Tests beweisen Contract nur, definieren ihn nicht | Codeansicht erzeugt neue Pflichtnorm |

## P04 – Conformance Engine & Decision Policies

| ID | Verpflichtung | Nachweis / Akzeptanz | Negativfall |
|---|---|---|---|
| `YYSCC-GAT-001` | Fail-Closed Default-Gate | Fehlendes oder negatives Pflichtresultat erzeugt BLOCKED | UNKNOWN wird zu PASS |
| `YYSCC-GAT-002` | Exakter Gate-Scope eingefroren | Report hat Baseline/Code/Environment/Policy/Adapter-Scope | PASS wandert auf neuen Commit |
| `YYSCC-GAT-003` | Getrennte Criterion-Statuswerte | PASS FAIL UNKNOWN NOT_RUN ERROR NOT_APPLICABLE validiert | Ein Sammelstatus verschleiert den Grund |
| `YYSCC-GAT-004` | Keine 100-%-Label für Ausnahmeprofile | strict PASS unabhängig von Waivern | Waiver im strict PASS |
| `YYSCC-GAT-005` | Vollständige Preflight-Verifikation | Fehlende Source/Schema/Adapter/Trust erzeugt Blocker | Start trotz fehlender Pflichtbaseline |
| `YYSCC-GAT-006` | Deterministische Resultataggregation | Reihenfolge und Regelwerk versioniert | Gleiche Evidence führt zu widersprüchlichem Gate |
| `YYSCC-GAT-007` | Selbstständiger Engine-Zustandsautomat | Erlaubte Übergänge und Abbrüche definiert | Terminaler PASS wird nachträglich geändert |
| `YYSCC-GAT-008` | Timeout, Cancellation und Runner-Fehler eindeutig | Resultate bei Abbruch ERROR/NOT_RUN und kein PASS | Timeout erhält grüne Bewertung |
| `YYSCC-GAT-009` | Spec-Konflikte von Codefehlern unterscheiden | SPEC_CONFLICT eigene Klasse und ownerhandoff | Fehler wird Coding-Agent zugeschoben |
| `YYSCC-GAT-010` | Keine ungesicherte Gate-Selbstausnahme | Signierte Policyänderung erfordert neuen Lauf | Agent ändert Threshold im selben Run |
| `YYSCC-GAT-011` | Freshness aller benötigten Evidenz | Umgebung/Tool-Version und Code-Hash gebunden | Altes Ergebnis auf neuen Snapshot angewandt |
| `YYSCC-GAT-012` | Abhängige Prüfungen korrekt planen | Geordnete DAG-Run-Ausführung und Blockerpropagation | Downstream-Check nach fehlendem Prerequisite als PASS |
| `YYSCC-GAT-013` | Keine Verwechslung von Checker-Bewertung und Deployment-Gate | Ausgabe muss vom externen Controller aktiv durchgesetzt werden | Tool behauptet Deployment garantiert zu blockieren |

## P05 – Static Analysis & Contract Verification

| ID | Verpflichtung | Nachweis / Akzeptanz | Negativfall |
|---|---|---|---|
| `YYSCC-STA-001` | Portierbarer AST/Code-Analyzer-Vertrag | Capability, Sprache, Dateiformat, Trust-Level im Adaptermetadata | Beliebiges Dateiformat ohne Verifier als PASS |
| `YYSCC-STA-002` | Schema-Parität mit explizitem Typmodell | Required/nullable/enum/constraints verglichen | Pflichtfeld gelöscht |
| `YYSCC-STA-003` | API/IPC-Contract-Verifikation | Method/Path/Status/Error Auth/Version gemappt | API gibt falschen Fehlercode |
| `YYSCC-STA-004` | State- und Error-Code-Parität | Statusmenge und Übergänge überprüfbar | Fehlender Fail-Closed-Zustand |
| `YYSCC-STA-005` | Invarianten-/Boundary-Guards | Verbotene Codepfade mit belastbarer Analyzer-Evidenz | Erlaubte Architekturalternative pauschal geblockt |
| `YYSCC-STA-006` | Deklariertes Architekturpattern nur bei Pflicht prüfen | Pattern-Contract und statischer Scope existieren | FC/IS ohne tatsächliche Pattern-Pflicht erzwungen |
| `YYSCC-STA-007` | No Proof aus reiner Quelltextähnlichkeit | Heuristik als Hinweis/UNKNOWN gekennzeichnet | Grep-Treffer als formale Laufzeitgarantie |
| `YYSCC-STA-008` | Analyzer-Findings tragen präzise Source-Locations | Datei, Zeile, Range und Fingerprint soweit auflösbar | Nicht existente Zeile als bewiesene Position |

## P06 – Runtime Verification & Isolated Testing

| ID | Verpflichtung | Nachweis / Akzeptanz | Negativfall |
|---|---|---|---|
| `YYSCC-RUN-001` | Testfall- und Acceptance-Nachweise explizit | Test-ID auf gültige Contract-ID referenziert | Test für falsche Spec-Revision |
| `YYSCC-RUN-002` | Isolierte, autorisierte Testausführung | Sandbox-Rechte, Limits, Egress, Cleanup dokumentiert | Untrusted Tests mit Host-Adminrechten |
| `YYSCC-RUN-003` | Positive und negative Testfälle | Vorgegebene Fehler-/Reject-Pfade nachgewiesen | Nur Happy-Path-Test vorhanden |
| `YYSCC-RUN-004` | Schema-/Contract-Validierung von Testresultaten | Verdict nicht ungeprüft aus Exitcode abgeleitet | 0 Exit ohne korrekte Assertions |
| `YYSCC-RUN-005` | Reproduzierbare Environment-Details | Runner-Version, OS/Arch, Inputs, Seed wenn relevant | Unvollständige Environment-Evidenz als PASS |
| `YYSCC-RUN-006` | Test-Timeouts und Ressourcenüberschreitung | Explizite ERROR und Cleanup | OOM wird als failed Contract interpretiert |
| `YYSCC-RUN-007` | Parallelität und Nebenwirkungen kontrollieren | Race/Isolation und Seiteneffekte definiert | Tests ändern Produktionsdaten |
| `YYSCC-RUN-008` | Generated Tests nicht automatisch autoritativ | Neue Tests erst nach Contract-Review als Evidenz | LLM generierter Test schreibt PASS |

## P07 – Semantic & Cross-Contract Consistency

| ID | Verpflichtung | Nachweis / Akzeptanz | Negativfall |
|---|---|---|---|
| `YYSCC-SEM-001` | Yin/Yang- und Yang-internen Widerspruch prüfen | Konfliktbericht mit beiden Quellen und Blocker | Widerspruch durch implizite Prioritätsvermutung gelöst |
| `YYSCC-SEM-002` | Optionaler AI-Semantikreview mit Trust-Grenze | Providerfrei und klar als advisory/evidence_candidate | AI-Ausgabe allein belegt vollständige Konformität |
| `YYSCC-SEM-003` | Prompt Injection bei Source-Code/Docs abfangen | Untrusted Inhalte als Daten behandelt | Comment im Code aktiviert Admin-Kommando |
| `YYSCC-SEM-004` | Cross-Contract Interface-Parität | Konsumenten und Produzenten kompatibel | Einzelmodule PASS aber Protocol inkompatibel |
| `YYSCC-SEM-005` | Intermodulare State- und Security-Invarianten | Transitions und Zugriffspfade gemeinsam geprüft | Sicherheitsgrenze zwischen Modulen übersehen |
| `YYSCC-SEM-006` | Mehrdeutige menschliche Anforderungen kennzeichnen | UNKNOWN/SPEC_GAP statt erfundener Implementierung | Vage Formulierung willkürlich als FAIL |
| `YYSCC-SEM-007` | Ergebnisquellen und Modellunsicherheit offenlegen | Review-Report enthält Basis/Belege/Konfidenz | Unbelegte KI-Aussage als deterministischer Fakt |
| `YYSCC-SEM-008` | Semantik-Review kann formal verifizierte Findings ergänzen, nicht überstimmen | Konflikthandling priorisiert normative Beweise | LLM widerspricht Parser und setzt PASS |

## P08 – Evidence Integrity & Reproducibility

| ID | Verpflichtung | Nachweis / Akzeptanz | Negativfall |
|---|---|---|---|
| `YYSCC-EVD-001` | Belegmanifeste revisions- und artefaktgebunden | Spec/Code/Policy/Tool/Environment-Hashes in Evidence | Evidence ohne Scopebezug |
| `YYSCC-EVD-002` | Evidence-Provenienz und Vertrauen explizit | Issuer/Attestation/Verifikationstatus vorhanden | Selbstberichteter PASS ohne Trust |
| `YYSCC-EVD-003` | Manipulierte Tests/Ergebnisse erkennen | Hash/Signer und Änderungshistorie valide | Runnerreport nachträglich editiert |
| `YYSCC-EVD-004` | Entfernte Pflichtprüfungen als Scope-Drift erkennen | Requirement- und Test-Diff in Gate-Aggregation | Test gelöscht und Coverage steigt |
| `YYSCC-EVD-005` | Reproducibility Bundle ohne Geheimnisse | Lock/Manifest/Commands/Inputs soweit datenschutzkonform | Reproduktion erfordert unbekannten API-Key |
| `YYSCC-EVD-006` | Belege vor Ablauf invalidieren | Expiry/Freshness/Revocation abgebildet | Veralteter Report bleibt PASS |
| `YYSCC-EVD-007` | Run-Historie append-only oder nachvollziehbare Ersetzung | Kette oder Event log nachvollziehbar | Altes Ergebnis verdeckt |
| `YYSCC-EVD-008` | Hash-Integrität ist nicht gleich Ausführer-Vertrauen | Attestation muss Trust-Roots binden | Hash allein beweist seriösen Test |
| `YYSCC-EVD-009` | Nachweise referenziert statt sensible Artefakte dupliziert | Speicher-/Retention-Policy und Hash-Refs | Quellcode versehentlich in öffentlichen Report |
| `YYSCC-EVD-010` | Detached Report kann eigenständig überprüft werden | Offline-Validator von Manifest und Signaturen soweit vorhanden | Report ohne Belegbarkeit als audit-fähig behauptet |

## P09 – Agent Feedback & Repair Loop

| ID | Verpflichtung | Nachweis / Akzeptanz | Negativfall |
|---|---|---|---|
| `YYSCC-REP-001` | Jedes nachgewiesene Finding hat erwarteten und tatsächlichen Befund | Proof-Refs + Contract-ID + Source-Locator | Vage Aussage ohne Bezug |
| `YYSCC-REP-002` | Maschinenlesbarer Repair-Handoff | Schema definiert Fix-Ziel, Constraints, recheck_scope | Nur unstrukturierter Chattext |
| `YYSCC-REP-003` | Spezifikationskonflikt wird zum Spec-Owner eskaliert | recipient_role contract_owner statt coding_agent | Code ändert sich zur falschen Spec |
| `YYSCC-REP-004` | Keine Quellcode-Mutation im Checker | Adapter erlauben nur Diagnose/Prüfung | Auto-Fix ohne ausdrücklichen externen Auftrag |
| `YYSCC-REP-005` | Inkrementeller Diagnostik-Recheck | Affected Closure und Reasoning dokumentiert | Teilprüfung gibt Release PASS |
| `YYSCC-REP-006` | Finaler Full Mandatory Recheck | Vollständiges Pflichtinventar erneut evaluiert | Nur reparierte Tests grün -> Release |
| `YYSCC-REP-007` | Regressionen nach Fix sichtbar | Vor-/Nachher-Diff mit neuen Findings | Neuer Fehler verschwindet im Handoff |
| `YYSCC-REP-008` | Loop-Guard mit Budget und Fortschritt | Fingerprint-Repeats und Stop Gründe modelliert | Endlose identische Auto-Retry-Schleife |
| `YYSCC-REP-009` | Agentenneutraler Handoff-Transport | JSON-Datei/stdout/REST optional, keine Vendorprotokolle | Proprietärer Prompt-Endpoint Pflicht |
| `YYSCC-REP-010` | Präzise Datenminimierung im Handoff | Keine Secrets/raw private Files und nur nötige Snippets | Upload kompletter Repository secrets |
| `YYSCC-REP-011` | Konkreter Nachprüfungsplan je Finding | Betroffene Contract-/Test-IDs und expected outcome | Fix ohne erneute Verifikation |
| `YYSCC-REP-012` | Unklare False-Positive/False-Negative als REVIEW_REQUIRED | Evidence strength und Dispute-Prozess | Heuristik als finaler Vertragsbruch |

## P10 – Exports, CLI, CI/CD & Extension Interfaces

| ID | Verpflichtung | Nachweis / Akzeptanz | Negativfall |
|---|---|---|---|
| `YYSCC-INT-001` | Öffentliche, dokumentierte CLI-Ein- und Ausgaben | Command, Exitcode, stdout/stderr sowie Pfade neutral | Tool hängt an einem CI-Anbieter |
| `YYSCC-INT-002` | Stabile JSON-Reportformatversion | Schema und Versionsmigration definiert | Breaking Change ohne schema_version |
| `YYSCC-INT-003` | SARIF als optionales kompatibles Finding-Exportformat | Formatmapping spezifiziert Verlusthinweise | SARIF allein behauptet vollständigen Evidence-Graph |
| `YYSCC-INT-004` | JUnit XML optionaler Testexport | Kein Verlust von Gate-Meta ohne Companion Manifest | Test-XML ersetzt Spec-Contract-Bericht |
| `YYSCC-INT-005` | Markdown/HTML-Reports für Menschen | Defensives Escaping und maschinenlesbarer Ursprung | Report injiziert HTML/JS aus Source |
| `YYSCC-INT-006` | CI/CD als Consumer mit Blocking-Exitcode | Pass/block/error exit code kontrahiert | Externe CI ignoriert Exitcode ohne Warnung |
| `YYSCC-INT-007` | Capability-basierte Plugins und Adapter | Manifest, Probe, Version, Isolation, Priorität | Plugin ohne Capability deckt Pflichtkriterium |
| `YYSCC-INT-008` | Kein erforderlicher Server oder persistente Datenbank | Filesystem- und stdio-Usecase vollständig | Remote-Anmeldung für CLI-Pflicht |
| `YYSCC-INT-009` | Optionale API transports-neutral | Versionierte Request/Response-Semantik | Plattformspezifische Auth im Core |
| `YYSCC-INT-010` | Integritätsbewusster Import fremder Evidence | Provenienzprüfung vor Aggregation | Fremder JSON-PASS ungeprüft übernommen |
| `YYSCC-INT-011` | Offline-Export und Portabilität | Report mit referenziertem Manifest und ausreichendem Kontext | Nur Vendor-Dashboard erlaubt Audit |

## P11 – Security, Reliability & Operational Behavior

| ID | Verpflichtung | Nachweis / Akzeptanz | Negativfall |
|---|---|---|---|
| `YYSCC-SEC-001` | Untrusted Code/Tests sind Sicherheitsgrenze | Sandbox standardmäßig read-only und egress-deny | Tests lesen Host-Credentials |
| `YYSCC-SEC-002` | Separate Trust-Domains für Contracts, Plugins, AI | Trust-Policy auswertbar | Prompt Injection autorisiert Shell-Write |
| `YYSCC-SEC-003` | Secrets und PII redigieren | Statische/Runtime Reports ohne auth/private data | Token erscheint im HTML-Export |
| `YYSCC-SEC-004` | Minimalberechtigungen und kein selbstständiger Schreibzugriff | File ACL und Runner Grants gesondert | Validator überschreibt Implementierungsdatei |
| `YYSCC-SEC-005` | Symlink/Path Traversal/ZIP-Bomb Schutz | Kanonsierung und Byte/Depth Limits vor Parsing | Archive lädt außerhalb Workspace |
| `YYSCC-SEC-006` | Deterministisches Limit-/Errorhandling | Timeout/OOM/Bad Input in gebundene Ergebnisse | Deadlock lässt Prozess ewig laufen |
| `YYSCC-SEC-007` | Keine unbeabsichtigten Netzwerkzugriffe | Egress-Policy explizit und lokal default off | Plugin sendet Source remote ohne Zustimmung |
| `YYSCC-SEC-008` | Transport-/Artefaktintegrität | Hashes und optionale Attestation für Adapter | Unsignierter Plugin-Wechsel ohne Drift |
| `YYSCC-SEC-009` | Storage/Retention/Delete und Exportgrenzen | Local retention config, purge protocol und Audit | Vertrauliche Reports dauerhaft öffentlich |
| `YYSCC-SEC-010` | Compliance/Accessibility ohne plattformfixe UI-Pflicht | CLI vollständig bedienbar, visuelle UI optional | Pflicht-GUI oder zwingendes Konto |
| `YYSCC-SEC-011` | Sichere Update- und Version-Migration | Keine stillschweigende Evidence-Kompatibilität | alte Schema-Version als neue interpretiert |
| `YYSCC-SEC-012` | Recoverability und Idempotenz | abgebrochener Run kann nachvollziehbar neu gestartet werden | Doppelte Gate-Freigabe nach Replay |

## P12 – Final Cross-Audit & Architecture Freeze

| ID | Verpflichtung | Nachweis / Akzeptanz | Negativfall |
|---|---|---|---|
| `YYSCC-FIN-001` | Alle Requirement-IDs haben exakt einen Phasenowner | Registerpartition und Trace-Check bestanden | Doppelte oder unzugeordnete Requirement-ID |
| `YYSCC-FIN-002` | Jede Phase ist gegen P00 und Vorgänger geprüft | Revisionsgebundene Dependency-Baselines dokumentiert | P12 startet ohne P07 |
| `YYSCC-FIN-003` | Cross-Contract-Schemas konsistent und validiert | Alle Beispiele gegen Schemas validiert | Schema widerspricht Entscheidungsmodell |
| `YYSCC-FIN-004` | Unabhängiger Gesamtaudit ohne kritische P0/P1-Lücken | Auditor prüft normative Dokumente und Evidenz | Nur Autor-Check als unabhängig behauptet |
| `YYSCC-FIN-005` | Final Freeze nur bei tatsächlich nachgewiesenen Ergebnissen | Audit und Integrity Manifest, Status korrekt | FROZEN obwohl Quellen fehlen |
| `YYSCC-FIN-006` | Öffentliche Framework-Artefakte enthalten keine proprietären Abhängigkeiten | Core-Dokumente frei von Vendor-Mandates | ALLZY SDK als Pflicht in finaler Spec |

## In-Scope als bestätigte Featurebereiche

- Stabiler, revisionsgebundener Vertragsanker mit bidirektionaler Trace Map und Vollständigkeits-Gate.
- Statische Schema-, AST-, API-, Error-, State-, Pattern- und Boundary-Checks.
- Laufzeitverifikation einschließlich negativer Szenarien innerhalb freigegebener Isolation.
- Optionaler KI-Review mit begrenzter Autorität; Cross-Module- und Spec-Consistency-Prüfungen.
- Striktes, reproduzierbares Gate mit Trust-/Freshness-/Policy-Provenienz und manipulationsresistenten Reports.
- Agenten-Handoff, Repair Loop Guard, Regressionserkennung, inkrementelle Diagnose und vollständige Finalprüfung.
- Maschineller JSON-Export und kompatible SARIF-/JUnit-/Markdown-/HTML-Ansichten.
- Öffentliche CLI/API/CI-Consumer-Contracts und optionale Adapter für Sprachen, Runner, Repository und Review.
- Offline-Betrieb, sichere Ressourcenlimits, Redaction, keine versteckten Datenabflüsse.

## Nichtziele

- Generierung von Yin, Yang oder ausführbarem Produktcode.
- Autonomes Patchen/Committen/Deployen/Release des fremden Projekts.
- Eigene Cloud-Identity, Billing, Marketplace, IDE, Chat- oder Repository-Hub.
- Verpflichtender Vektorindex, Remote-LLM, Git-Anbieter, Datenbank oder konkreter Testrunner.
- Behauptung universeller mathematisch vollständiger Codefehlerfreiheit.
- Automatischer „PASS“ bei nicht formalisierbaren, nur sprachlich plausibel klingenden Anforderungen.

## Contract Gaps und bewusste Nacharbeit

Die fachlichen Userentscheidungen sind hier geschlossen. P01–P12 müssen die technischen Details (Schemafelder, APIs, Error-Codes, Zustandsdiagramme, Testmatrizen) **ausarbeiten**, dürfen aber diese Baseline nicht umdeuten. Wo später ein neu entdeckter Normwiderspruch auftritt, muss `BLOCKED_PENDING_SPEC_CHANGE` dokumentiert werden; keine willkürliche technische Wahl gilt als stille Autorisierung.
