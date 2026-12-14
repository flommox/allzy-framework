---
phase: P03
status: ARCHITECTURE_FINAL_FROZEN
version: 1.0.0
owner_scope: Traceability & Coverage Engine
artifact_type: architecture_documentation
---

# P03 – Positiv-/Negativ-Abnahmeplan (88 Szenarien)

## Status des Testplans
Dieser Plan spezifiziert **88 Szenarien** (11 Requirements × 4 positive und 4 negative). **Keines** dieser 88 produktbezogenen Architektur-/Acceptance-Szenarien wurde gegen eine implementierte P03-Runtime ausgeführt. Der Audit-Script führt ausschließlich JSON-Schema- und fixture-spezifische Konsistenzprüfungen des Dokumentationspakets durch.

Für jede echte spätere Ausführung muss ein Test-Fingerprint, Setup/Oracle, Soll-/Ist-Ergebnis, `run_id`, Baseline-Code-Revisionsschlüssel und Trustprofil dokumentiert werden. Negative Szenarien müssen eine kontrollierte Blocker-/Finding-Antwort, nicht beliebigen Crash liefern.

## YYSCC-TRC-001 – Bidirektionales Yin→Yang→Code/Test/Evidence Mapping
**P00 Abnahme:** Jeder normative Knoten hat zulässige Kanten und Backlinks  
**P00 Negativ:** Pflichtnorm ohne Implementierungsanker

| ID | Art | Szenario | Erwartung |
|---|---|---|---|
| `P03-T-001-S01` | POSITIVE | Yin/Yang refs resolve with consistent revisions | ACCEPT |
| `P03-T-001-S02` | POSITIVE | Reverse index returns identical edge IDs | ACCEPT |
| `P03-T-001-S03` | POSITIVE | Many-to-many Yin/Yang retains explicit scope | ACCEPT |
| `P03-T-001-S04` | POSITIVE | One criterion is reachable from all linked intents | ACCEPT |
| `P03-T-001-S05` | NEGATIVE | Yin no Yang edge | BLOCK_OR_DIAGNOSE |
| `P03-T-001-S06` | NEGATIVE | Dangling CodeArtifact ref | BLOCK_OR_DIAGNOSE |
| `P03-T-001-S07` | NEGATIVE | Reverse index points to another edge ID | BLOCK_OR_DIAGNOSE |
| `P03-T-001-S08` | NEGATIVE | Cross-revision target silently resolved | BLOCK_OR_DIAGNOSE |

## YYSCC-TRC-002 – Coverage zählt Pflichtinventar statt gelaufene Tests
**P00 Abnahme:** Coverage-Denominator vollständig aus Baseline  
**P00 Negativ:** 480 von 500 Tests grün als 100 Prozent

| ID | Art | Szenario | Erwartung |
|---|---|---|---|
| `P03-T-002-S01` | POSITIVE | 500 locked criteria enumerated before running tests | ACCEPT |
| `P03-T-002-S02` | POSITIVE | 480 qualified criteria yields exact ratio 0.96 | ACCEPT |
| `P03-T-002-S03` | POSITIVE | One N/A stays in inventory but not A | ACCEPT |
| `P03-T-002-S04` | POSITIVE | Empty applicable inventory yields null ratio | ACCEPT |
| `P03-T-002-S05` | NEGATIVE | 480/480 green tests incorrectly become 100% of 500 | BLOCK_OR_DIAGNOSE |
| `P03-T-002-S06` | NEGATIVE | Failed inventory closure accepted | BLOCK_OR_DIAGNOSE |
| `P03-T-002-S07` | NEGATIVE | Empty applicable inventory reported as 100% | BLOCK_OR_DIAGNOSE |
| `P03-T-002-S08` | NEGATIVE | Scope silently shrinks after run start | BLOCK_OR_DIAGNOSE |

