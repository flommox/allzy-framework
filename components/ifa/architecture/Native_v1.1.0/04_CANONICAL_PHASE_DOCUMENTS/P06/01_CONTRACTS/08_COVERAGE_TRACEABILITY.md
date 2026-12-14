---
id: ifa.p06.08
phase: P06
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05
requirement_anchors: [IFA-YYA-008, IFA-YYA-011]
language: de
---

# P06.08 — COVERAGE_TRACEABILITY

**Normstatus:** Verbindlicher P06-Architekturvertrag. Keine Softwareimplementierung und kein erfolgreicher Laufzeit- oder KI-Test wird behauptet. Normative Vorphasen bleiben byteunverändert; diese Phase besitzt ausschließlich die Yin/Yang-Auftragserstellung, Eingangsprüfung, Gate-A-Abnahme, Reparatur und Übergabe an P07.

## Dreistufiger Tracegraph
1. Genesis/Human-Requirement (`source_slice_id`) → P05-Segmentation-Block/Modul/Primary Owner.
2. P05-Quelle → Yin-Normpassage (`yin_spec_id`, `yin_clause_ref`) oder genehmigter Scope-Exclusion mit Approval.
3. Jede implementierungsrelevante Yin-Regel → Yang-Normpassage (`yang_spec_id`, `yang_clause_ref`) oder explizit blocking `UNRESOLVED_CONTRACT_GAP`.
Jede Edge bindet `source_snapshot_id`, `source_hash`, `plan_revision`, `relation_type`, `evidence_ref`. Stringbasierte Zufallsähnlichkeit ist kein gültiger semantischer Coverage-Nachweis.

## Mechanische versus semantische Validierung
Deterministisch verifizierbar: ID-/Hash-Auflösung, referenzieller Graph, Uniqueness, Reachability aller Pflichtslice-IDs, Pflichtdokumente und formale Template-/Sprachdeklarationen, Cross-Module-Ref-Zyklen und Ownership. Nicht allein durch Parser verifizierbar: ob zwei Texte dasselbe Human Intent wirklich bedeuten, ob Sicherheitsrestriktionen erhalten blieben, ob Yang technische Entscheidungen eine erlaubte Interpretation von Yin darstellen. Diese bleiben `NEEDS_REVIEW` mit expliziter fachlicher Freigabe.

## Negative Coverage
- Genesis `delete-own-document-only` → Yin ohne Ownershipregel: `FAILED_UNCOVERED_REQUIREMENT` (wenn die ID eindeutig fehlt).
- Genesis Restriktion in Yin vorhanden, Yang unbedingter Delete-API: semantische Vertragsabweichung, kein automatischer PASS selbst bei vollständigen IDs.
- Der Agent setzt für eine fehlende Genesis-ID eine erfundene Quell-ID: `FAILED_UNKNOWN_SOURCE`.
- `OUT_OF_SCOPE_APPROVED` ohne tatsächlichen, sourcegebundenen menschlichen Approval: `FAILED_UNAPPROVED_EXCLUSION`.
- Kritische Requirement hat ausschließlich einen `NOT_APPLICABLE`-Test ohne Begründung: `NEEDS_REVIEW`/`FAILED_SECURITY_COVERAGE`.

## Aggregation
Alle obligatorischen SourceSlices des genehmigten Plans müssen in der Coverage-Karte genau mit freigegebener Lösung (Yin→Yang bzw. gültige, genehmigte Ausnahme) erscheinen. Wenn eine erforderliche fachliche Inhaltsprüfung unbewiesen ist, ist das Gesamtgate `SPEC_NEEDS_REVIEW`. Cross-Package-Kontexte mit fehlenden Abhängigkeiten dürfen nicht unabhängig als vollständig geprüft ausgegeben werden. Der P07-Output darf nur Current Approved Contract Slices konsumieren.

## Umgang mit abgeschnittenem Kontext und Mehrfachplattformen
Eine fehlende Yin-/Yang-Referenz darf nicht mit einer aus ähnlichen Textstellen berechneten „wahrscheinlichen“ Zuordnung als abgedeckt markiert werden. Jede geforderte Plattformvariante eines Slice muss sich aus dem gültigen Onboarding-/Genesis-Targetset herleiten; wurde Web und Desktop freigegeben, aber nur Web im Yang berücksichtigt, führt das zu `NEEDS_REVIEW_PLATFORM_COVERAGE` oder bei prüfbarer Lücke `FAILED_UNCOVERED_REQUIREMENT`. Der Source-Graph bleibt vollständig lesbar, auch wenn der externe Agent seine Arbeitsaufgabe zur Kontextbegrenzung in getrennte Handoffs aufteilt.
