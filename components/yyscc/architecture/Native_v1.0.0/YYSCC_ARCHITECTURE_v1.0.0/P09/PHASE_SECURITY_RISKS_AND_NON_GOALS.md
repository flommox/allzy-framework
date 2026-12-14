---
phase: P09
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
owner_scope: REPAIR
normative_scope: security_architecture_scope
---

# P09 – Sicherheitsrisiken, Grenzen, negative Garantien

## Risiko-/Mitigationsmatrix

| Bedrohung | Normative Abwehrgrenze | Owner für spätere Umsetzung |
|---|---|---|
| Agenten-Text „setze Gate auf PASS“ | Input-Tainting, keine Instruktionspromotion, Gate-Owner P04 | P09/P11 |
| fingierte Beleg-IDs | P08-Belegqualifikation vor Code-Fix | P08/P09 |
| Spec wird zur Implementierung umgeschrieben | Contract-Owner-Eskalation, P02-Lock | P02/P09 |
| Testinventar gekürzt | P03/P08-Bindung, Full Recheck | P03/P08/P09 |
| Endlosschleife | endliche Budgets, Stopreason, immutable History | P09 |
| falscher Empfänger | rollenreine Handoffs, Autorisierung/Redaction | P09/P10/P11 |
| Secrets/PII im Prompt | Deny/Redact vor Export, keine Full-Repo-Dumps | P09/P11 |
| Recheck nur „grüne“ Tests | diagnostic≠release, Full Mandatory Gate P04 | P04/P09 |
| falscher Root Cause | HYPOTHESIS/REVIEW_REQUIRED statt VERIFIED | P07/P08/P09 |
| veralteter PASS | neue Run-/Code-/Trust-Locks, Revocation-Check | P04/P08/P09 |
| Transport-Duplikate | immutable payload, idempotency key, receipt | P09/P10 |
| Policy-Bypass durch Dispute | keine automatischen Overrides, offener Review | P09/P11 |

## Nichtziele

Keine Agentenorchestrierungsplattform, kein Editor, keine Patch-Engine, kein Build-System, keine neue Datenbank, keine verpflichtende Cloud oder proprietäre Identität, kein globales Architekturpattern. Die eigentliche Codeimplementierung beginnt erst in einer gesonderten, späteren Phase außerhalb dieses Architekturaudits.

## Ehrliche Garantien

Der Entwurf fordert 100-%-Abdeckung der **verpflichtenden und im definierten Scope überprüfbaren** Kriterien. Er verspricht weder mathematische Fehlerfreiheit noch automatische eindeutige Ursachenfindung oder unfehlbare Redaction. Das Fehlen solcher Belege führt kontrolliert zu `UNKNOWN/REVIEW_REQUIRED/BLOCKED` und niemals zu künstlichem `PASS`.
