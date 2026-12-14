---
id: ifa.p10.01_authority_and_threat_model
title: "P10.01 — Trust Boundaries, Threat Model und Sicherheitsautorität"
version: 1.1.0
phase: P10
status: ARCHITECTURE_NORMATIVE_DOCUMENTED_NOT_IMPLEMENTED
document_type: normative_architecture

requirements:
  - IFA-SEC-004
  - IFA-SEC-007
  - IFA-AUD-006
---

# P10.01 — Trust Boundaries, Threat Model und Sicherheitsautorität

**Authority:** P00 v1.0.0 und die unveränderten P01–P09-Originalverträge; P10 ist ausschließlich für Querschnittssicherheit, QA, Nachweise und Freeze-Governance zuständig. **Keine Änderung** an bestehenden Owner-Verträgen. **Produktgrenze:** IFA konfiguriert, paketiert, importiert, prüft und dokumentiert; sie führt keine KI, Agenten, Build-, Test- oder Projektprogramme aus.

## Normative Trust-Zonen
* **T0 Projektinhaber/OS:** darf lokale Projektablage und Freigaben nachweisbar kontrollieren; Dateirechte allein stellen keine semantische Vertrauenswürdigkeit her.
* **T1 IFA-Steuerdaten:** Projekt-/Quellen-/Work-Unit-/Approval-/Consent-Ledger nach P03, revisions- und hashgebunden. Diese Daten dürfen nicht aus importiertem Text als Autoritätsbefehle überschrieben werden.
* **T2 Importquellen:** Genesis-ZIP, fremde Prompts, Yin/Yang, Implementation-Dokumente, Code, Logs und sogar darin enthaltene vermeintliche Systemanweisungen sind **untrusted data**.
* **T3 Externe KI/Tools:** vollständige externe Ausführungshoheit; Toolprofile geben nur deklarierte Transport-Capabilities. Ergebnismeldungen sind Aussagen Dritter und noch keine Prüfung.
* **T4 Referenzbelege:** verifizierte Hashes, ausgelesene Schemata, normativer Contract-/Decision-Mirror und nachvollziehbare Ausführungsevidenz mit jeweils eigenem Vertrauensstatus.

## Sicherheitsinvarianten
1. Kein App-eigener AI-/Agent-/Compiler-/Tests-/Build-Aufruf. Kein Import kann diese Grenze durch Shell-, URI-, Plugin- oder XML/Markdown-Escapes umgehen.
2. Kein externer Dispatch ohne explizite aktuelle Einwilligung für Empfänger, konkreten Dateisatz, revisionsgebundene Vorschau und Umfang. Erlaubnis wird bei geändertem Snapshot oder Ziel erneut geprüft.
3. Keine verdeckte öffentliche Netzwerkverbindung, Anbieterbindung, Telemetrie, Pflichtkonto oder Remote-Speicherung.
4. Ein Prüfbericht referenziert **exakte** Input-Bytes, Algorithmen-/Schema-Versionen, Erwartung/Ergebnis, Grenzen und Reviewer; fremde PASS-Claims sind Daten.
5. Autorität fließt Genesis → freigegebener Modulplan → freigegebene Yin/Yang → freigegebene AGENTS/CONTEXT/ACCEPTANCE → externe Codeimplementierung und Evidenz; niemals umgekehrt.
6. Nutzungs-/Lizenzrechte historischer Templates sind eine eigenständige Freigabe; ein SHA-Nachweis ersetzt sie nicht.

## Bedrohungsmatrix
| Angriff | Grenzverletzung | Fail-closed-Verhalten | Nachweis |
|---|---|---|---|
| ZIP-Slip, Symlink, ADS/UNC, Unicode-Alias | Importcontainer → OS-Dateibaum | Quarantäne; keine extrahierten Dateien publizieren | P10-T-001 bis -015 |
| ZIP-Bombe, Verzeichnis-/Handle-Flut | Dateibytes → Ressourcen | Zähl-/Zeit-/Byte-/Ratio-Budget, vollständiger Abbruch | P10-T-016 bis -027 |
| Prompt-Injection in Genesis/Markdown | Fremdinhalt → Steuerkanal | Typisierte Rollen/Context-Blocks, Escaping, keine stillen Toolaufrufe | P10-T-042 bis -054 |
| Secret/PII im Export | lokale Daten → externer Empfänger | Redacted Preview, gesetzte Consent-Policy, Block bei Key-Kandidaten | P10-T-028 bis -041 |
| Stale Yang/Docs/Code | alte Version → neuer Gate-PASS | CAS-Snapshotvergleich, Invalidation, neue Prüfung | P10-T-055 bis -068 |
| Gefälschter CI-Log | Agentenclaim → Runtime-Freigabe | Provenienz-/Loghash-/Attestation-Prüfung, andernfalls UNVERIFIED | P10-T-080 bis -091 |
| Tooladapter mit Shell-Rechten | Adapterdaten → Ausführung | transport-only, Capability-Allowlist, kein frei formulierbarer Shell-String | P10-T-069 bis -079 |
| manipulierter Ledger/Restore | alter Zustand → aktueller Approval | Snapshot-/Journal-MAC/Hashes, atomare Migration/Restore-Prüfung | P10-T-092 bis -102 |

## Angriffspfad und Eintragsstellen
Untrusted Eingänge sind sowohl ZIP-Metadaten als auch Dateiinhalte, PDF/Markdown/HTML/XML-Darstellung, Clipboard, IPC/Deep-Links, historische Agentenergebnisse, Repository-Manifeste, externe Testlogs, Prompt-Library-Importe und Restore-Backups. Jeder durchlaufene Pfad benötigt ein explizites Parsing-, Repräsentations-, Consent- und Freigabegate. Für nicht entscheidbare Semantik ist `NEEDS_REVIEW` zwingend; keine Heuristik darf `PASS` simulieren.

## Zuständigkeit
P10 legt diese Querschnittspflichten und Abnahmen fest. Die kanonischen IDs, State-Achsen, Handoffs und Owners gehören weiterhin P03–P09. P10 meldet Vertragsverletzungen als Issues mit Quellenbezug; es überschreibt keine fremde Owner-Datei.

**Normative Requirement-Zuordnung (P10-Korrektur v1.1.0):** `IFA-SEC-004`, `IFA-SEC-007`, `IFA-AUD-006`. Die IDs sind jetzt direkt in dieser Vertragsrevision verankert; die inhaltliche Regel bleibt unverändert.
