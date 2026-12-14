---
phase: P11
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: normative_architecture_documentation
contract_id: P11-SEC-009
requirement_id: YYSCC-SEC-009
---

# P11-SEC-009 – Storage Retention & Export

**Owner:** P11 / `SECURITY` · **Normative Quelle:** P00 `YYSCC-SEC-009` · **Status:** Architektur spezifiziert, nicht produktiv implementiert.

## Datenlebenszyklus
P08 besitzt die Evidence-Klassifikation; P11 bindet operativ alle Orte: Eingangs-Snapshots, Parser-Cache, Sandbox-Files, Logs, Temp, Checkpoints, Quarantine, Reports, Exporte, Backup und optional externe Speicher. Jeder Record hat `classification`, `purpose`, `owner`, `storage_scope`, `retention_policy_id`, `created_at`, `purge_due`, `export_allowed`, `remote_copy_inventory`, `legal_hold` und Zugriffsgrenzen.

## Aufbewahrungsregeln
Es gibt keinen global vorgeschriebenen Aufbewahrungszeitraum. Der autorisierte Host setzt Fristen passend zu Anforderungen und Datenschutz; ein leeres Limit bedeutet nicht automatisch unbegrenzt. Nach Frist oder autorisiertem Löschauftrag folgen Löschplan, Quarantine/Backup-/Replicas-Abgleich, verifizierbarer Tombstone und minimaler Audit-Receipt. Technisch nicht bestätigte externe Löschungen werden als `PENDING_EXTERNAL_DELETE` ausgewiesen und niemals als erfolgreich behauptet.

## Tradeoff: Evidence-Retention vs. Löschen
Löschung kann frühere Detached-Audits unreproduzierbar machen. Der Checker darf kein historisches PASS dauerhaft garantieren, wenn Belegbytes fehlen oder der Trust-Snapshot abgelaufen ist. Der Retention-Plan dokumentiert diese Abwägung; Datenhaltung darf nicht allein zur Erhaltung eines grünen Status verlängert werden. Bei Legal Hold muss die Berechtigungsquelle validiert und der Zugriff besonders beschränkt sein.

## Export und Provenienz
Jeder Export nennt Ziel, Empfängerrolle, Datenklasse, verschlüsselte/geschützte Transportoption, Redaction-Map, Hash der exportierten Bytes, Referenz auf unveränderten Original-Digest und expire-/revocation-Regeln. Öffentliche Links, fremde Share-Buckets und Vendor-Accounts dürfen nie Default sein. Ein Export ist kein Gate-Entscheid und kein Beweis, dass Empfänger alle Artefakte lesen kann.

## Tests
Permanente öffentliche Reports, Backup-Reste nach behaupteter vollständiger Löschung, unautorisierter Legal Hold, ungeprüfte Exports in andere Trust-Domäne und verlorene Referenzen sind Negativfälle. Ein vollständig lokal redigierter und dokumentierter Export kann zulässig sein.


## Owner-/Gate-Grenze
Das Dokument normiert ausschließlich die P11-Betriebs- und Sicherheitsgrenze. P02/P03 definieren Baseline/Abdeckung, P04 entscheidet das Release-Gate, P05/P06 liefern Prüfkandidaten, P07 KI-Advisories, P08 qualifiziert Evidenz, P09 übergibt Reparaturen, P10 stellt Exporte und Integrationsports bereit. Keine P11-Kontrolle darf eine positive Release-Entscheidung allein erzeugen. Unbekannte Hostfähigkeiten bleiben blockierende Unsicherheit.
