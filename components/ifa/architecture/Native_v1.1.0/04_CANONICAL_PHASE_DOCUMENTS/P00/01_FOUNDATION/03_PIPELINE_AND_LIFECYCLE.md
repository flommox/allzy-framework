---
id: ifa.p00.03_pipeline_and_lifecycle
title: "P00.03 — Kanonische Pipeline, Arbeitszustände und Freigabegrenzen"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.03 — Kanonische Pipeline, Arbeitszustände und Freigabegrenzen

## A. Methodik (unverändert)

`GENESIS → SEGMENTATION → MODULARIZATION → SPECIFICATION [YIN/YANG] → EXECUTION`.

Genesis ist menschlich-/KI-geführte Ausarbeitung in **einem externen KI-Produkt** und liefert ein Master Document / Genesis Compact. Segmentation identifiziert Topics/Blocks/Project Tree ohne bereits endgültig alle Module zu fixieren. Modularization fixiert Module/Submodule/Ownership/Abhängigkeiten. Specification macht erst danach Yin/Yang. Execution ist externe Umsetzung aus freigegebenen Verträgen. Ein früheres Einzelprojekt verwendete eine abweichende Benennung/Reihenfolge von Segmentierung und Modularisierung; für die Application gilt die aktuelle aus Framework-Architektur und explizitem Gespräch: **erst Segmentierung, dann Modularisierung.**

## B. Bedien- und Handoff-Fluss

| Schrittnummer | Aktivität | App tut | Externer Agent tut | Prüfgate/Abschluss |
|---|---|---|---|---|
| 01 | Projekt-Onboarding / Genesis-Start | Prompts und Modellprofil/Plattformauswahl, Export | Genesis-Prompt annehmen | `HANDOFF_READY` |
| 02 | Externe Genesis | Rücklauf erwarten, ZIP sicher importieren, Quellen prüfen | Genesis ausarbeiten | `GENESIS_SOURCE_VERIFIED` |
| 03 | Segmentation | Quelle + Auftrag als Prompt-/ZIP-Handoff; Ergebnis indexieren | Topic-/Block-Struktur erstellen | `SEGMENTATION_REVIEWED` |
| 04 | Modularization | Kontext + Grenzen + Auftrag, Ergebnis prüfen | Module, Submodule, Ownership & Dependencies erstellen | `MODULE_PLAN_APPROVED` |
| 05 | Specification packages | source-bound Yin/Yang Prompt-Handoffs materialisieren | Yin und Yang schreiben (ggf. zwei Agentenstufen) | `SPEC_IN_REVIEW` |
| 06 | Gate A | strukturelle, grafische, source-coverage und belegte Reviewchecks | bei Fehlern Vertrag korrigieren | `SPEC_APPROVED` oder `REPAIR_REQUIRED` |
| 07 | Implementation-doc packages | freigegebene Vertragsinhalte + AGENTS/CONTEXT/ACCEPTANCE-Auftrag als Handoff | drei Dokumente fachlich erstellen | `DOCS_IN_REVIEW` |
| 08 | Gate B | Pflichtdateien, Work Units, Ownership, Akzeptanzabdeckung prüfen | korrigiert fehlende oder fehlerhafte Docs | `IMPLEMENTATION_PACKAGE_APPROVED` |
| 09 | Execution Handoffs | pro Aufruf **genau eine** Work Unit, ggf. modellspezifischen Prompt, manifestierter Export | Code schreiben, externe Tests ausführen | `IMPLEMENTATION_RETURNED` |
| 10 | Gate C | statische Konformität, Dateimapping, Tests/Evidenz und Abhängigkeiten validieren | bei Blockern überarbeitete Ergebnisse liefern | `WORK_UNIT_ACCEPTED` / `REPAIR_REQUIRED` |
| 11 | Package close | alle benötigten Work Units + Handovers + Gates aggregieren | keine App-Ausführung | `PACKAGE_ACCEPTED` |
| 12 | Gesamtabnahme | Cross-Package-Nachweise und externe Integrations-/Releaseprüfungen einfordern | Integrations-/Runtime-Evidenz extern erstellen | `PROJECT_ACCEPTED` nur bei belegten Kriterien |

**Keine stillen Sprünge:** Direkte Execution aus einer unbestätigten Genesis ist blockiert. Yin/Yang ohne Moduleigentümer und Template nicht genehmigt. Die drei Dokumente dürfen nicht automatisch von der App geschrieben werden. Ein Package-Status kann nicht `APPROVED` werden, solange Pflicht-Work-Units oder abhängige Gate-Revisionsprüfungen offen sind.

