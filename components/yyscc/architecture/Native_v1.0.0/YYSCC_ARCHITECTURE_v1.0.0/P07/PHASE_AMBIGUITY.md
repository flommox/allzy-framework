---
phase: P07
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: SEMANTIC_CROSS
---

# Human Language Ambiguity, Formalization, Owner Handback

## Arten von Mehrdeutigkeit
1. Unbestimmte Adjektive (`schnell`, `sicher`, `geeignet`), 2. fehlende Quantoren/Schwellen (`alle Nutzer`, `in der Regel`), 3. Zeit-/Reihenfolge-/Retry-Bedingungen, 4. Ausnahmen und nicht definierte Rollen, 5. widersprüchliche Quellen oder verborgene Prioritäten, 6. nicht spezifizierte Oracles, 7. optionale Features ohne Scope/Applicability, 8. unklare Datenformate und Einheiten.

## Erkennen und Klassifizieren
Ungebundene Norm-Ausdrücke aus autorisierter Quelle werden mit SourceSpan, betroffenem Contract/Verification und konkreter offenen Frage markiert. Ein unentschiedenes Format, eine fehlende Authority oder ein nicht auflösbares Geltungspredikat erzeugt `SPEC_GAP` mit `UNKNOWN`, **nicht** `CONTRACT_FAILURE`. Eine vorhandene, owner-autorisierte Formalisierung ist mit separat materialisierter P02-Revision zulässig; Reviewer darf sie nicht neu aussprechen.

## Owner-Resolution-Protokoll
1. Finding mit gebundenem baseline/run/source/evidence; 2. präzise notwendige Entscheidung formulieren; 3. Owner entscheidet außerhalb des Checkers; 4. P02 erzeugt neue autorisierte Source-/Contract-/Lock-Revision; 5. P03 aktualisiert Pflichtinventar, P04 beginnt einen neuen Run; 6. P05/P06/P07/P08 prüfen abhängig von Impact erneut; 7. P09 kann den Diagnose-Handoff zur externen Korrektur nutzen. Keine stille in-place Mutation, kein rückwirkender PASS.

## Fragestellung vs Fehler
„Antwort spätestens schnell“ ohne SLA ist Spec-Gap. „Antwort innerhalb 150 ms“ gegen nachgewiesene 250 ms ist bei qualifizierter Runtime-Evidence ein Code-Contract-FAIL (nicht P07-automatisch). 150-ms-Grenze darf nicht aus allgemeinen Best Practices erraten werden.
