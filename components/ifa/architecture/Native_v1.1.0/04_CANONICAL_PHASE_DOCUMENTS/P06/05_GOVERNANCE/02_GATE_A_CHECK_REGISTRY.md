# P06 Governance 02 — Gate-A-Prüfregister und Status-Priorität

| Check | Was wird geprüft | Methode | Mindest-Evidenz | Fail-Beispiel |
|---|---|---|---|---|
| A01 SOURCE_SNAPSHOT | Genesis-/P05-Approvals aktuell, Originalbytes vorhanden | Deterministisch | Snapshot/Hash/Approval | plan revision mismatch |
| A02 TEMPLATE_CONTENT | tatsächliche fünf, modusspezifisch notwendigen Templatebytes | Deterministisch | Template IDs/Hashes | URL-only |
| A03 PROFILE_SCOPE | Plattformen, Risiko-/Mode-Plan, Richtlinien | Deterministisch+Review | P05 Scope Decisions | Critical Direct |
| A04 OUTPUT_SHAPE | modusspezifische Pflichtdateien und Ausgabevertrag | Deterministisch | Return Manifest | Missing Yang |
| A05 FRONTMATTER | originale Template-Felder/Pflichtabschnitte | Parser+Templatekonformität | Markdown/YAML/Template SHA | fehlende SourceRef |
| A06 LANGUAGE | Yin Sprache konfiguriert; Yang EN | Deklarativ+Human Review | Language/Review Ref | Yang DE |
| A07 PAIRING | exakte reziproke Yin/Yang-IDs | Deterministisch | Spec Index | asymmetric pair |
| A08 IDS | eindeutige IDs / Safe Path / Revisions | Deterministisch | Index/Snapshot | duplicate ID |
| A09 SOURCE_TRACE | `generated_from`, Module/Scope/Source IDs auflösbar | Deterministisch | Source Manifest | erfundene Quelle |
| A10 GENESIS_YIN_COVERAGE | Pflicht-Genesis → Yin | ID-Graph+Semantikreview | Trace+Reviewer | fehlender Löscheigentümer |
| A11 YIN_YANG_COVERAGE | Pflichten Yin → Yang | ID-Graph+Semantikreview | Trace+Reviewer | kein Deny-Contract |
| A12 OWNERSHIP | ein Primary Owner, Supporting konsumiert nur | Graph+Review | P05 OwnerMap | duplicate primary |
| A13 CROSS_MODULE | API-/Dependency-/Plattformkonflikte | Deterministisches RelationSet+Review | Cross Scope Matrix | conflicting API revisions |
| A14 PURE_CORE_ACTIONS | pure Core, Actions, Side Effects und Failures | Vertragsschema+Review | Yang Sections | DB-Write im Pure Core |
| A15 SECURITY_TEST_CONTRACT | kritische Regeln besitzen negative Tests | Rule+Review | Security Matrix | AuthZ ohne Deny Test |
| A16 SEMANTIC_REVIEW | fachliche Gleichwertigkeit gegen Genesis | Autorisierter Reviewer | sourcegebundenes Review | Self-Attestation only |
| A17 EVIDENCE_AND_FRESHNESS | Report/Approval/Current und Digest | Deterministisch+Authority | Journal+Report | stale approval |
| A18 EXPORT_RIGHTS | echte Nutzung-/Weitergaberechte der Templatebytes | Authority Review | Rights Record | Lizenz nicht geklärt |

## Gate-Status (nicht frei austauschbar)
`SPEC_BLOCKED`: benötigte Eingangsautorität/Bytes/Rechte fehlen oder Revision ist nicht verwendbar. `SPEC_FAILED`: nachweislich falsche Vertrags-/Schema-/Trace-Regel. `SPEC_NEEDS_REVIEW`: Pflichtinhalt semantisch noch nicht abgesichert, auch wenn Struktur stimmt. `SPEC_STRUCTURAL_PASS`: rein technische Mindestprüfungen erfolgreich, kein vollständiges Projekt-/Code-/Review-Attest. `SPEC_APPROVED`: alle Pflichtchecks einschließlich Autoritäts-/Semantiknachweise erfolgreich, aktuelle und menschlich signierte P03-Approval; nicht einfach `PASSED` als freies Feld im Agentenresultat.

## Aggregation
1. Jeder `mandatory` Check ist vorhanden, mit prüfbarem `method`, `algorithm_version`, Quellen und passendem EvidenceRef.
2. In `SPEC_APPROVED` dürfen keine Pflichtchecks `FAIL`, `BLOCKED`, `NOT_RUN` oder `NEEDS_REVIEW` enthalten; `NOT_APPLICABLE` erfordert autorisierten quellengebundenen Begründungsbeleg.
3. Fachliche Review/Normabdeckung und CrossModule-Abhängigkeiten sind vollständig; kein offener kritischer Gap.
4. Der freigegebene Report bindet die genehmigten Spec-Dokumente an dieselben Revisionen; Actor/Scope/Report/Approval im Ledger.
5. `approval_status=APPROVED` kann nicht allein aus importiertem ZIP-String entstehen.

## Berichtsgranularität
Jede Prüfung enthält präzisen Fehlercode, Severity, betroffene SpecId, Quellreferenz, Eingangsrevision und ggf. vorgeschlagenen Repair. `UNKNOWN`, `NOT_RUN`, `NOT_REVIEWED` bedeuten ausdrücklich kein bestandenes System. Eine maschinelle Script-Probe dieses Architekturpakets erzeugt keinen Gate-A-PASS für reale Projekte.
