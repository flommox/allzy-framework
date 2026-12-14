# P05 – Invariants And Boundaries


## Invarianten und Beweisbedingungen
P05 kann lokale symbolische Invarianten, definierte Datenfluss-Grenzen, optionale Ressourcen-/Sicherheitsguards und typgestützte Constraints verifizieren. Kein statischer Algorithmus kann beliebiges Quellcodeverhalten vollständig und entscheidbar beurteilen; Proofs sind methoden-, tool- und scope-gebunden. Jede Assertion braucht ein klar definiertes Oracle aus P02 und Provenienz der verwendeten Annahmen.

## Anti-Bypass
- Keine Autorisierung via Source-Kommentar `// verified`.
- Kein Weglassen unanalysierbarer Dateien aus dem gesperrten Inventar.
- Keine künstliche grüne Abdeckung durch `ignore`-Comments ohne Owner-Approval.
- `MUST_NOT` wird nicht aus einem fehlenden Grep-Treffer abgeleitet.
- Bei fremdem Plugin-Code, dynamischen Imports oder nicht erfassten Branches keine vollständige Abwesenheit attestieren.
- Ein rein struktureller Dependency-Constraint kann gegebenenfalls statisch voll geprüft werden, wenn der vollständige Import-/Linker-Graph belegbar geschlossen wurde.

## Boundary Projection
Restriktionen `(allowed_imports, forbidden_dependencies, exposure, allowed_write_targets, side_effects)` sind nur dort normativ, wo Yang solche Constraints tatsächlich enthält. P05 darf nicht global FC/IS, DDD, hexagonal oder irgendein Layer-Modell erfinden. Technische Portabilität bedeutet nicht Gleichsetzung beliebiger Toolchains; jede Adapterfähigkeit hat einen begrenzten überprüfbaren Geltungsbereich.

## Proof-Grade-Inferenz
`PROVEN` setzt ein soundes, domänengeschlossenes Verfahren für genau diese Assertion voraus. `CONTRADICTED` benötigt einen belastbaren Gegenbeleg gegen genau diese Norm. `INCONCLUSIVE` ist für jede relevante ungeklärte Annahme Pflicht. `UNSUPPORTED` besagt fehlende verifizierte Capability. `EXECUTION_ERROR` besagt Toolausfall. Heuristiken dürfen nur diagnostische Hinweise liefern.
