---
id: ifa.p10.06_offline_adapter_failures
title: "P10.06 — Offline-Modus, externe Tools, Consent und Recovery"
version: 1.1.0
phase: P10
status: ARCHITECTURE_NORMATIVE_DOCUMENTED_NOT_IMPLEMENTED
document_type: normative_architecture

requirements:
  - IFA-SEC-004
  - IFA-SEC-007
  - IFA-SEC-008
---

# P10.06 — Offline-Modus, externe Tools, Consent und Recovery

**Authority:** P00 v1.0.0 und die unveränderten P01–P09-Originalverträge; P10 ist ausschließlich für Querschnittssicherheit, QA, Nachweise und Freeze-Governance zuständig. **Keine Änderung** an bestehenden Owner-Verträgen. **Produktgrenze:** IFA konfiguriert, paketiert, importiert, prüft und dokumentiert; sie führt keine KI, Agenten, Build-, Test- oder Projektprogramme aus.

## Standardbetrieb
Vollständige manuelle Bedienung ist ein erstklassiger Workflow: kopierbarer Prompt, ZIP/Datei-Export, Nutzerübergabe, lokale Importdateien, deterministische Prüfberichte und manuelle Checklisten. Kein Onlinekonto, keine vorausgesetzte API, keine obligatorische Agentenintegration. Ein Benutzer kann separate Provider pro Phase/Work Unit und mehrere spätere Zielmodelle wählen.

## Optionale Adapter
Ein Adapter deklarariert eindeutige ID/Version, verwendbaren Transport (`FILE`, `ZIP`, `CLIPBOARD`, `OS_SHARE`, `IPC`, `DEEPLINK`), eigene Capability-Grenzen und einen sicheren Ziel-Identifier. Die Anwendungsseite erteilt niemals eine Capability zum Ausführen von KI, Code, Shell oder Testjobs. Tool-spezifische externe Verarbeitung ist Verantwortung des Ziel-Tools, nach explizitem Nutzerhandoff. Deep-Link-/CLI-Parameter dürfen nicht aus untrusted Strings zu neuen Befehlen werden; nur fest definierte Adapterpfade und gesonderte Freigaben.

## Senden, Bestätigung, Rückgabe
* `EXPORTED` bedeutet lokale Datei/Payload bereitgestellt; nicht `DELIVERED`.
* `DISPATCHED` bedeutet Transportversuch unter gültiger Einwilligung; nicht `AGENT_STARTED`.
* `ACKNOWLEDGED` nur bei überprüfbarer transportbezogener Quittung; unklare Tool-Antwort ergibt `UNKNOWN`.
* `RETURNED` benötigt konkrete Bytes und Herkunfts-/Attempt-Verifikation; nicht Gate-PASS.
* `SAFE_TO_PARSE` ist P08-Quarantänestatus nach technischer Preflightprüfung; nicht `APPROVED`.

## Batch-/Fragment-Verfahren
Jedes Teilpaket hat `batch_id`, `fragment_id`, `parent_handoff_id`, `index`, `expected_count`, `source_digest`, `content_hash`. Reassembly ist nur dann vollständig, wenn alle Indizes eindeutig vorkommen, Hashes stimmen, und die zusammengesetzte Bytestruktur den Parent-Manifest-Digest erreicht. Fehlende Fragmente: `PARTIAL`; Wiederholung: idempotent bei Bytegleichheit; neu kodierte gleiche ID: `CONFLICT`. Keine stillen Summarize-/Omit-Schritte bei Kontextüberlauf.

## Recovery
Bei Toolabsturz, Nutzerabbruch, Offline-Wechsel, Timeout oder uneindeutiger Quittung bleibt der konkrete Versuch auf seinem letzten **belegten** Transportstatus. Der Nutzer kann Handoff lokal erneut exportieren; die Kopie erhält stabile Parent-IDs und eine neue Attempt-ID. Stale Ergebnisse werden als Kandidaten archiviert, aber nicht auf aktuell genehmigte Pakete umgeschrieben. Ohne optionales Tool funktionieren Import/Export und alle dokumentierten Gates weiterhin.

## Kompatibilität
P08 bleibt Transport-Owner; P10 definiert Sicherheits- und Failover-Gates. Keine namentliche Abhängigkeit zu einer bestimmten Agenten-App oder Provider-Cloud.

**Normative Requirement-Zuordnung (P10-Korrektur v1.1.0):** `IFA-SEC-004`, `IFA-SEC-007`, `IFA-SEC-008`. Die IDs sind jetzt direkt in dieser Vertragsrevision verankert; die inhaltliche Regel bleibt unverändert.