## YYSCC-TRC-003 – Mehrere Prüfmethoden je Vertrag möglich
**P00 Abnahme:** Trace-Kanten typisiert und dedupliziert  
**P00 Negativ:** Ein Test zweimal als zwei Anforderungen gezählt

| ID | Art | Szenario | Erwartung |
|---|---|---|---|
| `P03-T-003-S01` | POSITIVE | Two profiles attach to one criterion | ACCEPT |
| `P03-T-003-S02` | POSITIVE | Three executed tests count as one criterion | ACCEPT |
| `P03-T-003-S03` | POSITIVE | Same test supports two separate criteria with distinct assertions | ACCEPT |
| `P03-T-003-S04` | POSITIVE | Duplicate identical evidence does not change V | ACCEPT |
| `P03-T-003-S05` | NEGATIVE | Duplicate criterion ID inflates R | BLOCK_OR_DIAGNOSE |
| `P03-T-003-S06` | NEGATIVE | Single PASS satisfies all required methods despite missing one | BLOCK_OR_DIAGNOSE |
| `P03-T-003-S07` | NEGATIVE | Test re-run inflates denominator | BLOCK_OR_DIAGNOSE |
| `P03-T-003-S08` | NEGATIVE | Conflicting duplicate evidence silently ignored | BLOCK_OR_DIAGNOSE |

## YYSCC-TRC-004 – Fehlende Tests trotz Implementierungsreferenz erkennen
**P00 Abnahme:** Test-Existenz, Lauf und Validität getrennt  
**P00 Negativ:** Tests nur im Namen vorhanden

| ID | Art | Szenario | Erwartung |
|---|---|---|---|
| `P03-T-004-S01` | POSITIVE | Declared test with no run is NOT_RUN | ACCEPT |
| `P03-T-004-S02` | POSITIVE | Actual run without qualified evidence is UNKNOWN | ACCEPT |
| `P03-T-004-S03` | POSITIVE | Qualified proof requires matching oracle | ACCEPT |
| `P03-T-004-S04` | POSITIVE | Alternative formal verification has own oracle without mandatory test script | ACCEPT |
| `P03-T-004-S05` | NEGATIVE | Test name alone counted as passed | BLOCK_OR_DIAGNOSE |
| `P03-T-004-S06` | NEGATIVE | Runner crash classified as contract FAIL | BLOCK_OR_DIAGNOSE |
| `P03-T-004-S07` | NEGATIVE | Evidence without run or revision accepted | BLOCK_OR_DIAGNOSE |
| `P03-T-004-S08` | NEGATIVE | Missing negative assertion waived silently | BLOCK_OR_DIAGNOSE |

## YYSCC-TRC-005 – Unreferenzierter Code nachvollziehbar melden
**P00 Abnahme:** Closed-World vs offene Erweiterung explizit  
**P00 Negativ:** Legitimer Code automatisch als FAIL

| ID | Art | Szenario | Erwartung |
|---|---|---|---|
| `P03-T-005-S01` | POSITIVE | Unreferenced helper classified pending review | ACCEPT |
| `P03-T-005-S02` | POSITIVE | Approved generated code classified expected extension | ACCEPT |
| `P03-T-005-S03` | POSITIVE | CLOSED policy flags unapproved new feature for review | ACCEPT |
| `P03-T-005-S04` | POSITIVE | OPEN policy preserves prohibitions | ACCEPT |
| `P03-T-005-S05` | NEGATIVE | Helper alone classified contract FAIL | BLOCK_OR_DIAGNOSE |
| `P03-T-005-S06` | NEGATIVE | Hidden ignored directory omits material artifact | BLOCK_OR_DIAGNOSE |
| `P03-T-005-S07` | NEGATIVE | Unbounded code discovery reports full coverage | BLOCK_OR_DIAGNOSE |
| `P03-T-005-S08` | NEGATIVE | Unknown feature silently accepted in closed mode | BLOCK_OR_DIAGNOSE |

