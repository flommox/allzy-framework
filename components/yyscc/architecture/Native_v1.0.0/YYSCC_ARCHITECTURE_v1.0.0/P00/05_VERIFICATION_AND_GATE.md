---
id: yy.scc.p00.verification
kind: gate-architecture
status: P00_BASELINE_FROZEN
version: 1.0.0
---

# P00 – Prüfverfahren, Zustände, deterministisches Gate und Reparaturgrenzen

## 1. Pipeline – verbindliche Phasen eines Prüflaufs
```
REQUEST → PREFLIGHT → BASELINE_LOCK → TRACE_COVERAGE_PLAN
        → STATIC_CHECKS → RUNTIME_CHECKS → SEMANTIC_CROSS_REVIEW
        → EVIDENCE_VERIFY → MANDATORY_COVERAGE_AGGREGATE
        → {PASS | BLOCKED}
```
Die Schichten sind **logisch**; eine Engine darf unabhängig prüfbare Teile parallel ausführen, aber das Endergebnis nicht vor Abschluss oder gesicherter Negativentscheidung verfälschen. Pflichtmethoden können je nach Vertrag variieren. Ein AI-Adapter ist nicht automatisch Pflicht und kein pauschales PASS-Orakel.

### Phase 1: `PREFLIGHT`
Prüfe gültige Schema-Version, autorisierte Quelle, Spec-Inventar, Unveränderlichkeit der Baseline, anwendbare und maschinenlesbare MUST/MUST_NOT-Regeln, Consistency/Trace-Kanten, Code- und Environment-Snapshot, Policy/Trust, benötigte Adapter und Sandbox-Genehmigungen. **Bei fehlenden Voraussetzungen** `BLOCKED` mit exakter Kategorie; kein erzwungener Testlauf auf unvollständigem Scope.

### Phase 2: `BASELINE_LOCK`
Atomar referenzierte Fingerprints für Spec/Code/Policy/Toolchain/Environment. Lock gehört logisch zum Run und kann nicht ohne neuen Run geändert werden. Ein Check gegen einen beweglichen `main`, ohne Hashbindung, gilt nicht als gleichwertiger Code-Snapshot.

### Phase 3: `TRACE_COVERAGE_PLAN`
Menge der gesamten Pflichtnormen bestimmen; Anwendbarkeit auflösen; erforderliche Verifier-Capabilities und Evidence-Matrix bauen; Änderungen gegenüber Vorlauf und fehlende Tests identifizieren. Doppelte, fehlende oder widersprüchliche Contract-IDs sind Blocker.

### Phase 4: `STATIC_CHECKS`
AST- und Schema-Parität für tatsächlich unterstützte Programmiersprachen, API-/IPC-Kontrakte, Pflichtfelder, Typen, Codes, State-Transitions, statisch prüfbare Security/Boundary-Rules und normative Pattern-Constraints. Statische Analyse darf nur Tatsachen behaupten, die ihre Methode belegen kann; Textsuche ist keine sichere Aussage über alle Laufzeitpfade.

### Phase 5: `RUNTIME_CHECKS`
Einzel-, Integrations-, Negativ- und Cross-Module-Tests in freigegebener Sandbox/Runner. `test_definition`, tatsächlicher Run, Assertions, Umgebung und Vertrauen werden getrennt aufgezeichnet. Externer Nachweis muss dieselben Voraussetzungen erfüllen wie selbst ausgeführter Test. Kein Testprozess erhält Host-/Netzrechte über die explizite Policy hinaus.

### Phase 6: `SEMANTIC_CROSS_REVIEW`
In sich widersprüchliche Spezifikationen und inkompatible Modulverträge prüfen; optionale KI-Analyse nur als Review-Hinweis oder nach Policy mit separater autorisierter Bestätigung. Source-Kommentare und Prompts bleiben untrusted. Ein LLM darf keine normativen neuen Requirements erfinden oder statische/runtime Beweise ohne Begründung überschreiben.

### Phase 7: `EVIDENCE_VERIFY`
Jede Evidence auf Hashbindung, Issuer-Vertrauen, Frische, Trace-Kette und tatsächliche Assertion prüfen. Doppelte, widersprechende, unlesbare, unbestätigte oder veraltete Nachweise dürfen weder Pflichtdeckung erhöhen noch Codefehler verdecken.

