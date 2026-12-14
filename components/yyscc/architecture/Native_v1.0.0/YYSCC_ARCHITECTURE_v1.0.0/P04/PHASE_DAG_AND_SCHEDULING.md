---
phase: P04
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: GATE_ENGINE
---

# P04 – Dag And Scheduling

## Stufen-DAG und Task-DAG
P00-Logik bleibt: REQUEST, PREFLIGHT, BASELINE_LOCK, TRACE_COVERAGE_PLAN, STATIC_CHECKS, RUNTIME_CHECKS, SEMANTIC_CROSS_REVIEW, EVIDENCE_VERIFY, MANDATORY_COVERAGE_AGGREGATE. Die Prüflogik nutzt Stufen als **logische** Grenzen. P05/P06/P07 können, wenn ihre Vorbedingungen erfüllt sind, parallel laufen; P08 benötigt ihre vollständigen und korrekt gebundenen Resultate; P04 entscheidet zuletzt. Eine optionale Semantik-/KI-Review ist kein zwingender Anbieter- oder KI-Aufruf.

Taskplan: eindeutige `task_id`, `stage`, `depends_on[]`, `criterion_ids[]`, `verification_ids[]`, `capability_ref`, `mandatory`, `status`; keine Selbstkante, keine fehlenden Referenzknoten, kein Zyklus, keine doppelte Task-ID. Jeder von P03 benannte Pflichtverifier muss in einer erreichbaren Task geplant oder als `UNSUPPORTED`/`NOT_RUN` Blocker dokumentiert sein. Übersprungene Tasks bleiben inventarisiert. Eine Task gilt nur nach qualifiziertem Oracle und vertrauenswürdiger Evidence als erfolgreich, nicht weil ihr Prozess mit Statuscode 0 endete.

## Schedulerregeln
1. Knoten sind startbar nur bei vollständiger Erfüllung der Prerequisites und erlaubter Execution.
2. `FAILED` prerequisite macht Abhängige `SKIPPED_PREREQUISITE` (P04 Stage-State), die betroffenen Criteria `NOT_RUN` und das gesamte Gate BLOCKED.
3. Fehler in optionalen Prüfungen, die nicht Bestandteil der Muss-Methode sind, dürfen allein kein direktes Pflicht-FAIL behaupten; Policy/Security/Integrität können trotzdem blockieren.
4. Gleichzeitige Events werden nach `task_id`/`sequence_no` entkoppelt; doppelte/verspätete Events aus einem alten Run sind untrusted.
5. Stop/Cancellation beendet neue Starts. Ausstehende notwendige Tasks werden ausdrücklich `NOT_RUN`; bereits qualifizierte FAIL-Belege bleiben erhalten.
6. Task-Prozessfehler, Timeouts und Resource-Exhaustion werden `ERROR`, nicht als Test-Assertion-FAIL oder pass bewertet.
7. Out-of-scope N/A enthält autorisierte Referenz; ein Agent darf Task nicht nachträglich aus dem Pflichtplan entfernen.
8. Verifier-Verfügbarkeit ist keine Conformance-Evidence. Ein noch nicht eingebauter Adapter führt zu `UNKNOWN`/Blocker.

## Langfristige Invarianten
Der aus der Source-Closure abgeleitete Pflicht-Nenner darf weder durch Scheduler-Optimierungen, ausfallende Runner noch durch das lokale Benutzerinterface verkleinert werden. Kurze Rechecks sind ausschließlich Diagnostic und nie Release-PASS; Wiederverwendung für Release benötigt die in P08 zu beweisenden Identitäts- und Vertrauensbedingungen.
