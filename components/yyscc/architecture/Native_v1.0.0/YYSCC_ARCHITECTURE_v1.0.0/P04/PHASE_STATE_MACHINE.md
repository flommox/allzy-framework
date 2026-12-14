---
phase: P04
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: GATE_ENGINE
---

# P04 – State Machine

## Run-State und logische Stufen sind verschiedene Begriffe
Die P00-Run-States sind `CREATED`, `PREFLIGHT`, `LOCKED`, `PLANNED`, `VERIFYING`, `EVIDENCE_VALIDATION`, `AGGREGATING`, `PASSED`, `BLOCKED`, `CANCELLED`. P04 darf diese Liste nicht umdefinieren. Die P00-Ausgabe `gate_status` ist unabhängig davon ausschließlich `PASS | BLOCKED`. Ein terminales `CANCELLED` serialisiert immer `gate_status=BLOCKED` plus `CANCELLED` als `block_reason`.

| Von | Zulässige Nachfolger | Notwendiger Guard |
|---|---|---|
| CREATED | PREFLIGHT, CANCELLED | gültiger run_id, Request verfügbar |
| PREFLIGHT | LOCKED, BLOCKED, CANCELLED | alle Pflichtchecks PASS für LOCKED |
| LOCKED | PLANNED, BLOCKED, CANCELLED | Digest-Tupel atomar gebunden |
| PLANNED | VERIFYING, BLOCKED, CANCELLED | geschlossene Pflichtmenge, gültiger DAG |
| VERIFYING | EVIDENCE_VALIDATION, BLOCKED, CANCELLED | Tasks abgeschlossen oder explizit blockiert |
| EVIDENCE_VALIDATION | AGGREGATING, BLOCKED, CANCELLED | qualifizierte Belege bewertet |
| AGGREGATING | PASSED, BLOCKED | deterministisches unveränderliches Urteil |
| PASSED, BLOCKED, CANCELLED | keine | terminal, immutable |

Eventstruktur: `run_id`, `sequence_no`, `from_state`, `to_state`, `occurred_at`, `reason_code`, `baseline_digest_ref`, `actor_class`. Sequence monoton; Events sind append-only mit eindeutigem Inhalt, jeder Zustandswechsel muss legal sein. Eine erneute Absendung desselben Event-IDs mit identischem Inhalt darf idempotent behandelt werden; widersprüchliche Duplikate sind Blocker. Replayed Terminal-Event darf keinen neuen Status erzeugen. Nach einem Restart erfolgt nur gesichertes Replay, **niemals** der Wechsel von terminal zu aktiv. Retry bedeutet neuer Run mit `parent_run_id`, nicht Wiederöffnung.

## Keine Scheinkausalität durch Parallelisierung
Ausführung darf Task-nah parallel sein. Run-State wechselt erst bei erfüllten Stage-Guards. Fataler Blocker kann früh terminieren; die Guard-Rücknahme von offenen Tasks muss sichtbar in State/Audit/Report eingehen. Completion-Timestamp beeinflusst keine Priorisierung von FAIL vs PASS.
