# P02 — Screen- und Component-Katalog

**Katalog:** Screens bezeichnen logische Nutzerflächen, nicht verbindliche Routen oder Navigations-Frameworks. Eine Implementierung darf mehrere Screens als Tabs/Panels zusammenführen, solange alle Pflichtaktionen erreichbar und Statusgrenzen verständlich sind.

| Screen-ID | Code | Zweck | Pflichtinformationen/Aktionen | referenzierte Entitäten (P03 Owner) |
|---|---|---|---|---|
| S01 | Project List | Projektliste und Projekteinstieg | Create/Open/Restore, last workflow step, true gate badge | Project |
| S02 | Project Onboarding | O1–O4, progressive steps | name, targets, model defaults, template | Project / TargetPlatform / ProfileRef |
| S03 | Genesis Handoff | Prompt preview and manual export | source digest, prompt format, copy/file/zip | Handoff |
| S04 | Return Import Review | Quarantine and candidate review | file list, safe path, SHA, source revision | HandoffReturn / SourceArtifact |
| S05 | Pipeline Dashboard | Method and gate timeline | work/verification/approval/freshness/transport axes | Project / Gate State |
| S06 | Segmentation & Modules | External plan viewer and source coverage | Block, Module and approved ownership tree | SegmentationBlock / Module |
| S07 | Yin/Yang Review | Specs pairs and Gate A | pairing, template status, source coverage, semantic review | Specification |
| S08 | Package & Unit Catalog | Packages, work units and dependencies | scope, prereqs, source slices, gate statuses | Package / WorkUnit |
| S09 | Handoff Builder | Prompt/target model/transport selection | profile/format/size/source, multiple targets | Handoff |
| S10 | Handoff History | Handovers, returns, retries | hash, profile revision, delivery truthful | Handoff / HandoffReturn |
| S11 | Validation Center | Gate A/B/C reports, semantic and evidence review | PASS/FAIL/BLOCKED/NEEDS_REVIEW/STALE | ValidationReport / Evidence / Approval |
| S12 | Model & Provider Settings | Global/project/phase defaults, custom models | profile/version and safe remove | ModelProfile / ProviderProfile |
| S13 | Prompt Library | Template versions and import | source version/hash, missing template | PromptProfile |
| S14 | External Tool Settings | Optional target capabilities and privacy | manual fallback, consent preview | ToolAdapter |
| S15 | Audit & Recovery | History, export, source/revision diff | actor, timestamp, source, restore conflicts | AuditEvent / Snapshot |

## Wiederverwendbare UI-Komponenten
`StatusPill` mit Statusachse+Text+Evidenz-Link, `SourceRef` mit ID/Hash/Revision, `DiffViewer` read-only und gekürzt, `MissingInputList`, `PromptPreview` plain text, `FileSelection` mit Keyboard-Fallback, `GateReportCard` mit Rule-ID und Evidence-Klasse, `PhaseStepCard` mit Next Action, `ProfileSelector` ohne Providerpflicht, `MultiTargetSelector` für Plattformen/Implementierungsmodelle getrennt, `BatchSelection` mit Partial-Fortschritt, `ApprovalDialog` mit Source-Snapshot-Bindung, `QuarantineWarning` und `TransportReceipt` (nur tatsächliche Kopie/Export).

## Navigationsstruktur
`Projects → Project → Timeline / Sources / Modules / Specs / Packages / Handoffs / Validation / History`; Settings global erreichbar, Projektdefaults eigenständig bearbeitbar. Direkte Links öffnen kein blindes Gate und verlieren nicht den aktuellen Scope. Projektübersicht zeigt den nächsten erlaubten Schritt, Blocker und Revision. Nicht jede Source braucht einen vollwertigen Editor; read-only und externer Rückimport sind vollständiger Basispfad.

## Visual policy
Neutral, ruhig, hohe Informationsdichte mit Progressive Disclosure. Statusfarbe nie allein; kein animiertes „Agent arbeitet“ ohne validierten Transportnachweis. Komponenten müssen Reflow/Screenreader/Keyboard erfüllen; Design-Token und Implementation Framework sind bewusst offen.
