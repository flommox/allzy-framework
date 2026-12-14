---
id: ifa.p05.04
phase: P05
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04
requirement_anchors: IFA-GEN-003
language: de
---

# P05.04 — Safe Genesis Import

**Normstatus:** Verbindlicher P05-Architekturvertrag; kein implementiertes System und keine autorisierte KI-Ausführung. P00 ist unveränderliche höhere Quelle, P01–P04 sind konsumierte, nicht überschreibbare Vorphasen.


## 1. Threat Model und Quarantäne
Alle Imports sind untrusted, selbst wenn sie von einem zuvor ausgewählten Agenten stammen. Import läuft in einem nicht ausführenden Stagingbereich. Archiveinträge werden erst nach vollständiger Preflightprüfung gespeichert; keine Referenz auf extrahierte Bytes darf eine Freigabe vorwegnehmen.

## 2. Verbindliche Preflight-Reihenfolge
1. Format-Signatur statt nur Dateiendung verifizieren; verschachtelte ZIPs sind keine pauschal sichere Umgehung.
2. Budget-/Quotenpolitik aus P10 konsumieren: zulässige Größe, Anzahl, Rekursion, Dekompressionsverhältnis, zulässige Medienformate. Bis P10 festgelegt sind, sichere lokale Limits konfigurieren und `BLOCKED_POLICY_UNDEFINED` statt unlimitierter Extraktion.
3. Pfade POSIX-normalisieren, absolute/`..`/Unicode-Normalisierungs-/Case-Kollisionen, Symlinks/Hardlinks/Devices, ADS und versteckte Duplikate zurückweisen.
4. Kein Ausführen von eingebettetem Quellcode, Makros, Skripten, Paketinstallern oder Post-Import-Hooks; kein aktives Rendern untrusted HTML.
5. Alle Originalbytes hashen, Quarantäne anlegen, anschließend nur zulässige Dateitypen textlich sicher parsen.
6. `origin_handoff_id` und `source_snapshot_id` über P03 zuordnen; mehrere plausible Handoffs → manuelle Zuordnung, niemals die jüngste blind wählen.
7. Bei Hash-/Source-/Revision-Mismatch importieren höchstens als isolierten Candidate; `STALE`/`BLOCKED`, keine bestehende Approval überschreiben.
8. Erst nach vollständigem Preflight atomar committen; bei Abbruch Rollback ohne Fragment-Freigabe.

## 3. Importvarianten
- **ZIP:** Manifest optional, aber genau ein normativer Genesis-Master muss entweder aus dem Manifest eindeutig oder durch Nutzerzuordnung identifizierbar sein.
- **Einzeldatei:** Erforderliche Metadaten über Import-Hülle und Nutzerwahl. Originalbytefolge bleibt unverändert.
- **Mehrere Dateien:** Konfliktfrei nach ID und Hash zuordnen. Fehlende Datei darf nicht als leere, erfüllte Quelle normalisiert werden.
- **Legacy-Archive:** Veraltete/fehlende Standardnamen erfordern Mapping und können `NEEDS_REVIEW` auslösen; kein silent repair.

## 4. Ergebnisse
`SAFE_STAGED`, `REJECT_UNSAFE_ARCHIVE`, `BLOCKED_SOURCE_OR_POLICY`, `NEEDS_MAPPING`, `STALE_CANDIDATE`, `READY_FOR_SOURCE_REVIEW`. Technische Gültigkeit, Quellautorität und fachliche Abnahme bleiben drei getrennte Entscheidungen.

## 5. Fehlerfälle
Zip-Slip, Symlink, Zip-Bomb, korruptes CRC, widersprüchliche gleichnamige Master, falsche Archivsignature, falscher Hash, Entitlement-/Consent-Lücke, altes Projekt-Revisionstoken, Unicode-Dateinamenskollision. Kein Fehler darf neue normative Inhalte erzeugen.
