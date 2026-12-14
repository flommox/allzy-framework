---
phase: P03
status: ARCHITECTURE_FINAL_FROZEN
version: 1.0.0
owner_scope: Traceability & Coverage Engine
artifact_type: architecture_documentation
---

# P03 – Dreiwertige Anwendbarkeit und autorisierte Ausnahmen


## 1. Auswertung
P02 definiert allein den AST der ApplicabilityExpression (`literal`, `equal`, `in`, `not`, `and`, `or`). P03 wertet diesen gegen ein **fixiertes**, typgeprüftes `context_schema` und einen autorisierten `context_snapshot` aus. Semantische Basis ist Kleenes dreiwertige Logik:
| Operation | Operanden | Ergebnis |
|---|---|---|
| NOT | T, F, U | F, T, U |
| AND | F und U | F |
| AND | T und U | U |
| OR | T und U | T |
| OR | F und U | U |

Fehlende Variable, Typkonflikt, ungültige Number/Unicode-Codierung, fremder Kontext-Hash, zu tiefes Prädikat, fehlende Owner-Autorisierung → `UNRESOLVED`. P03 verwendet keine `eval`, Shell oder Netzwerkprädikate. Der AST besitzt nur die P02-Operationen und darf nicht durch eine implizite Function Registry erweitert werden.

## 2. Nichtanwendbarkeit erfordert mehr als false
`OUT_OF_SCOPE` entsteht nur wenn (a) das Prädikat bei trusted inputs deterministisch `false` ist, (b) das Predicate Teil einer genehmigten, revisionsgebundenen Baseline ist, (c) Scope-Deklaration die Ausnahmemöglichkeit zulässt, (d) Owner- und Provenienzreferenz für diese Eingabe geprüft wurde, (e) `context_fingerprint` und `expression_revision` gebunden sind. Ein AI-Agent-Text „not applicable“ oder explizites lokales Flag ohne verifizierbare Autorisierung scheitert. Bei Konflikt zwischen genehmigter Policy und Snapshot gilt `UNRESOLVED`.

## 3. Drei Ergebnisräume
`IN_SCOPE` → Criterion wird gezählt und geprüft. `OUT_OF_SCOPE` → Criterion bleibt im R-Inventar, wird nur nach autorisierter Entscheidung aus A genommen, im N-Register sichtbar. `UNRESOLVED` → Criterion gehört U und blockiert den Release-Gate. Automatisch erschlossene Umgebungen (z. B. OS oder CPU aus untrusted Meta) dürfen nicht auf Ownerstatus hochgestuft werden.

## 4. Beispiel
Spec enthält `feature.mobile=true` als Predicate; geschlossene Source gibt eine genehmigte Zielplattform `desktop` vor. Das mobile-only Criterion darf nur nach genehmigter Policy, gebundenem ContextSnapshot und dokumentierter Entscheidung als N/A gelten. Ein Agent kann nicht nachträglich `feature.mobile=false` behaupten, um einen fehlenden Test zu überspringen.

## 5. Portmodell und Handoff
`resolveApplicability(expr, ownerContext, baseline) → ApplicabilityDecision`. Die Engine darf Decision-Datensätze cachen, solange `lock_digest`, `context_fingerprint`, `expression_revision`, `owner_ref` und Trustprofile unverändert sind. P02 besitzt die normativen Ausdruckschemata; P03 besitzt die Auswertung und den Decision-Record; P04 konsumiert Blocker, P08 validiert später Provenienz und Trust vollständig.