## YYSCC-TRC-006 – Out-of-Scope/Verbote prüfen
**P00 Abnahme:** Negative Contract-IDs / verbotene Aktionen referenzierbar  
**P00 Negativ:** Nicht spezifizierte Featureausweitung akzeptiert

| ID | Art | Szenario | Erwartung |
|---|---|---|---|
| `P03-T-006-S01` | POSITIVE | MUST_NOT yields negative criterion in locked R | ACCEPT |
| `P03-T-006-S02` | POSITIVE | FORBIDS edge references exact prohibited target | ACCEPT |
| `P03-T-006-S03` | POSITIVE | Qualified forbidden-action test yields FAIL | ACCEPT |
| `P03-T-006-S04` | POSITIVE | Declared non-goal remains visible across revisions | ACCEPT |
| `P03-T-006-S05` | NEGATIVE | Forbidden feature considered optional by default | BLOCK_OR_DIAGNOSE |
| `P03-T-006-S06` | NEGATIVE | Negative oracle missing but PASS returned | BLOCK_OR_DIAGNOSE |
| `P03-T-006-S07` | NEGATIVE | Out-of-scope code quietly gains exemption | BLOCK_OR_DIAGNOSE |
| `P03-T-006-S08` | NEGATIVE | Unverified suspicious symbol claimed as runtime failure | BLOCK_OR_DIAGNOSE |

## YYSCC-TRC-007 – Applicability-Ausnahme nur mit Owner-Freigabe
**P00 Abnahme:** Scope-bezogener Grund, Lock und Evidence erforderlich  
**P00 Negativ:** Agent markiert Pflichtvertrag selbst als N/A

| ID | Art | Szenario | Erwartung |
|---|---|---|---|
| `P03-T-007-S01` | POSITIVE | Literal true with trusted context is IN_SCOPE | ACCEPT |
| `P03-T-007-S02` | POSITIVE | Approved false predicate creates documented N/A | ACCEPT |
| `P03-T-007-S03` | POSITIVE | Unknown variable produces UNRESOLVED | ACCEPT |
| `P03-T-007-S04` | POSITIVE | NOT UNKNOWN preserves unknown | ACCEPT |
| `P03-T-007-S05` | NEGATIVE | Coding agent self-approves N/A | BLOCK_OR_DIAGNOSE |
| `P03-T-007-S06` | NEGATIVE | Context fingerprint changed but decision reused | BLOCK_OR_DIAGNOSE |
| `P03-T-007-S07` | NEGATIVE | Type mismatch evaluated as false | BLOCK_OR_DIAGNOSE |
| `P03-T-007-S08` | NEGATIVE | False predicate without owner authority excludes requirement | BLOCK_OR_DIAGNOSE |

## YYSCC-TRC-008 – Cross-Module Referenzen und Versionsabgleich
**P00 Abnahme:** Kanten auf vorhandene und kompatible ID-Versionen  
**P00 Negativ:** Referenz auf nicht existentes Modul

| ID | Art | Szenario | Erwartung |
|---|---|---|---|
| `P03-T-008-S01` | POSITIVE | Cross-module edge uses declared compatible versions | ACCEPT |
| `P03-T-008-S02` | POSITIVE | Module target exists in referenced snapshot | ACCEPT |
| `P03-T-008-S03` | POSITIVE | Multiple module edges deduplicate | ACCEPT |
| `P03-T-008-S04` | POSITIVE | Cycle in supersedes is detected | ACCEPT |
| `P03-T-008-S05` | NEGATIVE | Depends-on missing module accepted | BLOCK_OR_DIAGNOSE |
| `P03-T-008-S06` | NEGATIVE | Latest revision fallback without declared range | BLOCK_OR_DIAGNOSE |
| `P03-T-008-S07` | NEGATIVE | Cross-module reference points to stale contract | BLOCK_OR_DIAGNOSE |
| `P03-T-008-S08` | NEGATIVE | Unapproved migration treated as identical requirement | BLOCK_OR_DIAGNOSE |

