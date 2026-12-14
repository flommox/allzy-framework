---
id: ifa.p10.03_privacy_secrets_consent
title: "P10.03 — Privacy, Secrets, Consent und Rechteklärung"
version: 1.1.0
phase: P10
status: ARCHITECTURE_NORMATIVE_DOCUMENTED_NOT_IMPLEMENTED
document_type: normative_architecture

requirements:
  - IFA-SEC-006
  - IFA-SEC-007
  - IFA-SEC-008
  - IFA-AUD-008
---

# P10.03 — Privacy, Secrets, Consent und Rechteklärung

**Authority:** P00 v1.0.0 und die unveränderten P01–P09-Originalverträge; P10 ist ausschließlich für Querschnittssicherheit, QA, Nachweise und Freeze-Governance zuständig. **Keine Änderung** an bestehenden Owner-Verträgen. **Produktgrenze:** IFA konfiguriert, paketiert, importiert, prüft und dokumentiert; sie führt keine KI, Agenten, Build-, Test- oder Projektprogramme aus.

## Prinzip
**Local-first ist bindend:** Projektdaten, Handoff-Aufträge und Agentenrückgaben bleiben lokal, bis der Benutzer einen konkreten Export anstößt. Die App verlangt weder ein Konto noch Cloud-/Provider-Schlüssel noch Telemetrie. Drittanbieter sind vollständig optional. Der Anwender besitzt die Wahl, nur bestimmte Quellen für ein Handoff freizugeben.

## Data-Classification vor Versand
Klassen: `PUBLIC`, `PROJECT_INTERNAL`, `PERSONAL_DATA`, `SECRET_CANDIDATE`, `UNKNOWN`. Jeder Export erhält einen tatsächlichen Dateisatz mit relativen Namen, Bytegrößen, Dateitypen, Eingabehashes, Ziel-Toolprofil und einen optionalen redigierten Inhaltsüberblick. Detektoren für Credentials, API-Tokens, `.env`, private Schlüssel, E-Mail-Adressen und absolute Benutzerpfade sind lediglich Hinweise; ein negatives Heuristikergebnis ist **kein** Nachweis von Unbedenklichkeit. Fehlende Klassifikation heißt `NOT_ASSESSED`, nie `CLEAN`.

## Erlaubnisgrundlage
Consent `actor_id`, `target_tool_profile_id`, `target_channel`, `project_snapshot_id`, `source_manifest_digest`, `selected_file_refs[]`, `rights_scope`, `preview_digest`, `created_at`, `expires_at`, `revoked_at`, `user_action_evidence_ref`. Nur unmittelbar nach klarer Nutzeraktion darf ein Transport-Adapter den autorisierten, unveränderten Satz übertragen. Bei anderem Empfänger, Revision, Dateisatz, Profil, Zweck oder Widerruf gilt der Grant als nicht mehr gültig. Automatische Wiederholungen erfordern dieselbe exakt bestätigte Freigabe innerhalb ihrer Grenzen; neue Daten nicht im Hintergrund „nachschieben“.

## Secrets
Keine Klartext-Keys in Prompt-Texten, JSON-Manifests, Archiveinträgen, generierten Logs, Clipboard-Vorschauen oder KI-Handoffs. Optionaler Credential-Adapter nutzt OS-Secure-Storage/Secret-Handle, nur soweit für autorisierten Transport nötig. Secret-Scanner blockiert eindeutig erkannte Geheimnisse bis zur Entfernung oder einer dokumentierten zulässigen alternativen Übertragung; ein universeller „ignorieren und exportieren“-Knopf ist nicht automatisch erlaubt. Löschen/Retention, Backup-Einschlüsse und Logs werden projektspezifisch explizit dokumentiert.

## Historische Vorlagen und Lizenz
Die P04–P06-Quellen beweisen Bytes/Hashes, **nicht** Rechte. P10 darf ohne überprüfbare Lizenz-/Urheberrechtsgrundlage keinen öffentlichen Weitergabe-PASS für Originalvorlagen erteilen. Der P10-Archivdownload ist als internes Architektur-/Evidenzpaket zu behandeln; für eine öffentliche Open-Source-Distribution werden nicht freigegebene Quellen separat entfernt oder durch rechtmäßig lizenzierte Ersatzquellen ergänzt, dann alle abhängigen Manifeste und Tests erneut auditiert. Rechtliche Freigabe ist eine echte externe Owner-Entscheidung.

## Auditaufzeichnungen
Consent, Export Preview und Receipt sind separate Evidenztypen. Receipt bedeutet nicht erfolgreiche Agentenarbeit oder Gate-PASS. Protokolle speichern nach Möglichkeit hashes statt sensiblem Inhalt; Redaction beeinträchtigt nicht die Nachprüfbarkeit der Input-Bytes im lokalen Content Store. Nutzer erhält Export-/Lösch- und Restore-Kontrollen ohne Pflichtserver.

**Normative Requirement-Zuordnung (P10-Korrektur v1.1.0):** `IFA-SEC-006`, `IFA-SEC-007`, `IFA-SEC-008`, `IFA-AUD-008`. Die IDs sind jetzt direkt in dieser Vertragsrevision verankert; die inhaltliche Regel bleibt unverändert.
