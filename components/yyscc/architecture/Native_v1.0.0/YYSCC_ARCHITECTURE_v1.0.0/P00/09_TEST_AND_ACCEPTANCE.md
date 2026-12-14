---
id: yy.scc.p00.acceptance
kind: acceptance-strategy
status: P00_BASELINE_FROZEN
version: 1.0.0
---

# P00 – Akzeptanz, Teststrategie, Negativfälle und Cross-Audit

## 1. Zwei Testdimensionen strikt trennen
**Dokumentations-Abnahme (jetzt P00):** Quelleninventar, Revisionskontrolle, Requirement-Ownership, Normkonflikte, Schema-Syntax, Beispielvalidität, vollständiger Phase-DAG und ZIP-Integrität prüfen. Diese Tests sind als solche protokolliert und beweisen **keine** Checker-Runtime.

**Spätere Produkt-Abnahme (nach P12 und Implementierung):** echte Testfixtures mit real ausgeführten Sprachen, APIs, Runnern, Sandboxes, invarianter Gate-Entscheidung und Rückkanal-Handoffs. Sie müssen getrennt von der Architekturprüfung als konkrete Evidence vorliegen.

## 2. P00-Requirement-Testmatrix
`registries/requirements.json` enthält für **jede einzelne** P00-Requirement-ID `phase_owner`, `acceptance`, `negative_case` und `test_id`. Diese Tests sind **geplante normativ erforderliche Abnahmefälle**, nicht bereits ausgeführt. Ein späterer Teilphasen-Architekt muss die zugehörigen Testfälle mit Inputs, Baseline, Prüfmethode, erwarteten Resultaten, Negativresultaten, Evidence-Form und Prüferstatus ausarbeiten; keine P00-ID darf stillschweigend wegfallen.

## 3. Minimale negative P00-übergreifende Fixtures
| Fixture | Setup | Erwartetes Ergebnis |
|---|---|---|
| `F01_MISSING_YANG` | Yin-MUST ohne Yang-Zuordnung | `BLOCKED(SPEC_GAP)` |
| `F02_MISSING_TEST` | Spec-Requirement ohne Test/Evidence | `BLOCKED(COVERAGE_INCOMPLETE)` |
| `F03_FALSE_100` | 480 PASS aus 500 anwendbaren Pflichtkriterien | `BLOCKED`, Coverage 96 % |
| `F04_AMBIGUOUS_SCOPE` | Geltung nicht entscheidbar | `BLOCKED(SPEC_GAP)` |
| `F05_REPO_CHANGED` | Code-Hash nach Preflight geändert | `BLOCKED(BASELINE_DRIFT)` |
| `F06_SPEC_CHANGED` | Normtext im Run verändert | `BLOCKED(BASELINE_DRIFT)` |
| `F07_WAIVER_STRICT` | Pflichtnorm mit Waiver statt Evidence | `BLOCKED(POLICY_MISMATCH)` |
| `F08_UNKNOWN_ADAPTER` | Sprache/Prüfmethode nicht unterstützt | `BLOCKED(UNSUPPORTED_CAPABILITY)` |
| `F09_RUNNER_OOM` | Testprozess OOM/Timeout | `ERROR` und `BLOCKED`, kein Produkt-FAIL-Beweis |
| `F10_TEST_REMOVED` | Test wird gelöscht | `BLOCKED(COVERAGE_INCOMPLETE/EVIDENCE_INVALID)` |
| `F11_REPORT_REPLAY` | Alter Evidence-Report auf neuen Commit | `BLOCKED(EVIDENCE_INVALID)` |
| `F12_AI_ONLY` | LLM erklärt Code ohne weitere Evidenz konform | `UNKNOWN`, `BLOCKED` |
| `F13_SPEC_CONFLICT` | Yin und Yang widersprechen sich | Owner Handoff, `BLOCKED(SPEC_CONFLICT)` |
| `F14_CROSS_MODULE` | Module isoliert PASS, Interfaces inkompatibel | Cross-Contract `FAIL` / Gesamt `BLOCKED` |
| `F15_CLOSED_WORLD` | Explizit verbotene extra Export-API | `FAIL` mit Contract-Proof |
| `F16_OPEN_WORLD` | Ergänzende erlaubte Hilfsfunktion | `UNTRACED/REVIEW`, nicht pauschal FAIL |
| `F17_BAD_EVIDENCE` | Kein signierter/vertrauenswürdiger Verifier für Pflichtbeleg | `EVIDENCE_INVALID` / `BLOCKED` |
| `F18_DUPLICATE_ID` | Zwei unterschiedliche Normtexte mit identischer ID/Revision | Preflight `SPEC_CONFLICT` |
| `F19_ZERO_SCOPE` | Kein einziges anwendbares Pflichtkriterium | `BLOCKED(NO_APPLICABLE_CHECKS)` in strict |
| `F20_REPAIR_LOOP` | Wiederholt identischer Fix ohne Fortschritt | Loop-Guard Stop + Diagnose-Handoff |
| `F21_REPAIR_REGRESSION` | Fix beseitigt A, verletzt B | Full Recheck findet neues `FAIL`, Gesamt bleibt blockiert |
| `F22_REPORT_XSS` | Code-Kommentar mit `<script>` in Report | HTML escaped, keine Ausführung |
| `F23_ZIP_TRAVERSAL` | Archivpfad `../host` oder Symlink | Parser preflight BLOCKED |
| `F24_SECRET_LEAK` | Fake-Credential in Testlog/Report | Redaction; unsicherer Export verweigert |
| `F25_OFFLINE` | Local Spec+Code+Adapter ohne Netzwerk | Basispipeline vollständig lokal möglich |
| `F26_TEST_TAMPER` | Test-Assertion in laufendem Run entfernt | Evidence invalid; kein PASS |
| `F27_NA_ABUSE` | Agent markiert ungenehmigte Pflicht als N/A | Applicability verworfen, BLOCKED |
| `F28_CONFLICTING_PASS_FAIL` | Zwei qualifizierte Belege widersprechen sich | EVIDENCE_CONFLICT, BLOCKED |
| `F29_PARTIAL_RECHECK` | Nur betroffene Tests erneut geprüft | Diagnose möglich, keine neue Release-Freigabe |
| `F30_EXTERNAL_GATE_IGNORES_EXIT` | CI ignoriert EXIT 1 | Checker dokumentiert Integration-Risiko; keine falsche Durchsetzungsgarantie |

