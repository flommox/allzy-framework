# P06 Governance 01 — Quellen, Architektur-Owner und Downstream-Interface

## Autoritative Vorphasen (unverändert)
- **P00:** Gesamtscope, Yin/Yang-/Gate-A-Norm, Phasenordnung, Sources, DoD, 132 Requirement-IDs, 40 Decisions.
- **P01:** eigenständige, vendorneutrale, lokal-fähige Application als Koordinator; keine eigene KI-Ausführung oder ideenbasierte automatische Fachgenerierung.
- **P02:** UX-/Import-/Review-/Checklist-Regeln. UI-Abhaken kein Approval.
- **P03:** Ledger, Quell-/Snapshot-/Objekt-IDs, fünf orthogonale Statusachsen, Journal und Approval/Freshness. Keine Änderung der Enums.
- **P04:** Provider-/Modellprofile und Prompt Library, reine deterministische Komposition, Claude-XML als ein Formatprofil, sichere Quellenbindung, Content Digest und Export-Budget.
- **P05:** Genesis-/Segmentation-/Module-/Package-Plan und menschliche Genehmigungen. Package-Plan mit Scope-Risikoentscheidung; P06 darf keine Planung ändern.

## Schnittstellenverträge
| Eingang/Ausgang | Ownership | Pflichtinhalte | Blocker |
|---|---|---|---|
| Approved Genesis/Segmentation | P05→P06 | Originalbytes oder verifizierbare Quellbytes, Snapshot/Revision, Slices/Trace | fehlende Bytes, unaufgelöste Quellen, STALE |
| Approved Modularization/PackagePlan | P05→P06 | Owner, Scope/Work-Unit IDs, Mode/Risk/Approval, DependencyGraph | nicht genehmigt, doppelte Owner, Zyklus |
| Prompt Build/Profile | P04→P06 | Renderer, Modell/Format, Template, Context Budget, Exportrechte | unbekanntes Slot, Size ungeprüft, Rechte fehlen |
| Status/Gate | P03↔P06 | handoff_stage=`SPECIFICATION_TASK`, report, approval, freshness | neue unerlaubte Enum, Checkbox statt Approval |
| P06 SpecTask → Agent | P06→P08/externer Agent | Task/Quelle/Templates/Output Contract/Manifest | Agent kommt nicht durch App selbst zur Ausführung |
| Externer Result → Gate A | P08→P06 | Dateien, SourceSnapshot, Attempt, Revisions, Index, Hashes | Mismatch, fehlendes Pair, Coverage-Gap |
| Approved SpecSnapshot → P07 | P06→P07 | reale genehmigte Yin/Yang-Bytes, Report+Approval+Trace/Owners | Structural Pass allein, alte Revision |

## P03-Statusabbildung
`SPEC_BLOCKED` → Verification `BLOCKED`; `SPEC_FAILED` → `FAILED`; `SPEC_NEEDS_REVIEW` → `NEEDS_REVIEW`. `SPEC_STRUCTURAL_PASS` ist P06-eigener **Berichtszustand**, kein neuer P03 Verification-Enum; bis semantische Pflichtreview und Genehmigung bestätigt sind, bleibt P03 `NEEDS_REVIEW` oder `PASSED` mit `approval_status=PENDING` und **keiner** Downstream-Freigabe. `SPEC_APPROVED` wird nur nach P03 `PASSED` + `APPROVED` + `CURRENT` projiziert. P05 Package Planning als `task_kind=PACKAGE_PLAN` bleibt unter P03 `MODULARIZATION_TASK`, P06 benutzt vorhandenes `SPECIFICATION_TASK`.

## Rechte des optionalen Transportadapters
Ein Adapter kann ZIP/Dateien nach expliziter Nutzeraktion übergeben oder eine Rückgabedatei bereitstellen; er ist kein Tool/Agent-Executor und erbt kein Recht, Inhalte oder freigegebene Scope-/Work-Unit-IDs zu verändern. Alternativ funktioniert der komplette Workflow mit Copy/ZIP/Dateiimport.

## Public/Private Belege
Historische Templatebelege sind niemals durch ihre bloße Aufnahme in diesen Architekturanhang als frei weiterverbreitbar nachgewiesen. Der allgemeine Framework-Scope verwendet keine proprietäre App, Plattform, Abo-, Tarif- oder Dienstbindung. Extern gespeicherte Modellprofile sind Konfiguration, nicht obligatorische Anbieterintegration.
