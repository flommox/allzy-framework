---
id: ifa.p05.08
phase: P05
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04
requirement_anchors: IFA-GEN-008
language: de
---

# P05.08 — Modularization Handoff

**Normstatus:** Verbindlicher P05-Architekturvertrag; kein implementiertes System und keine autorisierte KI-Ausführung. P00 ist unveränderliche höhere Quelle, P01–P04 sind konsumierte, nicht überschreibbare Vorphasen.


## 1. Zeitpunkt und Autorität
Nur nach akzeptierter Segmentation erstellt die Application einen `MODULARIZATION_TASK`-Handoff. Autorisierte Source Inputs: eingefrorene Genesis, freigegebene Segmentation, offene Boundary Notes und Projektkonfiguration. Externer Agent bildet Module und Submodule; App formatiert und übergibt die Aufgabe ohne eigene Modellrechnung.

## 2. Pflichtoutput
`P05_MODULARIZATION_PLAN` mit `modules[]`, `submodules[]`, `scope_ownership[]`, `dependency_edges[]`, `coverage[]`, `open_issues[]`. Pro Modul: stabile ID, Ziel/Zuständigkeit, `owned_scope_ids[]`, `excluded_scope_ids[]`, `source_block_ids[]`, `dependencies[]`, `consumes_contracts[]`, `provides_contracts[]`, `risk_flags[]`, `source_snapshot_id`, `decision_status`. Pro Submodul analog Parent-ID und engerer Scope. Nicht allein der Dokumentname bestimmt die fachliche Boundary.

## 3. Anweisungen an externen Agent
- Keine neue funktionale Anforderung/Plattform/Runtime erfinden.
- Jeden `CONFIRMED_SOURCE`-Scope einem eindeutigen Primary Owner oder expliziten Entscheidungseintrag zuordnen.
- Supporting/Consumer-Rollen dürfen keine normative Ownership beanspruchen.
- Schnittstellen/Abhängigkeiten nur aus Quelle oder nachvollziehbarer struktureller Ableitung; technisch noch offene Entscheidungen markiert lassen.
- Widerspruch zu Genesis (z. B. nicht unterstützte Plattform) als Issue ausgeben, nicht lautlos reparieren.
- Cross-cutting Security/Privacy nicht automatisch als „separates Projekt“ auslagern.

## 4. App-Checks
Schema-/ID-/Hashprüfung, Elternhierarchie, Quellzuordnung, Duplicate-Owner-Check, Scope-Exclusion, Vertragskanten, Dependency-Zyklus und Änderungsimpact. Semantisch sinnvolle Modulgrenzen und fehlende Anforderungen bleiben Human-/externer Review; automatische PASS-Aussage nur für deterministisch belegte Checks.

## 5. Handoff-Freiheit
Für kleines Projekt kann ein Modell wenige Module liefern, für großes viele; künstliche Mindestanzahl ist unzulässig. Die App darf weder Modulzahl aus Seitenumfang ableiten noch einen „optimalen“ Stack festlegen. Falls mehr Kontext als das konfigurierte Zielmodell erlaubt, Handoff nach belegbaren Source-Slices aufteilen; die Gesamtplan-Integration bleibt eigenständiger Prüfschritt.

## 6. Übergabe an Planungsphase
Akzeptierter Modulplan macht `MODULE_PLAN_APPROVED` möglich, erzeugt aber keine automatisch freigegebenen Yin/Yang-Dokumente und keine verbindlichen Work Units. Der Package-Plan kann als nächster separater externer Auftrag angefordert werden.
