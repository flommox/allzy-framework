# P05 — Anforderungsabdeckung nach P00

P00 umfasst unverändert 132 Requirement-IDs. P05 ist für **genau zwölf** zuständig; alle anderen 120 verbleiben in P01–P04/P06–P10. Die genauen Owner-/Quell-/Statusfelder sind unverändert im maschinenlesbaren `P05_REQUIREMENT_TRACE.json` gespiegelt.

| Requirement | Inhalt | P05-normative Dokumente | P00-Tests |
|---|---|---|---|
| IFA-GEN-001 | Genesis-Prompt vorbereiten und exportieren | 01_GENESIS_FULL_COMPACT.md, 02_GENESIS_START_HANDOFF.md | T-016 |
| IFA-GEN-002 | Genesis in externer KI ausarbeiten lassen | 02_GENESIS_START_HANDOFF.md, 03_EXTERNAL_GENESIS_RESULT.md | T-016 |
| IFA-GEN-003 | Genesis-ZIP sicher zurückimportieren | 03_EXTERNAL_GENESIS_RESULT.md, 04_SAFE_GENESIS_IMPORT.md | T-017 |
| IFA-GEN-004 | Genesis Master/Compact und offene Fragen unterscheiden | 01_GENESIS_FULL_COMPACT.md, 05_GENESIS_SOURCE_REVIEW.md | T-018, T-027 |
| IFA-GEN-005 | Genesis nicht zu finalen Modulen/Code erweitern | 01_GENESIS_FULL_COMPACT.md, 05_GENESIS_SOURCE_REVIEW.md | T-019, T-028, T-029 |
| IFA-GEN-006 | Segmentation-Aufträge extern erstellen lassen | 06_SEGMENTATION_HANDOFF.md | T-020 |
| IFA-GEN-007 | Segmentierungsblocks mit Genesis-Quelle verknüpfen | 07_BLOCK_TRACEABILITY.md | T-021, T-024 |
| IFA-GEN-008 | Modularization-Aufträge extern erstellen lassen | 08_MODULARIZATION_HANDOFF.md | T-022 |
| IFA-GEN-009 | Module/Submodule mit eindeutiger Ownership nachweisen | 09_MODULE_OWNERSHIP.md, 12_PLAN_APPROVAL.md | T-023, T-030 |
| IFA-GEN-010 | Abhängigkeits- und Scopeplan vor Specification prüfen | 10_DEPENDENCY_GRAPH.md, 12_PLAN_APPROVAL.md | T-025 |
| IFA-GEN-011 | Package-Planung aus autorisiertem externem Ergebnis übernehmen | 11_PACKAGE_PLANNING_HANDOFF.md, 12_PLAN_APPROVAL.md | T-026 |
| IFA-GEN-012 | Keine fachliche automatische Paketzerlegung erfinden | 11_PACKAGE_PLANNING_HANDOFF.md, 12_PLAN_APPROVAL.md | T-026 |

## Regeln
- Jedes Owner-Requirement ist mindestens einem normativen P05-Untervertrag und mindestens einem P05-Abnahmeszenario zugeordnet.
- Quellen- und Authority-Felder werden gegenüber der eingefrorenen P00 nicht neu klassifiziert.
- Ein Parser-Schema-`PASS` ist kein semantischer `APPROVED`; für P05-Genesis/Segmentation/Modularization/Package-Plan braucht es menschliche Reviewreferenzen.
- Der Output von P05 ist ein freigegebener **Plan**, keine Yin/Yang-Spezifikation, keine drei Implementation-Dokumente, kein Quellcode und keine Release-Evidenz.
