# P06 – Normative Runtime Verification Contracts

## P06-RUN-001 — Test Cases, Acceptance Mapping & Binding

**P00 authority:** `YYSCC-RUN-001` (`MUST`, source `P00/registries/requirements.json`).

**Normative rule:** Die Runtime-Testplanung bindet jede prüfpflichtige P02-Yang-Verpflichtung an ihre P03-Inventar-, Criterion-, Verification- und Oracle-Identitäten, dieselbe P04-Run- und Baseline-Revision sowie einen eindeutigen versionierten Testfall. Definition, Freigabe, Einplanung, Ausführung und Prüfevidenz sind unterschiedliche Fakten. Fehlt eine geforderte Zuordnung, entsteht kein konformer Abschluss.

**Abnahmeinvariante:** Jeder gebundene Testfall besitzt gültige Revisionen, method=runtime, konkretes Oracle und nachvollziehbare positive/negative Test-IDs.

**Zurückzuweisender Negativfall:** Ein Test mit abweichender Spec-/Code-/Policy-Revision oder orphan criterion soll Release PASS liefern.

**Vertragsschnittstellen:** `PHASE_TEST_DEFINITIONS_AND_ORACLES.md`, `PHASE_DATA_SCHEMAS/runtime-test-definition.schema.json`, `PHASE_TRACEABILITY.json`; P02/P03/P04 sind die vorgelagerten Autoritäten und dürfen durch P06 nicht geändert werden.

**Architekturtests:** `P06-T-001-S01, P06-T-001-S02, P06-T-001-S03, P06-T-001-S04, P06-T-001-S05, P06-T-001-S06, P06-T-001-S07, P06-T-001-S08`. Positive Szenarien sind S01–S04, negative S05–S08. Alle acht Szenarien sind spezifiziert und **nicht** gegen einen produktiven Runner ausgeführt.


## P06-RUN-002 — Authorized Isolated Execution & Sandbox

**P00 authority:** `YYSCC-RUN-002` (`MUST`, source `P00/registries/requirements.json`).

**Normative rule:** Alle fremden Build-, Test- und Instrumentierungsprozesse laufen nur nach P04-Freigabe und präzise durchsetzbarer Least-Privilege-Policy. Fremdcode erhält keine Host-Admin-Rechte, Produktions-Credentials, unkontrollierte Netzwerkwege, Host-Schreibrechte oder dauerhafte Laufzeitprivilegien. Isolationstier, Gastprofil, Ressourcen-, Mount-, Egress-, Geräte- und Cleanup-Policy sind prüfbar.

**Abnahmeinvariante:** Vor Ausführung ist die verlangte Isolationstufe wirksam und verifiziert; unerfüllbare Policy führt blockierend zu ERROR/SECURITY_POLICY.

**Zurückzuweisender Negativfall:** Container ohne geeignete Isolation bekommt untrusted host-admin capability oder unerlaubtes Egress.

**Vertragsschnittstellen:** `PHASE_ISOLATION_AND_TRUST.md`, `PHASE_DATA_SCHEMAS/isolation-policy.schema.json`, `PHASE_TRACEABILITY.json`; P02/P03/P04 sind die vorgelagerten Autoritäten und dürfen durch P06 nicht geändert werden.

**Architekturtests:** `P06-T-002-S01, P06-T-002-S02, P06-T-002-S03, P06-T-002-S04, P06-T-002-S05, P06-T-002-S06, P06-T-002-S07, P06-T-002-S08`. Positive Szenarien sind S01–S04, negative S05–S08. Alle acht Szenarien sind spezifiziert und **nicht** gegen einen produktiven Runner ausgeführt.


## P06-RUN-003 — Positive, Negative & Integration Scenarios

**P00 authority:** `YYSCC-RUN-003` (`MUST`, source `P00/registries/requirements.json`).

**Normative rule:** Positive und negative Yin/Yang-Oracle-Szenarien sowie explizit erforderliche Modul-, API-, Timing-, State-, Race- und Fehlerpfade werden unabhängig von der Anzahl bereits vorhandener Tests geplant. Ein Negativtest ist bestanden, wenn die spezifizierte Zurückweisung exakt beobachtet wurde; ein bloßes Fehlschlagen des Testprozesses ist keine Erfüllung.

**Abnahmeinvariante:** Das autorisierte Inventar enthält sämtliche obligatorischen positiven und negativen Fälle oder explizit begründete, owner-autorisierte Ausnahmen.

**Zurückzuweisender Negativfall:** Ein Happy-Path-Test ersetzt geforderte Invalid-Input- und Failure-Szenarien.

**Vertragsschnittstellen:** `PHASE_TEST_DEFINITIONS_AND_ORACLES.md`, `PHASE_DATA_SCHEMAS/runtime-test-plan.schema.json`, `PHASE_TRACEABILITY.json`; P02/P03/P04 sind die vorgelagerten Autoritäten und dürfen durch P06 nicht geändert werden.

