---
phase: P09
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
owner_scope: REPAIR
normative_scope: normative_finding_routing
---

# P09 – Klassifikation, Zuständigkeit und Eskalation

## 1. Klassifikation stammt aus verifizierter Quelle

P05/P06/P07 liefern die ursprüngliche Klasse. P08 qualifiziert das konkrete Belegmaterial. P09 darf eine Klasse nicht hochstufen, nur weil ein Agent eine plausible Ursache nennt. P00 `Finding.classification` bleibt kanonisch. `CONTRACT_FAILURE` mit `confidence=verified` verlangt qualifizierte belastbare Evidenz; ein Textreview ohne Witness ergibt `REVIEW_REQUIRED`.

## 2. Rollenentscheidung

| Klasse | Mindestempfänger | Begründung |
|---|---|---|
| `CONTRACT_FAILURE` | `implementation_agent` nur bei `verified` + qualifiziertem Proof | nachgewiesene Implementierungsabweichung |
| `SPEC_CONFLICT`, `SPEC_GAP` | `contract_owner` | Normautorität liegt nicht beim Coding-Agenten |
| `EVIDENCE_INVALID`, `RUNTIME_ERROR`, `UNSUPPORTED_CAPABILITY` | `infrastructure_operator` | Trust/Runner/Capability nacharbeiten; **kein Codefehlerbeweis** |
| `REVIEW_REQUIRED` | `human_reviewer` | Klärungsprozess, keine Maschinen-Gewissheit |
| `BASELINE_DRIFT` | `contract_owner` oder `human_reviewer` gemäß Driftursache | keine stille Rekonstruktion der Baseline |
| `COVERAGE_INCOMPLETE` | `implementation_agent` nur bei eindeutiger fehlender Implementierung, sonst `human_reviewer` | Coverage ist nicht automatisch ein Bug |
| `SECURITY_POLICY` | `human_reviewer` bzw. autorisierter Security-Owner via externem Rollenadapter | kein autonomes Lockerungsgesuch |

Bei gemischten Klassen MUSS P09 rollengetrennte Handoffs erzeugen. Ein aggregiertes Übersichtsdokument darf intern referenzieren, aber niemals einem Empfänger fremde, unnötige Funde ausliefern. Die kanonische P00-Rollenliste ist geschlossen; P09 erweitert sie nicht heimlich.

## 3. Ownership- und Kausalitätsregeln

- Ein bestätigter Spec-Konflikt ist nicht mit Codefix zu „reparieren“; bis ein autorisierter geänderter P02-Spec-Lock vorliegt, bleibt der Releaseblock bestehen.
- Ein untrusted/fehlender Evidenzbeleg ist nicht mit dem Abschalten der Prüfung zu lösen.
- Zwei qualifizierte, widersprüchliche Belege gehören in `EVIDENCE_INVALID`/Konfliktbehandlung, nicht in einen Mehrheitsentscheid.
- Ein nicht eindeutig unterstützter Sprache-/Adapterfall erhält `UNSUPPORTED_CAPABILITY`, auch wenn ein anderer Analyzer eine ähnliche Syntax erkennt.
- `cause_hypothesis` ist als Hypothese markiert; `verified_root_cause` nur bei nachgewiesener konkreter Kausalkette.

## 4. Vorbedingungen für CODE-FIX

```text
source_report_valid && source_report.gate_status == BLOCKED
&& finding.classification == CONTRACT_FAILURE
&& finding.confidence == verified
&& evidence_qualification == QUALIFIED
&& report_lock == handoff_lock
&& contract_applicability == IN_SCOPE
→ target_role = implementation_agent
else → review/escalate; never silently mark as code failure
```