## YYSCC-TRC-009 – Trace-Diff zwischen Revisionen
**P00 Abnahme:** Hinzugefügt/entfernt/verändert mit Auswirkungen  
**P00 Negativ:** Entfernte Pflicht ohne Alert

| ID | Art | Szenario | Erwartung |
|---|---|---|---|
| `P03-T-009-S01` | POSITIVE | Added criterion appears as ADDED and recheck-needed | ACCEPT |
| `P03-T-009-S02` | POSITIVE | Removed criterion retains owner-change reference | ACCEPT |
| `P03-T-009-S03` | POSITIVE | Modified oracle invalidates old check | ACCEPT |
| `P03-T-009-S04` | POSITIVE | Change propagates transitively to dependent methods | ACCEPT |
| `P03-T-009-S05` | NEGATIVE | Deleted MUST omitted from diff | BLOCK_OR_DIAGNOSE |
| `P03-T-009-S06` | NEGATIVE | Changed policy with same baseline treated as unchanged | BLOCK_OR_DIAGNOSE |
| `P03-T-009-S07` | NEGATIVE | Old evidence reused without P08 proof | BLOCK_OR_DIAGNOSE |
| `P03-T-009-S08` | NEGATIVE | Diagnostic diff called final release pass | BLOCK_OR_DIAGNOSE |

## YYSCC-TRC-010 – Deklarierte Coverage pro Verifier-Capability
**P00 Abnahme:** Jeder Pflichtcheck auf mindestens einen vertrauenswürdigen Prüfer gemappt  
**P00 Negativ:** Unsupporteter Test als PASS

| ID | Art | Szenario | Erwartung |
|---|---|---|---|
| `P03-T-010-S01` | POSITIVE | Verifier profile maps to expected method and capability | ACCEPT |
| `P03-T-010-S02` | POSITIVE | Available capability remains NOT_RUN without run | ACCEPT |
| `P03-T-010-S03` | POSITIVE | P08 qualified evidence required for final criterion PASS | ACCEPT |
| `P03-T-010-S04` | POSITIVE | Untrusted adapter produces UNKNOWN | ACCEPT |
| `P03-T-010-S05` | NEGATIVE | Unsupported capability yields PASS | BLOCK_OR_DIAGNOSE |
| `P03-T-010-S06` | NEGATIVE | Verifier type mismatches P02 profile | BLOCK_OR_DIAGNOSE |
| `P03-T-010-S07` | NEGATIVE | Capability attestation fabricated from description | BLOCK_OR_DIAGNOSE |
| `P03-T-010-S08` | NEGATIVE | Selected adapter changes but old evidence reused | BLOCK_OR_DIAGNOSE |

## YYSCC-TRC-011 – Keine Vermischung von Evidence mit Source-of-Truth
**P00 Abnahme:** Code/Tests beweisen Contract nur, definieren ihn nicht  
**P00 Negativ:** Codeansicht erzeugt neue Pflichtnorm

| ID | Art | Szenario | Erwartung |
|---|---|---|---|
| `P03-T-011-S01` | POSITIVE | P02 normative nodes preserve authority classes | ACCEPT |
| `P03-T-011-S02` | POSITIVE | Code discovery produces derived findings only | ACCEPT |
| `P03-T-011-S03` | POSITIVE | Semantic review produces advisory without spec change | ACCEPT |
| `P03-T-011-S04` | POSITIVE | P02 change-request creates new baseline before new requirement | ACCEPT |
| `P03-T-011-S05` | NEGATIVE | Code comment creates new MUST automatically | BLOCK_OR_DIAGNOSE |
| `P03-T-011-S06` | NEGATIVE | LLM invents missing contract | BLOCK_OR_DIAGNOSE |
| `P03-T-011-S07` | NEGATIVE | Test definition updates normative scope | BLOCK_OR_DIAGNOSE |
| `P03-T-011-S08` | NEGATIVE | Source ref overwritten by evidence attachment | BLOCK_OR_DIAGNOSE |