### Phase 8: `MANDATORY_COVERAGE_AGGREGATE`
Deterministisch pro Criterion und Requirement zu `criterion_result` und Gesamtstatus reduzieren. `FAIL` bleibt FAIL; `UNKNOWN`, `NOT_RUN`, `ERROR`, ungelöste Spec-Conflicts und fehlender Trust bleiben Blocker. `NOT_APPLICABLE` nur mit autorisiertem Applicability-Record. Output enthält vollständige Denominator-Menge und explizite Limitations.

## 2. Statusmodell – zwei Ebenen zwingend
**Criterion:** `PASS`, `FAIL`, `UNKNOWN`, `NOT_RUN`, `ERROR`, `NOT_APPLICABLE`.
- `PASS`: für diese Pflicht eine zulässige, revisionsgebundene und geprüfte Beweiskette vorhanden.
- `FAIL`: verlässliche Evidenz belegt eine Verletzung des normativen Kriteriums.
- `UNKNOWN`: Prüfung technisch oder semantisch nicht entscheidbar/unsupported/unklare Applicability.
- `NOT_RUN`: noch nicht ausgeführt, übersprungen, Vorgänger fehlt oder durch Controller abgebrochen.
- `ERROR`: Checker-/Adapter-/Runner-Fehler, Timeout, ungültige Evidenz, nicht bloß Produktfehler.
- `NOT_APPLICABLE`: normativ mit gültigem Applicability-Entscheid begründete Nichtanwendbarkeit.

**Release-Gate:** `PASS` oder `BLOCKED`. Zusätzlich `block_reasons`: `CONTRACT_FAILURE`, `SPEC_CONFLICT`, `SPEC_GAP`, `COVERAGE_INCOMPLETE`, `EVIDENCE_INVALID`, `RUNTIME_ERROR`, `UNSUPPORTED_CAPABILITY`, `POLICY_MISMATCH`, `BASELINE_DRIFT`, `SECURITY_POLICY`, `CANCELLED`, `NO_APPLICABLE_CHECKS`. Der Benutzer erhält niemals einen undifferenzierten „FAIL“ für unprüfbare Fälle.

**Individueller Check ≠ globale Freigabe:** `criterion_result=PASS` bedeutet noch keine Release-Freigabe; `gate_status=PASS` gilt ausschließlich für den expliziten geprüften Scope und seine Revisionen.

## 3. Deterministische Gate-Logik (normative Pseudocode-Spezifikation)
```text
function decideGate(spec, request, policy, results, evidence):
  assert validSchema(spec, request, policy, results, evidence)
  if baselineNotLockedOrChanged(request): return BLOCKED(BASELINE_DRIFT)
  if not validTrustAndPolicy(request, policy): return BLOCKED(POLICY_MISMATCH)
  if spec.hasGapsOrConflicts: return BLOCKED(SPEC_GAP or SPEC_CONFLICT)
  R = uniqueMandatoryCriteria(spec, policy)
  if R is undefined or empty: return BLOCKED(NO_APPLICABLE_CHECKS)
  for each criterion in R:
     applicability = evaluateAuthorizedApplicability(criterion, request)
     if applicability == UNRESOLVED: return BLOCKED(SPEC_GAP)
     if applicability == OUT_OF_SCOPE:
        require validOwnerScopedApplicabilityRecord(criterion)
        continue
     e = verifyFreshTrustedEvidence(criterion, request, results, evidence)
     if e.status != PASS: collectBlockingReason(e.status)
  if thereAreAnyBlockers: return BLOCKED(allReasons)
  return PASS(completeEvidenceDigest, completeScopeDigest)
```
Resultatreihenfolge darf für Auditreproduktion sortiert werden (Contract-ID, Prüfmethode, Evidence-ID), nicht nach veränderlichen Runner-Completion-Timestamps entscheiden. Bei vorzeitigem `FAIL` kann ein Lauf optisch früh blockiert werden; ein vollständiger Report muss ungeprüfte Criteria weiterhin als `NOT_RUN` zeigen. Ein kompletter Release-PASS benötigt die vollständige Pflichtauswertung.

