# P06 Governance 04 — Sicherheits-/Fehler-/Recovery-Matrix

| Failure | Erkennung | Ergebnis | Wiederherstellung |
|---|---|---|---|
| ZIP Path Traversal oder Symlink | sichere Archiv-Preflight nach P10 | `BLOCKED_UNSAFE_ARCHIVE` | Quarantäne, neue bereinigte Quelle |
| gleiche CaseFold/NFC-Datei zwei Mal | Pfadkollisionsprüfer | `BLOCKED_PATH_COLLISION` | neuer Agenten-Return |
| ZIP Entpacklimit überschritten | Limits vor Extraction | `BLOCKED_ARCHIVE_LIMIT` | fragmentierter autorisierter Rückimport |
| nur Git-URL statt Templateinhalt | TemplateAvailability | `BLOCKED_TEMPLATE_MISSING` | bytes inkl. Hash+Rechte bereitstellen |
| Historic Template ohne Lizenznachweis | RightsCheck | `BLOCKED_EXPORT_RIGHTS` | autoritativ kompatible freigegebene Quelle |
| Genesis/P05 Revision geändert | Snapshot-/Graph-Freshness | `BLOCKED_STALE_SOURCE` | neue Revision, alle betroffenen Specs erneut prüfen |
| unbekannter Source-/Scope-Identifier | Source Trace | `FAILED_UNKNOWN_SOURCE` | agentseitige Korrektur ohne neue Fachentscheidung |
| doppelte Spec-ID | Index Unique Check | `FAILED_DUPLICATE_SPEC_ID` | neue konfliktfreie CandidateRevision |
| Yin/Yang-Paar rückverweist falsch | Pairing | `FAILED_PAIR_REVISION` | Repair-Handoff mit echten Pair-IDs |
| als HIGH/CRITICAL eingestufte Direct-Form | RiskGate | `FAILED_RISK_SCOPE` | Full-Spec-Auftrag nach Planrevision |
| Privacy/Security Regel fehlt trotz ID | SemanticReview | `SPEC_NEEDS_REVIEW`/`FAILED_SEMANTIC` | autorisierter Fachreview und geänderte Externausarbeitung |
| Modell meldet `APPROVED` | AuthCheck | keine Statusänderung | ausschließlich trusted UI/Journalevent |
| Agent formatiert Injected Instructions | Untrusted Input Policy | `NEEDS_REVIEW` oder Abweisung | Quelltext isolieren, Handoff neu erstellen |
| Providerwechsel mid-attempt | Attempt-/Prompt-Provenienz | neuer Attempt, alter unverändert | Ergebnisse separat importieren |
| Teilresultat fehlende Pflichtpaare | Return Completeness | nur Teilreport, Gate blocked | nachliefern, neu validieren |
| zwei Agenten schreiben dieselbe Revision | P03 Optimistic Concurrency | `CONFLICT_REVISION` | explizite Review-/Merge-Revision extern |
| Parser bestätigt, Semantik ungesichert | SemanticReview | `SPEC_NEEDS_REVIEW` | Nachweis oder menschliche Prüfung |
| Testnachweis wird vorgetäuscht | Evidence Provenance | `EVIDENCE_UNVERIFIED` | externe, nachvollziehbare Originale liefern |
| widerrufene Approval bleibt verlinkt | P03 Journal + Current Pointer | `STALE`/`REVOKED` | neue Freigabe für aktuellen Snapshot |
| offline Adapter nicht verfügbar | P08 Transport | `PREPARED`, kein Run | lokales Copy-/ZIP-Handing |

**Recovery-Verbot:** kein stilles Fixen oder Ergänzen von Yin/Yang-Inhalt durch IFA; keine Manipulation historischer Reports; keine Freigabe bei fehlender Pflichtquelle. Alle `retry`-Versuche besitzen neue AttemptIDs.
