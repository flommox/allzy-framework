---
phase: P09
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
owner_scope: REPAIR
normative_scope: normative_regression_handling
---

# P09 – Korrektur-Diffs, neue Regressionen und Flaky-Evidenz

## 1. Vergleichsbasen

Jeder `RepairDiff` vergleicht exakt bezeichnete vorherige und nachfolgende P04-Reports. **Gleiche Spezifikations- und Policy-Baseline** ist Voraussetzung für einen simplen Code-Regression-Vergleich. Bei legitimer Spec-/Policy-Änderung wird `REBASELINE_REQUIRED` mit explizitem Migrationsvergleich gemeldet, nicht so getan, als wären beide Testinventare identisch.

## 2. Ergebnismatrix

| Vorher → Nachher | Kategorie | Folge |
|---|---|---|
| `FAIL→PASS` mit gültiger Evidence | `RESOLVED_CANDIDATE` | Finaler Full Check bleibt verpflichtend |
| `FAIL→FAIL` gleicher Symptom-Key | `PERSISTENT` | Loop-Guard prüft Fortschritt |
| `PASS→FAIL` | `NEW_REGRESSION` | neuer Blocker, Handoff mit eigener ID |
| `NOT_RUN/UNKNOWN→PASS` | `NEWLY_VERIFIED` | nur bei aktueller Evidence; nicht automatisch „Fix“ |
| `PASS→NOT_RUN/UNKNOWN/ERROR` | `LOST_COVERAGE` | blockieren und Ursache klassifizieren |
| zusätzliche neue Pflichtanforderung | `INVENTORY_CHANGED` | P02-/P03-Rebaseline und Full Check |
| widersprüchliche qualifizierte Evidence | `EVIDENCE_CONFLICT` | an zuständigen Reviewer/Operator |
| intermittierende identische Tests | `FLAKY_OR_NONDETERMINISTIC` | Repro-Plan und Ungewissheit |

## 3. Vollständigkeit

Der Diff muss die gesamte Vereinigung relevanter Before/After-Contract-IDs und Änderungen der Geltung/Inventar-/Methodenbasis umfassen. Neue Fehler dürfen nicht unter einem „vorherige Fehler weg“-Summary verschwinden. Ein `old.case_key==new.case_key` darf auf Wiederauftreten hindeuten, ersetzt aber keine Witness-Prüfung. Hash-/Test-Drift vor der Auflösung führt zu `BASELINE_DRIFT` und blockierter Triage.

## 4. Risiko-Berechnung

`risk_delta` ist ein transparentes, policygesteuertes Diagnosesignal (z. B. neue Security-Fehler schwerer als reine Dokumentationsverletzung). Es darf weder Gate-Verpflichtungen reduzieren noch P04-Kriterien in „non-critical“ abstufen. Eine Reparatur kann zwar weniger Findings besitzen, aber trotzdem schlechter geworden sein, wenn sie eine kritische Regression verursacht.

## 5. Wiedervorlage

Ein vollständiger Diff ist selbst ein neuer unveränderlicher Record mit `before_report_id`, `after_report_id`, `before_code_digest`, `after_code_digest`, `baseline_diff`, `entries`, `unmatched`, `limitations`. Er referenziert echte P04/P08-Nachweise und benennt Diagnostik- oder Release-Modus der Reports, damit Teilergebnisse nicht als Vollabdeckung dargestellt werden.
