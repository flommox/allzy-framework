---
phase: P03
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_P01_P02
---

# P03.12 — Phase-Handoffs P02→P03→P04–P10

## Bisherige Quellen vollständig konsumiert
- P00: `/02_CONTRACTS/10_DATA_AND_STATE_MODEL.md`, `/11_VALIDATION_SECURITY_AND_EVIDENCE.md`, `/05_HANDOFF_AND_PACKAGE_FORMATS.md`, `/03_GOVERNANCE/14_PHASE_P01_P10_CONTRACTS.md`.
- P01: `09_DATA_AND_TOOL_RESPONSIBILITY.md`, `10_LIFECYCLE_FUNDAMENTALS.md`, `11_CONFLICTS_AND_CHANGE_POLICY.md`.
- P02: `11_ALL_STATES_RECOVERY.md`, `07_PIPELINE_TIMELINE.md`, `08_MODULE_PACKAGE_CATALOG.md`, `10_VALIDATION_REPORTS.md`, `05_PHASE_BOUNDARIES_AND_NEXT.md`.
- Ganze Baselines und Original-ZIPs mit SHA-256 als unveränderte Abhängigkeiten.

## Normativ gelieferte Schnittstellen
| Spätere Phase | Eingangsvertrag aus P03 | Was dort erst entscheidet |
|---|---|---|
| P04 | versionierte Provider-/Model-/PromptProfile, Profile-Refs, Sanitization, Handoff-Erhalt | konkrete Prompts, XML-/Formatadapter, Kontextbudgets, Profilstorage |
| P05 | SourceArtifact/Snapshot/SegmentationBlock/Module/Submodule/Package, Approval | Genesis-Promptinhalt, externe Segmentierungs- und Plan-Handoff-Vorlagen |
| P06 | Specification Pairing, Gate-A-Report, Approval-/Stale-Refs | fachlich und semantisch prüfbare Yin/Yang-Kriterien |
| P07 | ImplementationDocuments Triple, Gate-B, WorkUnit/Package-FK | Implementation-Docs-Erstellungshandoff und externe Resultatchecks |
| P08 | Handoff/Attempt/Return/Fragment/Source-/Content-Hash, Transportstatus | Batch-/Adapter-Protokolle, ZIP-Normalisierung, konkrete Safe Limits |
| P09 | Evidence/ValidationReport/Gate C/Project Gate, statische Quellenbindung | Codevergleich, externe Test-/Build-/Security-Evidenzformate |
| P10 | Commit, Restore, Profil-Sanitization, Eventlog, Migrator-Konformität | konkrete OS-/Browser-Speichermethode, Runtime-Sicherheit, Installer, WCAG-Test |

## Neue Verbindlichkeit
P03 entscheidet **Datensprache, Zustands- und Historieninvarianten**, nicht den einzelnen Implementierungsstack. Jeder spätere Codepfad, auch ein Adapter für externe Apps, muss P03-Scopes, Revisions-/Approval-Gates und Quarantäne einhalten. Wenn die konkrete Runtime eines Clients die vorgeschriebene Atomizität nicht leisten kann, darf er nicht schreiben und muss als `BLOCKED_STORAGE_CAPABILITY` handeln. Es wird keine Cloud-Alternative erzwungen.

## Phasen-Reihenfolge
Die nächste fachliche Phase ist **P04 — Prompt Library & Provider-/Modellprofile**. P04 darf keine aktuellen Gate A/B/C-Ergebnisse erfinden. Verlangt ein späterer Owner eine P03-Invarianzänderung, muss diese als Versionsdelta mit Impact- und Cross-Audit zurückgeführt werden, nie als stilles Nebenfeld.