**Architekturtests:** `P06-T-003-S01, P06-T-003-S02, P06-T-003-S03, P06-T-003-S04, P06-T-003-S05, P06-T-003-S06, P06-T-003-S07, P06-T-003-S08`. Positive Szenarien sind S01–S04, negative S05–S08. Alle acht Szenarien sind spezifiziert und **nicht** gegen einen produktiven Runner ausgeführt.


## P06-RUN-004 — Result Validation & Oracle Evidence

**P00 authority:** `YYSCC-RUN-004` (`MUST`, source `P00/registries/requirements.json`).

**Normative rule:** Exitcodes, rohe Logs, Testframework-Behauptungen, Testprozess-Erfolg und Contract-Verifikation sind strikt getrennt. Das Ergebnis muss die konkrete Oracle-Assertion, Beobachtung, Zuordnung, Laufidentität und zulässigen Resultatstatus enthalten und schema-/semantikvalidiert sein. Untrusted Guest-Output ist keine eigene Vertrauensautorität.

**Abnahmeinvariante:** Ein qualifizierbarer PASS-Kandidat benötigt geprüfte Assertions des passenden Oracles, gültigen Test-Run-Kontext und Evidenzverweise; P08 prüft später Trust.

**Zurückzuweisender Negativfall:** Exitcode 0, null Assertions oder fremde Test-IDs werden als bestandene Implementierungsverifikation akzeptiert.

**Vertragsschnittstellen:** `PHASE_RESULTS_AND_EVIDENCE.md`, `PHASE_DATA_SCHEMAS/runtime-test-result.schema.json`, `PHASE_TRACEABILITY.json`; P02/P03/P04 sind die vorgelagerten Autoritäten und dürfen durch P06 nicht geändert werden.

**Architekturtests:** `P06-T-004-S01, P06-T-004-S02, P06-T-004-S03, P06-T-004-S04, P06-T-004-S05, P06-T-004-S06, P06-T-004-S07, P06-T-004-S08`. Positive Szenarien sind S01–S04, negative S05–S08. Alle acht Szenarien sind spezifiziert und **nicht** gegen einen produktiven Runner ausgeführt.


## P06-RUN-005 — Reproducible Environment & Inputs

**P00 authority:** `YYSCC-RUN-005` (`MUST`, source `P00/registries/requirements.json`).

**Normative rule:** Jede Runtime-Ausführung besitzt einen exakten, contentadressierten Code/Spec/Policy/Tool-/Test-/Environment-Snapshot, OS/Arch/Runtime/Runner-Version, Dependency-Bindings, Input-Fixtures sowie dokumentierte Seeds, Uhren-/Locale-/Zeitzonen-, Timing- und Netzwerkannahmen, soweit anwendbar. Nicht deterministische Tests benennen ihre Reproduzierbarkeitsgrenzen.

**Abnahmeinvariante:** Identischer Testbeleg lässt sich in seinem tatsächlichen Ausführungsuniversum eindeutig rekonstruieren oder die Abweichung wird explizit blockierend markiert.

**Zurückzuweisender Negativfall:** Ein Test ohne Tool-/OS-/Arch- oder erforderlichen Seed- und Dependency-Provenienz wird ohne Vorbehalt als PASS gewertet.

**Vertragsschnittstellen:** `PHASE_ENVIRONMENT_REPRODUCIBILITY.md`, `PHASE_DATA_SCHEMAS/runtime-environment.schema.json`, `PHASE_TRACEABILITY.json`; P02/P03/P04 sind die vorgelagerten Autoritäten und dürfen durch P06 nicht geändert werden.

**Architekturtests:** `P06-T-005-S01, P06-T-005-S02, P06-T-005-S03, P06-T-005-S04, P06-T-005-S05, P06-T-005-S06, P06-T-005-S07, P06-T-005-S08`. Positive Szenarien sind S01–S04, negative S05–S08. Alle acht Szenarien sind spezifiziert und **nicht** gegen einen produktiven Runner ausgeführt.


## P06-RUN-006 — Timeouts, Resource Breach & Cleanup

**P00 authority:** `YYSCC-RUN-006` (`MUST`, source `P00/registries/requirements.json`).

**Normative rule:** Runner messen Zeit-/Speicher-/CPU-/IO-/Storage-/Prozess-/Netzbudgets, definieren Abbruchpriorität und erzeugen bei technischem Ausführungsfehler ERROR mit aussagekräftiger Kategorie. OOM, Timeout, Runner-Disconnect oder Sandbox-Verletzung sind keine bewiesenen Contract-FAILs. Termination/Cleanup inkl. Kindprozessen und Ressourcen wird bestätigt oder als unvollständig blockiert.

**Abnahmeinvariante:** Jeder Budgetabbruch ist klassifiziert, nachweislich gestoppt oder als Cleanup-Unbekannt mit NO-GO geführt.

**Zurückzuweisender Negativfall:** OOM wird zu Vertrag verletzt umetikettiert, oder Zombie-Prozesse bleiben nach angeblichem PASS.

