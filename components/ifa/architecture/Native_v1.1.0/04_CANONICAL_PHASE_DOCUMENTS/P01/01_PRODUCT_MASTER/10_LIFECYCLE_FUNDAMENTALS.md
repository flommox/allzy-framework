---
id: ifa.p01.10
document_type: product_architecture
phase: P01
status: P01_DOCUMENTED_ARCHITECTURE
version: 1.0.0
p00_baseline_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
source_authority: P00_ARCHITECTURE_BASELINE_FROZEN
language: de
---

# P01.10 — Lebenszyklus, Gates und Source-Revisionen

## Zwei verschachtelte Verläufe

Der **Projektmethoden-Verlauf** (`Genesis → Segmentation → Modularization → Specification → Execution`) ist dauerhaft sichtbar. Innerhalb einer Methode existiert der **Handoff-Verlauf** (`DRAFT → READY → EXPORTED → AWAITING_RESULT → RETURN_RECEIVED → VALIDATING → {PASSED/FAILED/NEEDS_REVIEW/BLOCKED} → {APPROVED/REPAIR_REQUESTED/RETRY}`). Die Zustandsobjekte dürfen nicht ineinander kollabieren: ein Projekt kann in Execution sein, während mehrere Work Units jeweils unterschiedliche Handoff- und Gate-Stände besitzen.

## Getrennte Statusachsen

1. `work_status`: Bearbeitungsfortschritt (unstarted, in_progress, returned, completed).
2. `verification_status`: tatsächlicher Check (not_checked, blocked, failed, needs_review, passed).
3. `approval_status`: Governance (not_submitted, pending, approved, rejected, revoked).
4. `freshness_status`: Quellenstand (current, stale, superseded).
5. `delivery_status`: Transportstatus (prepared, copied, downloaded, dispatched, acknowledged_unknown).

Ein abgeschlossener Copy-Vorgang setzt höchstens den `delivery_status`. Ein durch Benutzer gesetztes Häkchen setzt nur einen `work_status`. Ein nicht belegter Test kann nicht `verification_status = passed` verursachen. P03 definiert exakte State Tables und Konfliktreihenfolge; P01 fixiert die Semantik.

## Gate-Vorbedingungen und Konsequenzen

| Gate | Pflichtinputs | Prüfnachweise | Erfolgsfolge | Fehlerfolge |
|---|---|---|---|---|
| Genesis-Quellenfreigabe | ZIP/Dateien, Version, Source Manifest | sichere Struktur + Quellenreview | Segmentation erlauben | Blocker/Korrektur, keine Folge-Spec |
| Segmentation-Review | bestätigte Genesis, Blocks + Sourcebezug | Coverage, keine ungedeckte Erfindung | Modularization erlauben | fehlende Quellen/Reviews nachfordern |
| Module Plan Approval | genehmigte Segmentation, Module/Submodules/Owner/Abhängigkeitsplan | eindeutige Ownership, Graph, Review | Yin/Yang-Handoffs erlauben | `REPAIR_REQUIRED`/`BLOCKED` |
| Gate A | aktuelle genehmigte Module, vorhandene Framework Templates, externes Yin/Yang | Struktur, Paarung, Source Coverage, semantischer Review | freigegebener Spec-Stand | Repair/Review/Blocker |
| Gate B | genehmigte Yin/Yang, genehmigte Work Units, extern erstellte drei Docs | Work Units, Contract Slices, Acceptance Coverage | Implementation Handoffs freigegeben | Repair/Review/Blocker |
| Gate C | freigegebene Docs, ausgewählte Unit, Code Return, externe Evidenz | statische Konformität + vorhandene Tests | Unit Accepted | Repair/`NOT_RUN`/Blocker |
| Package Close | alle Units accepted, Handoffs und Prereqs gültig | Aggregation auf aktuelle Source | Package Accepted | offen/stale/blocked |
| Project / Release | vollständige Packages, Cross-Package-Integration, belegte externe Tests | unabhängige gesamtweite Evidence | Project Accepted nur bei vollem Nachweis | ausdrücklich nicht releasebereit |

## Invalidation-DAG

Source-Snapshot `S1` → Segmentation `G1` → Module/Work Unit Plan `M1` → Yin/Yang `Y1` → Docs `D1` → Code+Evidence `C1` → Unit Gate `U1` → Package `P1` → Project Gate `R1`. Ändert sich S1 zu S2, wird nicht automatisch der historische Snapshot gelöscht. Für nachweisbar abhängige Kanten müssen nachgelagerte Freigaben neu bewertet werden. Wenn betroffene Kanten unbekannt sind, darf kein als aktuell ausgegebener alter PASS fortgeschrieben werden.

**Ownership-Drift:** Package A darf nicht nachträglich Verantwortung von Package B annehmen. Änderung des genehmigten Plans ist eine Quellrevision mit impact-review, nicht freies Re-Packaging. Auch ein Modelwechsel darf keinen neuen Primary Scope erzeugen.

## Parallelität und Retry

Parallelität betrifft **externe Bearbeitung**, nicht autonome Jobsteuerung durch die IFA. Zwei unabhängige Units können unabhängig exportiert werden, wenn ihre genehmigten Prereqs erfüllt sind. Rückimporte mit ungleicher Parent-Revision werden separat erfasst und als stale oder conflict bewertet. Identische Return-Bytes dürfen dedupliziert, unterschiedliche mit identischer ID müssen als Konflikt behandelt werden. `RETRY` erzeugt eine neue Attempt-ID, nicht stillen Ersatz einer früheren evidenzgebundenen Freigabe.

## Liveness

Der User muss bei jedem zulässigen Zustand mindestens eine konkrete nächste Aktion sehen: importieren, Vorlage bereitstellen, extern korrigieren lassen, menschlichen Review erfassen, anderes Profil wählen, Handoff exportieren oder bewusst abbrechen. Eine fehlende optionale Integration darf keinen Endzustand ohne manuellen Pfad erzeugen.

## Fehler- und Status-Taxonomie

`BLOCKED_SOURCE_INCOMPLETE`, `BLOCKED_TEMPLATE_MISSING`, `BLOCKED_PROFILE_OR_SIZE`, `NEEDS_REVIEW`, `REPAIR_REQUIRED`, `STALE_SOURCE`, `RETURN_UNKNOWN_ORIGIN`, `PARTIAL_BATCH`, `ADAPTER_UNAVAILABLE`, `EVIDENCE_NOT_RUN`, `EVIDENCE_UNVERIFIED`. P03/P05–P10 definieren genaue Codes, nicht das UI-Ausgabeschema in P01.
