# Master


## Auftrag, harte Grenzen und Ergebnis
P06 spezifiziert die dynamische Nachweisschicht des eigenständigen Yin/Yang Spec-to-Code Conformance Checkers. Nach Fertigstellung von Quellcode und Festlegung der P02-Spezifikationsrevision können beliebige geeignete Laufzeitprüfungen gegen klare Yang-Verpflichtungen durchgeführt und deren technische Ergebnisse erfasst werden. P06 ist **Architekturdokumentation, keine Checker-Implementierung**: Die beiliegenden Python/JSON-Validatoren testen ausschließlich synthetische Verträge der Architektur, nicht reale Produkte, Sprachen oder Sandbox-Sicherheit.

P06 muss die verbindlichen P00-Requirements `YYSCC-RUN-001..008` vollständig abdecken. P00 und P01 definieren Portabilität, Open Source, Unabhängigkeit; P02 spezifiziert normative Oracles und Baseline-Lock; P03 spezifiziert gesamten Pflichtumfang, Methodenbedarf, Traceability; P04 besitzt die einzige aggregierende Release-Entscheidung und den prüflaufgebundenen Task-DAG. P05 ergänzt statische Erkenntnisse, ist aber keine harte P06-Laufzeitvoraussetzung, denn P05/P06/P07 dürfen nach P04 parallel ausgearbeitet werden. P08 übernimmt abschließende Evidence-Integrität/Trust; P09 Korrektur-Handoffs; P10 öffentliche CLI/Exports; P11 Security-Gesamtmodell; P12 globaler Cross-Audit.

### In Scope
- Testdefinitions- und Oracle-Binding an P02/P03, inklusive Positiv-, Negativ-, Integrations- und zustandsbezogener Fälle.
- Neutrale Runner-Capability und Run-Plan mit konkreten Sandbox-, Ressourcengrenzen-, Genehmigungs- und Parallelitätsprofilen.
- Kontrollierte Ausführung auf einer isolierten, dokumentierten Testumgebung; sichere Ein-/Ausgabe und referenzierbarer Guest-/Runner-Ausführungskanal.
- Rohbeobachtung, Assertion-Auswertung, Fehlerklassifikation und technische Candidate Evidence, getrennt von finaler P08-Evidenzqualifizierung und P04-Freigabe.
- Snapshot-/Fixture-/Seed-/Toolchain-Provenienz, Timeout/OOM/Cleanup, Side-Effect-Ledger, reproduzierbare und nicht reproduzierbare Fälle.
- Ausdrücklich nicht autoritative generierte Tests, Review- und Freigabeprotokoll.
- Vollständige Status-, Ablauf-, Negativtest- und Abgrenzungsverträge.

### Out of Scope
Keine eigene Coding-Engine, Codeänderung, Spec-Mutation, Zwangsnutzung einer Sprache oder eines Frameworks, keine universelle Turing-vollständige formale Verifikation, keine gemeinsame Cloud, keine proprietäre Authentisierung, keine autonome KI-Autorisierung, keine Sonderrechte für ALLZY/OWNZY. Keine Datenbankpflicht. P06 erteilt niemals selbst `RELEASE_PASS`, verändert keine P04-Gate-Policy und erklärt keinen unsicheren `process`-Runner zum sicheren Multi-Tenant-Isolationsmechanismus.

### Verarbeitungskette
`P04 StagePlan(RUNTIME_CHECKS)` → `P02/P03 Lock & TestInventory` → `CapabilityMatch` → `AuthorizationPreflight` → `Resource & Isolation Provision` → `Input Snapshot/Fixture Setup` → `Execution` → `Controlled Oracle Evaluation` → `Output/Evidence Capture` → `Child Termination & SideEffect Cleanup` → `Result Candidate` → `P08 Evidence Qualification` → `P04 Criterion Aggregation`.

### Unverhandelbare Invarianten
1. Keine dynamische Prüfung ohne gültige P04-Autorisierung, positive effektive Isolationsprüfung und passende unveränderliche Baseline.
2. Run, Spec/Code/Policy/Test/Environment-Digests sind durchgängig dieselben; bei Drift `ERROR`/`UNKNOWN`, nie stilles Rebinding.
3. Ein Prozess-Exitcode darf nicht die Assertion-Prüfung ersetzen; Gastcode kann seine eigene Freigabe nicht autorisieren.
4. `PASS` als Runtime-Outcome ist nur ein **Candidate**, kein P04-Release. P08 qualifiziert seine Integrität.
5. `TIMEOUT`, `OOM`, `RUNNER_DISCONNECT`, `ISOLATION_BREACH` sind technische `ERROR`-Klassen; ein beobachteter und glaubwürdig beweisbarer Contract-Verstoß ist `FAIL`.
6. Fehlende Mandatory-Tests oder nicht autorisierte Generierungen bleiben in P03/P04 als `NOT_RUN`/`UNKNOWN` blockierend.
7. Jeder Test und jedes Tool respektiert `least privilege`, Offline-Fähigkeit sofern das Projekt dies vorsieht und keinerlei nicht freigegebene Auswirkungen auf Host/Produktion.

### Phase Deliverable
Die Phase besteht aus normativen P06-Contracts, Detaildokumenten, vollständigem Requirement-Crosswalk, 64 geplanten Positiv-/Negativtests, JSON-Schemas, synthetischen Fixtures, Reproduzierbarkeits-/Security-Grenzen, Embedding aller P00–P05 ZIPs und einem verifizierbaren Archivmanifest. Release-Titel **`ARCHITECTURE_FINAL_FROZEN`** beansprucht ausschließlich den ausgearbeiteten Architektur-Scope.
