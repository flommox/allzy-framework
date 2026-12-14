# P05 – Risks And Test Strategy


## Risiken und Gegenmaßnahmen
1. **Unsound Analyzer:** falscher PROVEN-Claim; zwingende soundness-/closure-Deklaration plus qualifizierte P08-Evidence.
2. **Partial AST:** unaufgelöste Thirdparty-/Macro-/Generated-Pfade; explizit INCONCLUSIVE.
3. **Nontermination oder Analyzer-Crash:** Exec-Fehler, P04 ERROR, kein Source-FAIL.
4. **Closed-world false assumption:** nicht benannte Dateien verkleinern Inventar; P03 Nennerschließung bleibt Owner.
5. **Dynamic API binding:** statischer Handler-Pfad suggeriert HTTP-Runtime; End-to-End bleibt P06.
6. **Schema aliasing:** Null/Absent/Optional verwechselt; typisierte semantische Projektionsregeln.
7. **Pattern theater:** Projekt bekommt globale Layer-Pflicht ohne Yang; explizite Patternreferenz.
8. **Fake diagnostics:** nicht vorhandene Dateizeile; Snapshot/Blob-/Range-Checks.
9. **Path escape/Symlink:** Cache/Ingest anderer Workspace-Daten; unsichere Quellpfade blockieren.
10. **Test gaming:** ein Agent versteckt Module über Buildkonfiguration; P04 Preflight + P03 closure + P08 evidence.
11. **Untrusted analyzer plugins:** herstellerspezifische Compilerplugins führen Code aus; P11 Isolierung.
12. **Stale contract:** alter Yang Vertrag statt neuer Spec-Baseline; P02 Lock und P04 Run-Neustart.
13. **Diverging witness:** zwei qualifizierte Adapter widersprechen sich; P04/P08 Blocker.
14. **Overclaimed semantics:** eine statische Typeform wird als Laufzeitgarantie verkauft; required-method Bindung.
15. **Unsupported method fallback:** Grep ersetzt AST; `UNSUPPORTED` blockiert.

## Teststrategie
Jedes der 8 P00 Requirements besitzt acht spezifizierte Szenarien: vier positive und vier negative. Akzeptanzszenarien enthalten Input, Methode/Scope, erwartete Assertion, Nachweis-/Blockerreaktion und relevante Abhängigkeit. Die Tests sind Architekturpläne und nicht an einer tatsächlich existierenden Checker-Engine ausgeführt. Separat läuft der dokumentationsspezifische Validator (`AUDIT/validate_p05.py`) gegen echte Schemas und synthetische Fixtures; das ist keine Aussage über die spätere Runtime.

## Akzeptanzmatrix
| Pflicht | Positive Fälle | Negative Fälle | Primärdokument |
|---|---:|---:|---|
| YYSCC-STA-001 | 4 | 4 | `PHASE_ADAPTER_AND_CAPABILITIES.md` |
| YYSCC-STA-002 | 4 | 4 | `PHASE_SCHEMA_AND_TYPES.md` |
| YYSCC-STA-003 | 4 | 4 | `PHASE_API_AND_IPC.md` |
| YYSCC-STA-004 | 4 | 4 | `PHASE_STATES_ERRORS_AND_CFG.md` |
| YYSCC-STA-005 | 4 | 4 | `PHASE_INVARIANTS_AND_BOUNDARIES.md` |
| YYSCC-STA-006 | 4 | 4 | `PHASE_PATTERN_AND_SCOPE.md` |
| YYSCC-STA-007 | 4 | 4 | `PHASE_EVIDENCE_AND_OUTCOMES.md` |
| YYSCC-STA-008 | 4 | 4 | `PHASE_SOURCE_LOCATIONS.md` |

## Negative Cross-Object-Szenarien
- `PROVEN` mit `HEURISTIC` oder `OPEN` Universe → muss geblockt werden.
- `CONTRADICTED` ohne Witness und ohne Soundness-Kontext → kein beweisbarer FAIL.
- `INCONCLUSIVE` mit `qualifiable_evidence=true` → Fehler.
- P03 Verifier-ID ohne korrespondierenden Check → `UNSUPPORTED`.
- Gleiche Assertion mit anderer Code-Revision → Baseline-Drift.
- Range außerhalb der Dateizeilen → Positionsnachweis ungültig.
- Unnormiertes Pattern als Pflicht → Spec Authority verletzt.
- API-Check ignoriert auth-wrapper oder dynamischen Router → kein PASS.
- „Keine verbotenen Pfade“ allein aus Grep-Abwesenheit → kein Proof.
- Analyzercrash als `FAIL` statt `ERROR` → falscher Owner.
