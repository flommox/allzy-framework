---
phase: P04
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: GATE_ENGINE
---

# P04 – Preflight And Lock

## Vertrauensebenen vor Codeprüfung
`VerificationRequest` aus P00 ist Eingabe, nicht bereits validiertes Vertrauen. `SpecManifest`, `BaselineLock`, `ContractRegistry`, `InventoryClosure`, `TraceGraph` und Capability-Map aus P02/P03 sind Artefakte mit individuellen Hashes, Autoritätsnachweisen und Methodenplänen. Die Preflight-Reihenfolge: (1) lokal aufgelöste JSON-Schemas/URNs; (2) Source-Authority und Publication-Status; (3) vollständige Spec-Closure, Yin→Yang und Yang→Criterion; (4) Geltung mit fixiertem Owner-Context; (5) P03 FULL/CLOSED Inventory; (6) erlaubte Execution und Sandbox-Budget; (7) verpflichtende Capability+Method-Registry; (8) Code-Snapshot samt Digest; (9) Policy-Version, Signatur/Trust-Chain separat zum Hash; (10) Umgebungs-/Toolchain-Inputs; (11) Cross-Module Lock-Kanten; (12) Ausführungsberechtigung und Netzwerkpolitik.

Preflight-Fail darf vor jeder Testausführung zu terminalem BLOCKED führen. Jede Checkposition hat Status `PASS/FAIL/UNKNOWN`, Source-Ref, `reason_code`, `blocking`, Correlation-ID; die Summe muss die Policy-vorgegebene Pflichtcheckliste enthalten. `READY` setzt ausschließlich vollständige Pflicht-PASS voraus, nicht nur `all(known_results)` bei leerer Liste. Kritische Checks werden nicht per Caller-Wahl ausgelassen.

## Immutable lock
Zwingend ist das fünfteilige P00-Tupel `spec_digest`, `code_digest`, `policy_digest`, `tool_digest`, `environment_digest`. Source-Closure und die gebundenen Vertrags-/Methoden-/Scope-Digests aus P02/P03 werden als referenzierte Child-Artefakte geführt. Glob-/Branch-/`latest`-Pfade sind höchstens Discovery-Hinweise; für Release-PASS zählt nur der nachweislich gesnapshotete Inhalt. Ein Token, eine Commit-ID oder eine Ref-Angabe allein beweist keinen Digest.

Die Lock-Operation ist logisch atomar. Vergleich bei jeder Evidence-Annahme und finaler Ausgabe; der Run wird bei Drift beendet oder `BASELINE_DRIFT` als Blocker aufgezeichnet. Eine laufende Policyänderung wird nicht in-place verarbeitet. Es gibt keinen heimlichen Fallback auf einen älteren PASS. Normalisierte Tool-Ausgabe muss alle Versionen und Hashes zeigen.

## Preflight-Ausfallmatrix
| Abweichung | Decision | Zuständige Klärung |
|---|---|---|
| Ungültige Schema-Version oder fehlendes Pflichtfeld | BLOCKED/SPEC_GAP | Spec-Owner / Caller |
| Unveröffentlichter Yang-Vertrag | BLOCKED/SPEC_GAP | Spec-Owner |
| Unautorisierte Policy oder geänderter Policy-Hash | BLOCKED/POLICY_MISMATCH | Policy-Owner |
| Ungeschlossenes Source-Inventar | BLOCKED/COVERAGE_INCOMPLETE | Spec-Owner |
| Unsupported Methode/Adapter | BLOCKED/UNSUPPORTED_CAPABILITY | Tool-Integrator |
| Ungenehmigte Ausführung/Sandbox | BLOCKED/SECURITY_POLICY | Controller |
| Inhomogene Digest-Baseline | BLOCKED/BASELINE_DRIFT | Caller |
| Auflösbare Spec-Widersprüche? Nein | BLOCKED/SPEC_CONFLICT | Spec-Owner |

Vorzeitiges BLOCKED schließt eine gültige P00-Reportstruktur nicht aus: `criterion_results` darf bei reinem Preflight ohne Materialisierung leer sein; `limitations` und `block_reasons` müssen erklären, warum keine Testdeckung behauptet wird.
