---
id: ifa.p06.10
phase: P06
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05
requirement_anchors: [IFA-YYA-002, IFA-YYA-007, IFA-YYA-008, IFA-YYA-011]
language: de
---

# P06.10 — RETURN_IMPORT_AND_VALIDATOR

**Normstatus:** Verbindlicher P06-Architekturvertrag. Keine Softwareimplementierung und kein erfolgreicher Laufzeit- oder KI-Test wird behauptet. Normative Vorphasen bleiben byteunverändert; diese Phase besitzt ausschließlich die Yin/Yang-Auftragserstellung, Eingangsprüfung, Gate-A-Abnahme, Reparatur und Übergabe an P07.

## Ingest-Pipeline (order-sensitive)
1. ZIP/Datei staging: äußere Größen-/Pfad-/CRC-/Duplikat-/Symlink-/Archivbombenlimits nach P10, keine Ausführung und kein vertrauenswürdiges Interpretieren von Inhalt.
2. Manifest- und Attempt-Binding: zu genau einem gültigen `handoff_id`, `project_id`, `attempt_id`, `source_snapshot_id`, `package_plan_revision` zuordnen. Ambiguität → manuelle Bestätigung, nie heuristisches stilles Zusammenlegen.
3. Byte-Provenienz: jedem Mitglied sichere relative Pfade, SHA-256 aus Originalbytes, deklarierter Dokumenttyp und Originaltemplate-Revision zuordnen; kein Verweis auf nur entfernten Link.
4. Format-/Template-Check: gültiges UTF-8/Markdown/YAML und Pflichtabschnitte aus der tatsächlichen gebundenen Templateversion; verbotene/ungeklärte Syntax → Finding.
5. Identität/Pairing: deterministische Graph-, Revisions-, Owner-, Source-/Template-IDs, Modes und Sprachen.
6. SourceCoverage: notwendige IDs und Path-Reachability; inhaltliche Gleichwertigkeit zur autoritativen Genesis gesondert reviewen.
7. CrossModule/FCIS/Action-Contract: soweit mechanisch prüfbar; semantische Sicherheitsrestriktionen und offenkundig zweifelhafte Vollständigkeit an Review delegieren.
8. Immutablen Report aus geprüften Hashes und Algorithmusversion erzeugen; die P03-Ledger-Verifikation (und Approval) separat committen.

## Check Registry
`A01_SOURCE_SNAPSHOT`, `A02_TEMPLATE_CONTENT`, `A03_PROFILE_SCOPE`, `A04_OUTPUT_SHAPE`, `A05_FRONTMATTER`, `A06_LANGUAGE`, `A07_PAIRING`, `A08_IDS`, `A09_SOURCE_TRACE`, `A10_GENESIS_YIN_COVERAGE`, `A11_YIN_YANG_COVERAGE`, `A12_OWNERSHIP`, `A13_CROSS_MODULE`, `A14_PURE_CORE_ACTIONS`, `A15_SECURITY_TEST_CONTRACT`, `A16_SEMANTIC_REVIEW`, `A17_EVIDENCE_AND_FRESHNESS`, `A18_EXPORT_RIGHTS`. Jede Check-ID hat `mandatory`, `method`, `source_refs`, `status` und bei Ausnahmen `justification_ref`. `NOT_RUN` und `UNVERIFIED` sind kein `PASS`. Ein `PASS` für A16 erfordert autorisierten menschlichen Review/inhaltliche Evidenz, nicht bloßen KI-Selbstbericht.

## Fehlercodes und Statusmapping
- `FAILED_*`: nachweisbar falscher Content/Graph/Pfad, P03 `verification_status=FAILED`, P06 `SPEC_FAILED`.
- `BLOCKED_*`: fehlende Quelle, Rechte, Template/Plan/Rev, P03 `BLOCKED`, P06 `SPEC_BLOCKED`.
- `REVIEW_*`: semantische/evidenzbezogene Unklarheit, P03 `NEEDS_REVIEW`, P06 `SPEC_NEEDS_REVIEW`.
- Alle erforderlichen maschinellen Checks erfüllt, aber Review ausstehend → P06 `SPEC_STRUCTURAL_PASS`, P03 `verification_status=NEEDS_REVIEW` (kein Full PASS).
- Alle Pflichtchecks einschließlich Fachreview erfüllt, jedoch noch keine menschliche Approval-Transaktion → P06 `SPEC_STRUCTURAL_PASS` bzw. `SPEC_NEEDS_REVIEW` nach Reviewstand, `approval_status=PENDING`.
- Nur vollständiger Snapshot + bewiesene Current + signierte menschliche Approval im P03-Journal → `SPEC_APPROVED`, P03 Verification `PASSED`, Approval `APPROVED`, Freshness `CURRENT`.

## Partial Imports
Ein Batch mit 7 von 10 Paaren kann Teilreports für die 7 enthalten. Der Batch-/Projekt-Gate-A-Status darf nicht `SPEC_APPROVED` werden, solange 3 Pflichtpaare und Cross-Module-Prüfungen fehlen. Wurde ein bereits freigegebener Scope durch eine neue Revision berührt, wird dessen Freigabe stale.
