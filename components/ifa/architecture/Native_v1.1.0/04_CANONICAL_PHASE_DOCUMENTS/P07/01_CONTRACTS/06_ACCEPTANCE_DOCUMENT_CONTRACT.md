---
id: ifa.p07.06
phase: P07
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06
requirement_anchors: [IFA-DOC-003, IFA-DOC-007]
language: de
---

# P07.06 — ACCEPTANCE_DOCUMENT_CONTRACT

**Geltungsbereich:** Verbindlicher Architektur- und Übergabevertrag. Keine tatsächliche IFA-Implementierung, KI-Inferenz, Codeausführung oder erfolgreiche produktive Dokumentenabnahme wird behauptet. Bei Widerspruch haben P00 und die jeweils zuständigen P01–P06-Verträge Vorrang; eine neue normative Produktentscheidung darf P07 nicht stillschweigend setzen.

## Bedeutung
`ACCEPTANCE.md` ist die **nachweisbare Definition of Done** aus den approved Package-Slices und Completion Signals. Sie darf keine neuen Produktfunktionen erfinden und keine source-backed Testpflichten entfernen. `ACCEPTANCE.md` verspricht auch keine bereits ausgeführten Tests: Eine Testanforderung ist eine **Soll-Bedingung**, ein späterer Testbericht ist Evidenz.

## Mindeststruktur
- `Package Acceptance`: alle Pflicht-Units, prerequisites, Handoffs, keine Ownership-Drift, source-backed Architektur-/Sicherheitsinvarianten, erforderliche Tests/Evidenz und Abschlussbedingungen.
- `Per Work Unit Acceptance`: für jede Unit ID und Name, Completion Signal(s), `required_test_refs[]`, Testkategorien falls Quellvertrag, Vorbedingungen, `Consumes`/`Provides`, Must-Not-Change, Output-Handoffs und eindeutige PASS-/FAIL-/UNVERIFIED-Kriterien.
- `Cross-Package Acceptance`: vorgelagerte und nachgelagerte Handovers, ohne die Implementierung noch nicht fälliger Folge-Packages künstlich zum Pflichtkriterium zu machen.
- `Failure / Recovery Acceptance`: ausschließlich notwendige Fehlerszenarien, Wiederaufnahme- und Idempotenzregeln aus Quelle.
- `Security / Compatibility Acceptance`: nur vorhandene Security-, Datenschutz-, Offline-, Plattform-/Kompatibilitäts-Anforderungen.
- `Final Gate`: erwartete/akzeptierte Unit-Anzahl, prerequisite/evidence/test/invariant/ownership/architecture-Flags, `source_snapshot_ref`, `open_blockers[]` und gültige Proofrefs.

## Coverage- und Testmatrix
Für jede `work_unit_id` ist eine Relation zu `completion_signal_refs[]` und `required_test_refs[]` erforderlich. Fehlende Tests in einem quellenbelegten `required_test_refs[]` sind `FAILED`; zusätzliche frei erfundene Tests, die neue Produktpflichten erzwingen, sind ebenfalls `FAILED`. Tests dürfen zusätzlich als freiwillige **nicht-normative** Vorschläge gekennzeichnet sein, aber niemals heimlich DoD erweitern. Acceptance muss für jede Unit nachprüfbar ermitteln können, welche externe Evidence später P09 erfordert.

## Final-Gate-Daten
Ein maschinenlesbares Final-Gate-Template mit `UNIT_IDS_EXPECTED`, `UNIT_IDS_ACCEPTED`, `REQUIRED_TESTS_STATUS`, `HANDOFFS_STATUS`, `SOURCE_FRESHNESS` und `OWNERSHIP_INTACT` ist erlaubt. Im Docs-Bundle werden diese Felder **nur als spätere Erfüllungsbedingungen** definiert; ihr Status darf vor der realen P09-Implementierung nicht auf bestanden gesetzt werden. Dokumentations-Gate B ist unabhängig davon, ob die späteren Tests tatsächlich ausgeführt wurden.

## Schutz vor Scheinkonformität
Unverifizierte Laufzeit-, Build- oder Integrationstests sind `NOT_RUN` / `UNVERIFIED`, nicht `PASSED`. Ein Modellbericht „alle Tests grün“ ist kein nachprüfbarer Beleg. Bei unklarer fachlicher Interpretation wird `NEEDS_REVIEW` statt angenommener Zustimmung verwendet. Ein manueller Checklistenhaken ersetzt keine Test-Evidenz. Die spätere P09-Codeprüfung und die übergreifende P10-Security-/Release-Grenze werden nicht in P07 vorweggenommen.
