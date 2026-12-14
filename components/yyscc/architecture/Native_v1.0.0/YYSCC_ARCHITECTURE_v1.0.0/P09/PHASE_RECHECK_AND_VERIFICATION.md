---
phase: P09
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
owner_scope: REPAIR
normative_scope: normative_recheck_semantics
---

# P09 – inkrementelle Diagnose und vollständiger Release-Recheck

## 1. Zwei strikt getrennte Modi

`DIAGNOSTIC` darf fokussierte Prüfungen nach einer externen Korrektur ausführen. Es ist erlaubt, den Umfang auf die nachweislich betroffenen Contracts/Tests, Abhängigkeitskanten und Risikobereiche einzugrenzen; sein Ergebnis trägt **immer** `eligible_for_release=false`, selbst wenn die erneuten Tests grün sind.

`FULL_RELEASE` bedeutet vollständige P04-Releaseprüfung mit vollständigem P03-Pflichtinventar, P08-Qualifikation, aktueller P02-Spec-/Policy-Baseline und eindeutiger Code-/Tool-/Environment-Bindung. P04 darf vordefinierte, gültig qualifizierte und nach P08 zulässige unveränderte Evidenz wiederverwenden; P09 kann Reuse **vorschlagen**, aber nicht selbst Trust bescheinigen oder einen Release-PASS erzeugen.

## 2. Betroffenheitsabschluss

Aus `(changed_files, changed_symbols, changed_contracts, test_inventory_diff, code_revision, spec_revision, policy_revision, adapter_revision, dependency_diff)` wird ein Kandidatensatz erstellt. P03-Graph-Kanten bestimmen direkte und transitive Impacts einschließlich Caller/Callee, State-/Storage-/Event- und Sicherheitsbeziehungen. Nicht auflösbare dynamische Abhängigkeiten, Reflection, unvollständige Traces oder Risk Flags erzwingen konservative Ausweitung auf die nächstgrößere kontrollierbare Einheit bzw. `FULL_RELEASE`-Diagnostik statt ungesichertem Ausschluss.

```text
changed = validate_atomic_new_snapshot(input)
roots = map_changes_to_P03_nodes(changed)  # unresolved ⇒ conservative scope
closure = all_semantically_relevant_dependency_edges(roots)
required_tests = P03_mandatory_tests(closure) ∪ prior_failed_tests ∪ regression_sentinels
recheck = RecheckPlan(DIAGNOSTIC, closure, required_tests, reasons)
run_new_P04_diagnostic_run(recheck)  # still BLOCKED/diagnostic
if remediation appears complete:
    request P04 FULL_RELEASE on new snapshot; P04 independently recomputes inventory
```

## 3. Ergebnis- und Bestandskontrolle

- Recheck-Plan nennt jede betroffene Contract-ID, Test-/Oracle-ID und `expected_outcome` und begründet *alle* Exklusionen. Fehlt die Zuordnung, Status `SCOPE_UNRESOLVED`, nicht „alle Prüfungen bestanden“.
- Bei Änderung von Spec, Policy, Testinventar oder Trust-Root ist die alte Reuse-Annahme hinfällig. Eine neue Baseline muss zuerst in P02 genehmigt und gelockt werden.
- Jede Nachprüfung besitzt `parent_run_id`, neuen `run_id`, neue Code-Revision und explizite Resultate; keine Mutation der letzten P04-Ergebnisse.
- Nach jeder Änderung wird der neue P03-Coverage-Status kontrolliert. Bei neuer Pflichtanforderung muss auch deren Prüfung nachgeholt werden.
- Der finale Full Check ist unabhängig vom Zustand eines vorherigen diagnostischen Plans. Ein Loop-Guard darf ein vollständiges Release-Testing **nicht** als bereits erledigt markieren.

## 4. Fehlende Belege

Bei `NOT_RUN`, `UNKNOWN`, `ERROR`, `EVIDENCE_INVALID` und `UNSUPPORTED_CAPABILITY` muss P09 den konkreten Blocker und die sichere Nachforderung dokumentieren. Die Engine meldet keine falsche Codeverletzung, wenn die notwendige Testinfrastruktur fehlt. `READY_FOR_FULL_VERIFICATION` ist lediglich eine Aufgaben-/Routing-Empfehlung und niemals `PASS`.
