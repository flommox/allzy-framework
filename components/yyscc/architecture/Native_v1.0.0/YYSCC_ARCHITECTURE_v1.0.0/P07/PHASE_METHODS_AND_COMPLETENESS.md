---
phase: P07
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: SEMANTIC_CROSS
---

# Semantic Methods, Scan Completeness and Determinism

## Methoden
`SPEC_CONSISTENCY`, `INTERFACE_PARITY`, `CROSS_STATE_INVARIANT`, `SEMANTIC_ADVISORY`. P02/P03/P04 entscheiden, welche Methoden pro Criterion verpflichtend sind. SEMANTIC_ADVISORY ist generell optional; falls eine legitime locked Policy es zur Pflicht macht, darf P07 bei fehlendem Adapter nicht einfach überspringen. advisory ist jedoch auch dann kein Beweis für Contract-PASS; sein Pflichtresultat kann ausschließlich ein nachprüfbarer Reviewabschluss als Prozessvorgabe sein. Objektive Konformität braucht eigene qualifizierte Oracle-Evidence.

## Determinismus vs Sprachinterpretation
Die Discovery- und Report-Pipeline normalisiert IDs und Sortierung deterministisch. Semantikmodelle können variieren; Modell-/Input-/Promptversion und Ergebnisse werden protokolliert, nicht als deterministic witnesses getarnt. Alle erforderlichen Pair-/Relation-/Invariant-Verträge werden aus P03 geschlossenem Graph erzeugt. Work-Budget ist explizit; Erreichen eines Limits markiert alle ungeprüften Pflichten UNKNOWN.

## Inkremetelles Review
Delta-Analyse aus P03 darf betroffene Relations-/Contracts priorisieren. Final Release erfordert dennoch eine vollständige, aktuell gültige Inventory-/Evidencequalifikation nach P04/P08. Ein `complete_scan=true` ohne tatsächlich abgearbeitete Pflichtinventarkanten ist semantisch ungültig, auch wenn JSON validiert. Advisory-Ergebnisse müssen bei geänderter Baseline oder Model-/Promptdigest invalidiert bzw. als historisch markiert werden.