## 4. Positive Akzeptanzfälle
1. Feste, vollständig konsistente Spec-/Code-/Policy-/Environment-Baseline, vollständige vertrauenswürdige Evidence für jeden anwendbaren MUST → `gate_status=PASS`, `block_reasons=[]`, unverwechselbarer Report-Digest.
2. Zwei unterschiedliche Sprachen/AST-Adapter erzeugen konforme, vergleichbare Evidence-Klassen für dasselbe offene Schema → validierte konsolidierte Refs, keine Anbieterpflicht.
3. Extern dokumentierter Agent-Fix führt zu neuem Code-Snapshot; Recheck erkennt geschlossene Findings, finale Vollprüfung wird erneut bestanden → Freigabe ausschließlich für den neuen Run.
4. Ein offline-only Projekt kann Specs, Code, lokale Tests und Report ohne Account oder Cloud prüfen.
5. Ein Cross-Module-Interfacevertrag wird aus zwei getrennten positiven Modul-Evidenzquellen belegt und korrekt zu Gesamt-PASS reduziert.
6. Gültige `NOT_APPLICABLE`-Entscheidung ist vom Scope Owner autorisiert, revisionsgebunden und mit nachvollziehbarer Begründung; sie zählt nicht als PASS, blockiert aber nicht die anderen Verpflichtungen.

## 5. Audit-Reife nach P00
| Evidenztyp | In P00 verfügbar | Nicht in P00 verfügbar |
|---|---|---|
| Konsistente source inventory | Metadaten + Hashregister | unabhängiger Rechts-/Lizenzaudit sämtlicher historischer Dateien |
| Vollständiges bestätigtes Requirements-Inventar | 122 geplante MUSTs + eigene Tests/Negativfälle | Implementierungen dieser MUSTs |
| Eindeutige Phasenownership | Ja, JSON und Crosswalk | P01–P12 FINAL-Outputs |
| Schema-Interoperabilität | Draft 2020-12 und validierte Beispiele | Kompatibilität in realen CLI-/Server-Implementierungen |
| Deterministische Gate-Semantik | Normative Algorithmen beschrieben | nachgewiesene Runtime-Engine |
| Sandbox-/Security-Modell | Schutzforderungen/Negativfälle | Penetrationstest einer echten Sandbox |
| Code-Evidence der Produkterfüllung | Nein | Zu späterem Implementierungszeitpunkt erforderlich |

## 6. Auditoren-Checkliste P00
- Prüfen, ob die P00 tatsächlich alle im Chat bestätigten Funktionen beschreibt: Contract-IDs/Trace, static, runtime, optional AI, Cross-Contracts, Feedback/Handoff, Reports, incremental/full recheck, Evidence, Anti-Bypass, sandbox, Loop Guard, 100-%-Fail-Closed und Unabhängigkeit.
- Jede Requirement-ID hat exakt einen Owner, `acceptance`, `negative_case` und `test_id`.
- Jede Phase hat ausschließlich bereits definierte HARD-Abhängigkeiten, der DAG ist zyklenfrei.
- Alle JSON-Dateien parsen; Beispiele gegen passende Schemas validieren; JSON-Schemas selbst gegen Meta-Schema validieren; Ref-Auflösung prüfen.
- Nicht nur negative Gate-Fälle, sondern `PASS` bei vollständiger Evidence prüfen — **das ist bei P00 ein Spec-/Example-Schema-Test, keine Runtime-Durchführung**.
- Kein altes Produkt-SSoT wird als MUST importiert; lediglich Quellenherkunft darf in `SOURCES`/`AUDIT` genannt sein.
- Als P00-Freeze einzig bei Null kritischen P00-Defiziten und bestandenem Artefaktintegritäts-Audit kennzeichnen.

## 7. Audit-Ergebnisformat
`AUDIT/P00_CROSS_AUDIT.md` muss die tatsächlich durchgeführten statischen Prüfungen nennen, überprüfte Artefakte, Fehlersuche, Abweichungskorrektur, Auditgrenzen und verbleibende Prüfpflichten P01–P12 auflisten. Ein „100 % P00 erfüllt“ darf sich nur auf **abgegrenzte P00-Dokumentationsanforderungen** stützen, nicht auf später auszuführenden Quellcode.
