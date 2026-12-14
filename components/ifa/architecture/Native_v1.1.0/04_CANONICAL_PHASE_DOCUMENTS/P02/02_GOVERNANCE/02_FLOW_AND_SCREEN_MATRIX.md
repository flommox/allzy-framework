# P02 — End-to-End-Flow, Zustands- und Screen-Mapping

Die Tabelle ist ein verbindlicher Interaktionsindex; die fachlich autoritative Logik bleibt bei den jeweils zuständigen P00-/P01-/Folgephasen. **Normativer Bedienpfad**: jede Phase ist über Copy/Datei/ZIP vollständig manuell ausführbar.

| Flow-ID | Aktion | Input | sichtbares Ergebnis | Verbotene Shortcut-Aussage | Dokument |
|---|---|---|---|---|---|
| O-01 | Create project | Project name + local path | Project draft committed | No model login required | 01_PROJECT_START.md |
| O-02 | Select targets | Desktop+Web and optional detail | Only selected platforms stored | No automatic Mobile | 02_TARGET_PLATFORMS.md |
| O-03 | Pick models | Global/project defaults + custom models | Phase selection visible | No provider presence asserted | 03_MODEL_DEFAULTS.md |
| O-04 | Select prompt | Existing template version/source | Resolved template+hash | Missing template blocks handoff | 04_PROMPT_LIBRARY_SELECTION.md |
| O-05 | Genesis export | Source snapshot+model format | Copied or exported payload | No dispatch/agent success claimed | 05_GENESIS_PROMPT_PREVIEW.md |
| O-06 | Genesis return | ZIP or files with expected IDs | Quarantine → Candidate | Do not silently approve source | 06_IMPORT_REVIEW.md |
| F-01 | Segmentation+Modules | Reviewed Genesis and external returns | Approved externally authored plan | No app-authored semantic split | 07_PIPELINE_TIMELINE.md |
| F-02 | Yin/Yang Gate A | Approved module plan and specs | Gated verified specification | Unreviewed semantics not PASS | 10_VALIDATION_REPORTS.md |
| F-03 | Docs Gate B | Approved Yin/Yang; external 3 docs | Model-neutral 3-doc bundle verified | App does not write docs | 09_HANDOFF_COPY_VIEWS.md |
| F-04 | Code Unit Gate C | Approved docs; one selected unit | Scoped evidence and validation | No app code/test execution | 10_VALIDATION_REPORTS.md |
| F-05 | Package close | All required Units and reviews | Evidence-based close | No unchecked production release | 07_PIPELINE_TIMELINE.md |
| R-01 | Correction loop | Report with exact source snapshot | Repair handoff and new candidate | Do not overwrite approved source | 10_VALIDATION_REPORTS.md |
| R-02 | Stale change | Changed source with graph edges | Scoped stale impact or review | No global blind invalidation | 11_ALL_STATES_RECOVERY.md |
| T-01 | Batch returns | approved fragments and model profiles | Partial ID-bound returns | No partial batch as full PASS | 09_HANDOFF_COPY_VIEWS.md |

## Alternative Pfade
**External tool not installed:** gleicher Source Snapshot, gleiche Validationskette, direkter manueller Copy/ZIP-Export. **User uses many models:** ein normatives Dokumententripel, Modellvarianten nur Promptformat/Transport. **User changes source:** alte Export-/Gatebelege sichtbar, betroffene Freigaben revalidieren. **User has only ZIP files:** ohne lokale Agenteninstallation Onboarding→Import→Export→Review→Close möglich. **User has partial batch:** einzelne Returns nachvollziehbar importiert, Batch bleibt partiell.

## Gate-Truth Grid
| Work manually done | Verification | Approval | Display | Next action |
|---|---|---|---|---|
| no | not_checked | pending | Nicht bearbeitet | Handoff vorbereiten |
| yes | not_checked | pending | Abgehakt · ungeprüft | Ergebnis importieren / prüfen |
| yes | needs_review | pending | Review erforderlich | Fachreview anfordern |
| yes | failed | rejected/pending | Prüfung fehlgeschlagen | Korrektur-Handoff |
| yes | passed | approved | Aktuell freigegeben für Source Snapshot | Nächste erlaubte Work Unit |
| yes | passed (historical) + stale | approved (historical) | Veraltete Freigabe | Betroffene Prüfungen erneut ausführen |

Zu jedem Gate sind Scope, Artifact-Hash, Rule-/Review-Evidence sowie Zeitpunkt anzuzeigen. Ein Revisions- oder Laufzeit-Check wird niemals aus einem UI-Häkchen abgeleitet.