## 4. Laufzustandsmaschine
| Zustand | Erlaubte Folgezustände | Guard/Aktion |
|---|---|---|
| `CREATED` | `PREFLIGHT`, `CANCELLED` | Request-ID vorhanden |
| `PREFLIGHT` | `LOCKED`, `BLOCKED`, `CANCELLED` | Scope/Schema/Trust geprüft |
| `LOCKED` | `PLANNED`, `BLOCKED`, `CANCELLED` | alle Hashes fixiert |
| `PLANNED` | `VERIFYING`, `BLOCKED`, `CANCELLED` | Prüfer-DAG und Pflichtinventory vollständig |
| `VERIFYING` | `EVIDENCE_VALIDATION`, `BLOCKED`, `CANCELLED` | Tasks terminal oder fail-safe beendet |
| `EVIDENCE_VALIDATION` | `AGGREGATING`, `BLOCKED`, `CANCELLED` | Evidence-Trust validiert |
| `AGGREGATING` | `PASSED`, `BLOCKED` | deterministische Aggregation beendet |
| `PASSED` | – | terminal, neuer Code erfordert neuen Run |
| `BLOCKED` | – | terminal, Handoff erzeugbar ohne Normmutation |
| `CANCELLED` | – | terminal, kein PASS und keine inaktive Reaktivierung |

Alle Fehler- und Cancel-Zustände haben `reason_code`, `occurred_at`, `run_id` und soweit sicher einen korrelierbaren Quellbezug. Kein Übergang von terminalen Zuständen zurück zu `VERIFYING`. Wiederholung erzeugt eine neue `run_id` mit `parent_run_id`.

## 5. Teststatus, Fehler und Trust
Ein Test `FAILED` darf nur als `criterion_result=FAIL` gelten, wenn es sich um eine aussagefähige Assertion-Verletzung im definierten Ziel handelt. Fehler im Runner, test harness, Ausführungsumgebung oder ungenügendem Trust gehören zu `ERROR` oder `UNKNOWN`; das Gate blockiert trotzdem, aber der Handoff-Empfänger unterscheidet sich.

**Evidence Conflict:** Zwei qualifizierte Belege widersprechen einander → `EVIDENCE_CONFLICT`, Gate blockiert, Konflikt dokumentiert. Ein „mehrheitliches Ergebnis“ ist unzulässig. Für triviale Fälle kann ein eigener deterministischer Solver in späteren Phasen Regeln für Beweisvorrang definieren, ohne den Fail-Closed-Schutz aufzuweichen.

## 6. Abgrenzung zu subjektiven Qualitäten
Formale Semantik, Performance, Accessibility, Security und UX können nur soweit PASS-fähig sein, wie sie in der Spec messbare Regeln, Zielumgebung und anerkannte Belegmethoden besitzen. „Hochwertiges UX“, „schnell“, „sicher“ ohne messbaren Vertrag erzeugt einen Spec-Gap oder Advisory, keine implizite Konformität.

## 7. Inkrementeller Recheck und finale Freigabe
- `diagnostic_recheck`: berechnet aus geänderten Files, Contract-IDs, Abhängigkeitsgraph und Regression-Risiko einen minimalen Nachprüfungsplan. Ergebnis ist **kein Release-PASS**.
- `release_verification`: benötigt alle für diese Code- und Spec-Baseline geforderten Pflichtbelege, entweder durch neue kontrollierte Ausführung oder durch ausdrückliche, kryptografisch/fachlich zulässige Evidence-Reuse-Regeln für **unveränderte** Inputs und Trust-/Policy-Versionen. Ohne Freshness-Beweis ist Reuse verboten.
- Ein Fehler, der nach Fix erneut auftritt, wird anhand von Finding-Fingerprint, Belegstärke und Revision erkannt; automatische Endlosschleifen werden durch `max_attempts`, `same_fingerprint_limit` und `no_progress_limit` gestoppt. Diese Grenzen sind lokal konfigurierbare Policy, nicht Cloud-Quota.

## 8. Externe Durchsetzung
Die CLI liefert einen dokumentierten Exitcode. Ein CI-/Deployment-Controller muss diesen Code selbst hart als Gate durchsetzen; der Checker darf nicht garantieren, dass ein unkooperativer fremder CI-Anbieter den Prozess anhält. Die Schnittstelle muss trotzdem so gestaltet sein, dass eine korrekte Integration keine unerkannten Fehler zulässt.
