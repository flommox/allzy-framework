---
id: ifa.p01.05
document_type: product_architecture
phase: P01
status: P01_DOCUMENTED_ARCHITECTURE
version: 1.0.0
p00_baseline_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
source_authority: P00_ARCHITECTURE_BASELINE_FROZEN
language: de
---

# P01.05 — Requirements-Baseline, Risikomodell und Qualitätsversprechen

## Normative Anforderungen und Phasenbindung

`P00_REQUIREMENTS.json` enthält **132** normative Requirements. P01 ist direkt Owner von `IFA-BAS-001..010`. Die übrigen **122** sind in P01 systemweit als Pflichtumfang gespiegelt, aber ihre technischen Detailentscheidungen gehören zu P02–P10. Keine dieser übrigen Anforderungen wird durch eine P01-Formulierung zu einer anderen Phase verschoben.

**P01 Owner-Requirements:**

| ID | Muss-Eigenschaft | Verbotener Gegenfall |
|---|---|---|
| IFA-BAS-001 | Unabhängig von Produkt, Cloud und KI-Provider | Cloud- oder Anbieterpflicht |
| IFA-BAS-002 | Open-Source und frei nutzbar, keine fremden Produktreferenzen | markengebundener Kernvertrag |
| IFA-BAS-003 | keine fremden Monetarisierungs-/Commercial-Gates | Tarif als Zugriffsbedingung |
| IFA-BAS-004 | keine heimliche Identity/Storage-Abhängigkeit | Pflicht-SaaS-Login/-DB |
| IFA-BAS-005 | keine KI-Inferenz in der Anwendung | versteckter Modellaufruf |
| IFA-BAS-006 | keine Agenten-/Coding-Ausführung | selbst ausgelöster Agentenjob |
| IFA-BAS-007 | keine Code-/Build-/Testausführung | exec-Button auf importiertem Code |
| IFA-BAS-008 | erlaubte lokale deterministische Prüf-/Paketierfunktionen | fälschlich als verbotene Ausführung behandelt |
| IFA-BAS-009 | keine vollständige IDE | Editor/Terminal als Kernpflicht |
| IFA-BAS-010 | keine zweite Memory-/Framework-Engine | paralleles semantisches Memory-System |

**Prüfpflicht:** Jeder direkte Owner-Requirement ist in `P01_REQUIREMENT_COVERAGE.json` mit Quelle, P01-Dokument und einem überprüfbaren P01-Test verknüpft. `P01_FEATURE_MATRIX.json` dokumentiert alle 12 Produktdomänen, während der vollständige 132er-Register die Gesamtpflichten phasentreu erhält.

## Qualitätsattribut Q01 — Reproduzierbarkeit

Gleiche Source-Bytes, freigegebene Planrevision und gewählte Format-/Profilrevision ergeben bei derselben definierten Materialisierung gleiche fachliche Nutzlast. Variierende ZIP-Metadaten dürfen nicht als fachliche Änderung erscheinen. P03/P08 legen Canonicalization und Hashregeln konkret fest.

## Q02 — Traceability

Für jede freigegebene Work Unit muss später eine durchgängige Kette zu Genesis-Anforderung, Modul-/Package-Owner, Yin/Yang, Implementation-Docs, Code-Return und externer Testevidenz rekonstruierbar sein. Fehlende Kanten dürfen nicht mit erfundenen Links verdeckt werden.

## Q03 — Evidenztreue

Datei gelesen, Handoff kopiert, Dokument syntaktisch validiert, inhaltlich reviewed, Work Unit akzeptiert und Release verifiziert sind **sechs** unterschiedliche Tatsachen. Kein Statusübergang darf eine stärkere Tatsache behaupten als die vorhandene Evidenz belegt.

## Q04 — Lokale Datenherrschaft

Import und lokales Journal funktionieren ohne Remote-Konto. Geheimnisse werden nicht als Klartext im ZIP/Prompt exportiert. Nutzer entscheidet über externe Transfers; keine Hintergrund-Synchronisation oder implizite Telemetrie.

## Q05 — Robustheit und Begrenzung

Beschädigte, zu große, doppelte oder unerwartete ZIP-Einträge werden vor aktiver Übernahme geprüft. Adapterausfälle isolieren sich vom Kern. Ergebnisse alter Revisionen werden nicht still überschrieben. P10 konkretisiert Threat Model, Safe Limits und Sicherheitsnachweise.

## Q06 — Bedienbarkeit und Inklusion

Manuelle Exporte/Imports sind erstklassig; Tastaturbedienung, klare Status- und Blockeranzeige, Screenreader-Fähigkeit und WCAG 2.2 AA werden für P02/P10 als Abnahmeziele dokumentiert.

## Produkt-Risikoübersicht

| Risiko | Auswirkung | Gegenmaßnahme im Produktvertrag | Owner |
|---|---|---|---|
| R01 Fachlich falsches Yin/Yang besteht Parser | Vermeintlich korrekt implementierter falscher Vertrag | Gate A verlangt Beleg/Review, `NEEDS_REVIEW` | P06 |
| R02 Fehlende Source-Slices im Handoff | Agent halluziniert oder überschreibt unbewusst | Source Manifest, Size/Completeness Gate | P04/P08 |
| R03 Dokumentenerstellung als App-KI missverstanden | ungewollte Runtime/Providerkosten | harte IFA-Grenze + UX-Text | P01/P02 |
| R04 Modellspezifische Docs divergieren | inkonsistente fachliche Anforderungen | gemeinsame AGENTS/CONTEXT/ACCEPTANCE, getrennte Prompts | P07 |
| R05 Git/Cloud/Adapter implizit Pflicht | Verlust Standalone | manuelle End-to-End-Abnahme | P08/P10 |
| R06 ZIP-Path Traversal/ZIP-Bomb | Datenverlust/Ressourcenerschöpfung | Quarantäne, Limits, sichere Prüfung | P10 |
| R07 Manuell abgehakt als Test-PASS | falsche Releaseaussage | getrennte Statusachsen, Evidence Gate | P03/P09 |
| R08 Stale Yang nach Codeabgabe | ungültige Docs/Implementierung | gerichteter Dependency-Impact | P03/P09 |
| R09 Tool-Erreichbarkeit als erfolgreiche Ausführung behauptet | Verlust Auditierbarkeit | Delivery vs. Processing getrennt | P08 |
| R10 Unterbestimmte App-Runtime-Technologie | vorgetäuschte Zielplattformgarantie | O-01 offen mit P02/P03-Owner | P02/P03 |
| R11 ungenügende externe Releaseevidenz | falsche Produktionsreife | Project Gate getrennt von Package Gate | P09/P10 |
| R12 unscharfe Rolle eines Drittadapter | verdeckte Agentenausführung | reine Transport-Capability, Consent, keine Privileges | P08/P10 |

Alle Einzelrisiken sind in `P01_RISK_REGISTER.json` maschinenlesbar geführt, mit Owner und Prüfkriterium. Das Register ist eine Architektur-Risikoanalyse, keine behauptete erfolgreiche Sicherheitsprüfung.
