---
phase: P11
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: normative_architecture_documentation
contract_id: P11-SEC-011
requirement_id: YYSCC-SEC-011
---

# P11-SEC-011 – Secure Update & Schema Migration

**Owner:** P11 / `SECURITY` · **Normative Quelle:** P00 `YYSCC-SEC-011` · **Status:** Architektur spezifiziert, nicht produktiv implementiert.

## Migrationsregel
Jede neue Schema-, Plugin-, Policy-, Toolchain- oder Reportversion ist explizit. Legacy-Artefakte dürfen nicht aufgrund gleichnamiger Felder als neue gültige Evidenz gelesen werden. P02 besitzt die Normrevision, P08 die Qualifikation und P10 das öffentliche Format; P11 beschreibt den sicheren operativen Migrationspfad.

## Compatibility-Matrix
Für jede Paarung `(from_schema, to_schema, format, adapter, policy_digest)` ist eine deterministische Entscheidung nötig: `READ_ONLY_COMPATIBLE`, `MIGRATION_REQUIRED`, `REVERIFY_REQUIRED`, `INCOMPATIBLE`, `UNSUPPORTED`. Default für unbekannten Major ist `UNSUPPORTED`; fehlende Transformationsregel führt zu Blockade statt Best-Effort-Parsing.

## Release-/Rollback-Protokoll
1. Vertrauenswürdige Distribution mit überprüftem Digest/Signatur (sofern Host-Policy dies fordert), autorisierter Version und geplanter Downgrade-/Rollback-Grenze.
2. Read-only Dry-Run gegen Legacy-Manifest, Compatibility-Plan und Platz-/Budgetprüfung; alte Daten bleiben unverändert.
3. Transactional Migration in neues Ziel, separate Output-Digests und provenance-basiertes Mapping; atomarer Commit nur nach Validierung und unabhängiger Sicherheitsprüfung.
4. Bei Crash/Fehler vollständige Rücknahme der uncommitted Outputs; nie stilles Fallback auf ein älteres, verwundbares Plugin.
5. Evidence-PASS wird **nicht** migriert. Nach jedem migrationsrelevanten Trust-/Baseline-/Policy-/Codewechsel erfolgt P08-Neuqualifizierung und vollständiges P04-Release-Gate.

## CVE-/Vulnerability-Handling
Ein sicherheitsrelevanter Dependency-Advisory kann betroffene Qualifikation invalidieren; Fund- und Auditkanäle benötigen verlässliche Zuordnung zu konkreten Artefakten. Offline-Betrieb bedeutet nicht automatische Echtzeit-Vulnerability-Abfragen. Der Operator muss offline gepflegte advisory snapshots oder eine ausdrücklich freigegebene Remote-Quelle nutzen und Datenalter kenntlich machen.

## Tests
Gleiche Felder in inkompatiblem Major, Signatur-Downgrade, Rollback nach Crash, alter PASS auf neuem Tool-Hash, Dependency-Swap und Migration ohne Plan werden abgewiesen. Ein reines lesendes, als kompatibel ausgewiesenes Altformat bleibt als Historical Data zugreifbar, nicht automatisch konform.


## Owner-/Gate-Grenze
Das Dokument normiert ausschließlich die P11-Betriebs- und Sicherheitsgrenze. P02/P03 definieren Baseline/Abdeckung, P04 entscheidet das Release-Gate, P05/P06 liefern Prüfkandidaten, P07 KI-Advisories, P08 qualifiziert Evidenz, P09 übergibt Reparaturen, P10 stellt Exporte und Integrationsports bereit. Keine P11-Kontrolle darf eine positive Release-Entscheidung allein erzeugen. Unbekannte Hostfähigkeiten bleiben blockierende Unsicherheit.
