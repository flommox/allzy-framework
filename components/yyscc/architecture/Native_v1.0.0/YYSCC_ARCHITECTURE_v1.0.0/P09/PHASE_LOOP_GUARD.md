---
phase: P09
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
owner_scope: REPAIR
normative_scope: normative_loop_guard
---

# P09 – Loop Guard, Fortschrittsmessung und harte Abbruchkriterien

## 1. Endliche Budgets

Die projekt-/ownerautorisierte Policy definiert nichtnegative beziehungsweise positive Grenzen: `max_attempts`, `max_same_case_repetitions`, `max_no_progress_attempts`, `max_regressions_per_episode`, optional `max_elapsed_seconds` und `max_recheck_cost_units`. Es gibt **keine** verborgenen Cloud-/Tarifquoten, keinen unbegrenzten „auto retry“-Default. Fehlt für einen autonomen Repair-Loop eine gültige Policy, wird die Ausführung nicht gestartet (`CONFIG_REQUIRED`). Ein einmaliger manueller Handoff ist weiterhin möglich.

## 2. Fortschrittsdefinition

Fortschritt wird nur aus **echten, qualifizierten, vergleichbaren Vorher-/Nachher-Ereignissen** abgeleitet: weniger belegte Contract-Fails unter gleichbleibender Norm, höhere gültige Prüfabdeckung ohne neue kritische Regression oder ein dokumentierter abgeschlossener Spec-/Runner-Blocker. Reine Anzahl geschriebener Zeilen, modellgenerierte Zuversicht, wiederholte Quittungen oder unveränderte Reports sind kein Fortschritt.

## 3. Wiederholungserkennung

`case_key` basiert auf Vertrag/Klasse/normalisiertem Symptom/Geltung, `observation_digest` auf tatsächlicher Revision. Ein repeated `case_key` bei neuer Code-Revision zählt als Wiederholung, **auch wenn sich die genaue Source-Position verschiebt**. Ein wiederholter identischer Code-Hash mit neuen Handoffs ohne belegte Veränderung zählt als `NO_PROGRESS`. Kollisionsrisiken bleiben kontrolliert: Gruppe allein reicht nicht für finale Root-Cause-Gleichsetzung.

## 4. Abbruchkriterien und Priorität

| Stop-Code | Bedingung |
|---|---|
| `MAX_ATTEMPTS` | Gesamtbudget erschöpft |
| `SAME_FINGERPRINT_LIMIT` | gleiches Symptom oberhalb des Limits |
| `NO_PROGRESS_LIMIT` | wiederholt kein belegter Fortschritt |
| `REGRESSION_LIMIT` | zu viele neue Regressionen |
| `TIME_OR_COST_LIMIT` | explizite Zeit-/Kostenbegrenzung überschritten |
| `SPEC_DRIFT` | Basisbedingungen nicht mehr vergleichbar |
| `EVIDENCE_UNTRUSTED` | qualifizierter Entscheidungsbeleg fehlt oder wurde widerrufen |
| `MANUAL_STOP` | berechtigter externer Abbruch |

Bei mehreren gleichzeitig zutreffenden Gründen werden alle dokumentiert; Entscheidungspriorität: Trust-/Baseline-Sicherheit vor Budgetbequemlichkeit. Ein Stop ist terminal für die **Repair-Episode**, nicht für ein P04-Release-Run-Archiv. Nur eine neue, bewusst autorisierte Episode nach Korrektur der Ursache darf fortsetzen; die Historie bleibt lesbar.

## 5. State-Machine

```text
CREATED → READY → DISPATCHED → AWAITING_EXTERNAL_CHANGE → DIAGNOSTIC_RECHECK
                                     ↘ ESCALATED / STOPPED
DIAGNOSTIC_RECHECK → (PROGRESS → READY | NO_PROGRESS → READY | STOPPED)
DIAGNOSTIC_RECHECK → READY_FOR_FULL_VERIFICATION → FINISHED
```

`FINISHED` bedeutet hier Abschluss der **Repair-Episode**, nicht `PASS`. Ein `P04 FULL_RELEASE PASS` kann separat als Outcome referenziert werden, ist aber keine vom Loop Guard selbst erzeugte Entscheidung. Zustandsübergänge sind append-only mit Actor-/Zeit-/Runbezug und durch Policy begrenzt.
