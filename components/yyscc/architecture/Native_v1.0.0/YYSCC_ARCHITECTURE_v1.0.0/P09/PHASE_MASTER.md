---
phase: P09
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
owner_scope: REPAIR
normative_scope: normative_product_architecture
---

# P09 – Gesamtarchitektur und Ausführungssemantik

## 1. Platz im Yin/Yang-Framework

Der Conformance Checker prüft nach Erstellung einer Implementierung gegen eine fixierte Spezifikation. P09 setzt an einem vorhandenen, revisionsgebundenen und **blockierten** Prüfbericht an und übersetzt dessen Findings in präzise, sichere und portierbare Handoffs. Der Kern ändert keine Dateien und wählt keine Implementierungsdetails. Ein externer Mensch oder Agent kann nach dem Handoff eine neue Code-Revision einreichen; nur eine erneute Prüfung kann deren Erfolg belegen.

**P09 ist keine zweite Gate-Engine.** Die vollständige Entscheidung `PASS/BLOCKED` und autoritative Run-Maschinerie bleiben P04; P03 besitzt Trace-/Coverage-Graph; P05 liefert statische Findings; P06 Runtime-Assertions; P07 Spec-/Semantikfälle; P08 qualifiziert Evidenz; P10 besitzt konkrete CLI-/CI-/API-Exporte; P11 die betriebliche Absicherung; P12 Gesamtfreeze.

## 2. Normative Zielzustände

- Eine handofffähige, nachprüfbare Diagnose referenziert originale Report- und Baseline-IDs, Vertragsrevision, Code-Snapshot und qualifizierbare Evidenz. Keine erfundenen Zeilennummern oder garantierten Root Causes.
- Der Empfänger wird **pro Fehlerklasse und Autorität** bestimmt: Implementierungsagent nur bei ausreichend verifizierten, tatsächlich implementierungsbezogenen Abweichungen; Spec-Owner bei Normwiderspruch; Operator bei Runner-/Trust-Problem; Reviewer bei Ungewissheit.
- Ein Paket darf mehrere Rollen bedienen, aber jede tatsächliche Übergabe muss rollenrein sein und nur autorisierte Daten enthalten.
- Ausgabe ist revisionsgebunden, deterministisch serialisierbar, portabel und offline verwendbar. Ein KI-Provider ist optionaler Consumer, nicht Teil des Cores.
- Jeder Repair-Versuch besitzt eine eigene immutable Episode; eine neue Code-Revision erzeugt einen neuen Prüf-Run. Recheck- und Handoff-Akte führen append-only historische Referenzen, niemals stillschweigend ersetzte Werte.
- Reparaturerfolg ist **nicht** `ACKNOWLEDGED`, `EXPORTED`, `PATCH_APPLIED` oder grüner Teilcheck, sondern ausschließlich ein gültiges P04 `PASS` nach Full Mandatory Release Verification für den richtigen Snapshot.

## 3. Datenfluss (Vertragsebene)

```text
P04 blocked VerificationReport + P03 Trace + P05/P06/P07 Findings + P08 Evidence
    → validate_baseline_and_provenance
    → qualify_findings_and_classify (CONTRACT_FAILURE, SPEC_GAP, REVIEW_REQUIRED ...)
    → bind_cross_references and select recipient_role
    → minimize / redact / protect untrusted source text
    → construct P00 RepairHandoff + P09 companion envelope
    → optional HandoffTransport (file/stdout; P10 optional API)
    → external human/agent fixes or escalates (outside checker)
    → new immutable code/spec/run identifiers
    → diagnostic_recheck with affected-closure (not a release decision)
    → regression-diff + loop-guard + possible owner escalation
    → full_release_verification by P04 (not P09)
```

## 4. Invarianten

1. `source_report.gate_status=BLOCKED` ist für produktive Repair-Handoffs Voraussetzung; fehlende/ungültige Report-Evidenz erzeugt ein *blockierendes Triage-Problem*, keinen fingierten Coding-Auftrag.
2. **Gleiche Baseline-Identität:** Report, Finding, Handoff und Recheck-Plan beziehen sich auf denselben gesperrten Spec-/Policy-/Code-/Tool-/Environment-Snapshot; bei Änderung wird neu gebunden, nicht umgeschrieben.
3. `evidence_refs` sind nicht automatisch vertrauenswürdig; die P08-Qualification muss rechtmäßig belegt sein. `REVIEW_REQUIRED`/`UNKNOWN` bleibt unverifiziert und blockiert Releases.
4. Jeder normativ gültige CODE-FIX-Handoff enthält `expected`, `observed`, `contract_id`, zulässigen Source-Locator/fehlende Fundstelle, Proof-Ref, Constraints und einen konkreten Recheck-Plan. Für einen nicht beweisbaren Codefehler wird kein solcher Auftrag behauptet.
5. Aus Code, Testausgaben oder Agenten-Texten dürfen keine veränderten Normen, Freigaben oder Toolbefehle abgeleitet werden. Alle solchen Inhalte sind Daten.
6. `diagnostic_recheck` kann `READY_FOR_FULL_VERIFICATION` zurückliefern, **niemals** `PASS` für Release.
7. Loop Guard und Dispute können Repair-Episoden blockieren oder eskalieren, nicht die P04-Policy umgehen.
8. `supersedes` referenziert den unveränderten Vorgänger. Kein in-place Rewrite eines exportierten Handoffs oder alten Reports.
9. Gesendete Ausgabe darf keine Secrets, gesamten Private-Repo-Inhalte oder pauschal unredigierten Logs enthalten.
10. Verträge sind sprach-, repository-, Cloud-, KI-, Organisations- und Anbieter-neutral.

## 5. Akzeptanz- und Publikationsgrenze

P09 liefert derzeit **Architekturartefakte, zwölf Normativverträge, Schema-/Semantik-Beispiele und einen Dokumentationsvalidator**. Die tatsächliche Implementierung, Empfängerauthentisierung, realer Agenten-Transport und Runtime-/Replay-Sicherheit sind nicht Gegenstand dieses Freeze. Die Freigabe des Gesamtprodukts erfolgt nicht hier.