**Vertragsschnittstellen:** `PHASE_BUDGET_TIMEOUT_CLEANUP.md`, `PHASE_DATA_SCHEMAS/runtime-execution-record.schema.json`, `PHASE_TRACEABILITY.json`; P02/P03/P04 sind die vorgelagerten Autoritäten und dürfen durch P06 nicht geändert werden.

**Architekturtests:** `P06-T-006-S01, P06-T-006-S02, P06-T-006-S03, P06-T-006-S04, P06-T-006-S05, P06-T-006-S06, P06-T-006-S07, P06-T-006-S08`. Positive Szenarien sind S01–S04, negative S05–S08. Alle acht Szenarien sind spezifiziert und **nicht** gegen einen produktiven Runner ausgeführt.


## P06-RUN-007 — Concurrency & Side-Effect Control

**P00 authority:** `YYSCC-RUN-007` (`MUST`, source `P00/registries/requirements.json`).

**Normative rule:** Parallelität wird anhand deklarierter Isolationsdomäne, exklusiver Ressourcen, Lock-/Lease-Mechanik, Konfliktgruppen und Idempotenz geplant. Alle erzeugten Seiteneffekte sind kontrolliert, aufgezeichnet und vor Abschluss bereinigt. Kein Test darf produktive Daten, fremde Workspaces oder dauerhaft geteilte Zustände verändern. Race-/Störungstests laufen nur in explizit erlaubtem, temporärem Testuniversum.

**Abnahmeinvariante:** Konfliktbehaftete Tasks werden serialisiert oder nachweislich getrennt; Side-Effect-Inventar endet mit bestätigtem Cleanup.

**Zurückzuweisender Negativfall:** Zwei Tests schreiben dieselbe produktive Datenbank und reporten dennoch isolierten PASS.

**Vertragsschnittstellen:** `PHASE_CONCURRENCY_AND_SIDE_EFFECTS.md`, `PHASE_DATA_SCHEMAS/runtime-side-effect-ledger.schema.json`, `PHASE_TRACEABILITY.json`; P02/P03/P04 sind die vorgelagerten Autoritäten und dürfen durch P06 nicht geändert werden.

**Architekturtests:** `P06-T-007-S01, P06-T-007-S02, P06-T-007-S03, P06-T-007-S04, P06-T-007-S05, P06-T-007-S06, P06-T-007-S07, P06-T-007-S08`. Positive Szenarien sind S01–S04, negative S05–S08. Alle acht Szenarien sind spezifiziert und **nicht** gegen einen produktiven Runner ausgeführt.


## P06-RUN-008 — Generated Tests Have No Automatic Authority

**P00 authority:** `YYSCC-RUN-008` (`MUST`, source `P00/registries/requirements.json`).

**Normative rule:** Von KI oder anderen Generatoren vorgeschlagene Tests können als untrusted Vorschlag gespeichert werden; normative Oracles, Coverage und PASS-fähige Tests entstehen nur nach externer kontraktgebundener Prüfung und autorisierter, revisionsgebundener Freigabe. Testgenerierung darf weder fehlende Spec-Pflichten erfinden noch Prüfungen abkürzen.

**Abnahmeinvariante:** Nur freigegebene, gesperrte Tests aus autorisierten Quellen sind für den P04/P08-Evidencepfad qualifizierbar.

**Zurückzuweisender Negativfall:** Ein LLM erstellt einen test_pass=true-Report und zählt ihn ohne Review als Release-Nachweis.

**Vertragsschnittstellen:** `PHASE_GENERATED_TESTS_GOVERNANCE.md`, `PHASE_DATA_SCHEMAS/runtime-test-definition.schema.json`, `PHASE_TRACEABILITY.json`; P02/P03/P04 sind die vorgelagerten Autoritäten und dürfen durch P06 nicht geändert werden.

**Architekturtests:** `P06-T-008-S01, P06-T-008-S02, P06-T-008-S03, P06-T-008-S04, P06-T-008-S05, P06-T-008-S06, P06-T-008-S07, P06-T-008-S08`. Positive Szenarien sind S01–S04, negative S05–S08. Alle acht Szenarien sind spezifiziert und **nicht** gegen einen produktiven Runner ausgeführt.


## Cross-cutting invariant: scope-limited proof
P06 bewertet eine tatsächlich getestete, genau revisionsgebundene Teilmenge mit Oracle-Beweis. Weder 100 % ausgeführte Tests noch ein grüner Testframework-Report stellen alleine 100 % Yang-Konformität dar. Fehlende Abdeckung P03, unqualifizierte Evidenz P08 oder Policy-/Task-/Run-Konflikte P04 sind **strikte Blocker**.

## Conflict precedence
User/P00-Freeze → bindende frühere Phasen P01/P02/P03/P04 → P06-Owner-Verträge → spätere P07–P12-Ergänzungen. P05 ist ein bereits validiertes, informierendes Referenzpaket, normativ nicht P06-gating. Bei einem tatsächlichen upstream-Konflikt kein stillschweigender Text-Patch; dokumentierte Authority-Änderung und erneuter Phasenfreeze.