## C. Handoff-State-Machine

`DRAFT → READY → EXPORTED → AWAITING_RESULT → RETURN_RECEIVED → VALIDATING → {PASSED|FAILED|NEEDS_REVIEW|BLOCKED} → {APPROVED|REPAIR_REQUESTED|RETRY}`.

- `READY`: alle Inputs und Vorlagen vorhanden und deren Hash eingefroren.
- `EXPORTED`: tatsächlicher Download/Copy/Dispatch wurde im lokalen Journal festgehalten; App behauptet keine Zustellung/Agentenannahme.
- `AWAITING_RESULT`: manueller Rücklauf möglich; keine externen Polling-Pflichten.
- `RETURN_RECEIVED`: unveränderte Bytes in Quarantäne, Rücklaufzuordnung noch nicht zwingend bestätigt.
- `VALIDATING`: lokale sichere Checks; weder Code ausführen noch Netzaufruf.
- `PASSED`: alle **belegbar prüfbaren** Checks erfolgreich; kann wegen fehlender semantischer Abnahme in `NEEDS_REVIEW` übergehen.
- `FAILED`: definierter zwingender Check nicht erfüllt; Korrekturbericht.
- `BLOCKED`: Pflichtquelle/Template/Dependency/Evidenz/Integrität fehlt; **nicht** dasselbe wie fehlgeschlagener Code.
- `APPROVED`: ausdrückliche Freigabe des berechtigten Menschen oder autoritativ definierte Policy; Quelle/revision/belegter Prüfbericht eingefroren.
- `REPAIR_REQUESTED`: Korrektur-Handoff trägt Originalreferenzen und Defektliste, darf unbetroffene freigegebene Bereiche nicht überschreiben.

Unerlaubte Übergänge: `DRAFT→APPROVED`, `AWAITING_RESULT→APPROVED`, `FAILED→APPROVED`, `STALE→APPROVED`, `BLOCKED→PASSED`, `manual_checked→technical_evidence_pass`.

## D. Semantisch getrennte Statusachsen

1. `work_status`: unstarted/in_progress/returned/completed (Arbeitsfortschritt).
2. `verification_status`: not_checked/blocked/failed/needs_review/passed (tatsächliche Prüfung).
3. `approval_status`: not_submitted/pending/approved/rejected/revoked (Freigabe).
4. `freshness_status`: current/stale/superseded (Quellbezug).
5. `delivery_status`: prepared/copied/downloaded/dispatched/acknowledged_unknown (nur Transport, keine Agentenausführung behaupten).

**Manuell abgehakt** aktualisiert Arbeitsfortschritt, niemals allein `verification_status` oder `approval_status`. Jeder Statuswechsel braucht Actor, Timestamp, Reference, vorherige/nächste Werte und Cause. Reimport von alter Revision erzeugt neue Candidate-Revision oder stale reject, ohne aktuellen Nachweis zu ersetzen.

## E. Recovery, Invalidation, Parallelität

- Neue Genesis-Revision invalidiert abgeleitete Segmentation/Module und deren Yin/Yang-/Docs-/Code-Gates **für die betroffenen Scopes**, nicht blind sämtliche anderen. Automatischer Impact-Graph nur bei vollständiger, expliziter Traceability; sonst `NEEDS_REVIEW_SCOPE_UNKNOWN`.
- Neue Yang-Revision invalidiert Work Units/Docs/Code-Gates des betreffenden Vertragsbereichs; `accepted` ist kein ewiger Zustand.
- Unabhängige Pakete dürfen parallel manuell extern bearbeitet werden, falls `depends_on` erfüllt; zusammenlaufende parallele Änderungen mit Revision-/Ownership-Konflikt blockieren Freigabe.
- Import/Export ist atomar/rollback-fähig; Abbruch führt nicht zu halben Freigaben. Nutzer kann erneut einreichen, ohne unveränderte Originale zu verlieren.
- Projektabschluss verlangt übergreifende Integrationsevidenz, auch wenn alle Module lokal `PASSED` besitzen.

## F. Quick Decision Graph

```
Do the trusted source inputs and templates exist?
  no  -> BLOCKED_SOURCE_INCOMPLETE
  yes -> Can a focused, model-formatted handoff be produced?
           no  -> BLOCKED_PROFILE_OR_SIZE
           yes -> External agent returns artifact
                    invalid ZIP/ID/source -> QUARANTINE_OR_REJECT
                    contract checks fail  -> REPAIR_HANDOFF
                    checks pass but semantic coverage uncertain -> NEEDS_REVIEW
                    scoped verification and approval pass -> NEXT_STAGE
```
