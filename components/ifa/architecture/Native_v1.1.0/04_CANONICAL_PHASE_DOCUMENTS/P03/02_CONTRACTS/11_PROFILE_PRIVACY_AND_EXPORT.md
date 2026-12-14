---
id: ifa.p03.11_profile_privacy_and_export
phase: P03
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
p02_sha256: 68787e63a90789c64f358a77f2b25b671a45f05d7b1ebe0043ec6ba42f6f82bd
requirement_anchors: IFA-DAT-005, IFA-DAT-006, IFA-DAT-012
language: de
---

# P03.11 — Profilvererbung, Datensparsamkeit und portable Exporte

## Mehrfachauswahl und Modellprofil
`project.target_platform_ids[]` ist eine beliebige nichtleere Kombination gültiger `TargetPlatform`-Records (z. B. Desktop+Web ohne Mobile). Runtime-OS der IFA ist davon unabhängig. Globaler Default → Projektauswahl → Stage-Default → Handoff-Override; pro Handoff werden **die konkret gewählten, versionierten Profile** festgehalten. Ein Default ist nur Vorschlag; keine inhaltliche Autorität.

## Private Provider-/Prompt-Metadaten
Globale Profile dürfen lokal in eigener User-Konfiguration liegen. Ein Projekt speichert für Reproduzierbarkeit nur `profile_id`, `revision`, `format_profile_ref` und `template_sha256`; zum offline nachvollziehbaren Export darf ein sanitisiertes öffentliches Format-/Promptprofil bei ausdrücklichem Consent mitgeliefert werden. Kein API-Key, Credential, Cloudaccount, Secret Handle, privat gespeicherter Token oder Session-Cookie im Handoff.

## Sanitization
Ein exportfähiges `handoff_export` nutzt explizite Allowlist (`handoff_id`, `project_id`, Stage, Snapshot-Hashes, Package-/Unit-IDs, Ziel-Plattformen, Outputvertrag, angeforderte Promptdatei-Bytes, neutrale Format-IDs, benötigte Source-Slices). Alles andere standardmäßig nicht exportieren. Redaction-Warnung bei verdächtigen Tokens; **heuristische Checks können nicht garantieren, dass keine Secrets enthalten sind**. User sieht zu exportierende Dateien und bestätigt. Soll das Exportpaket private Originalquellen enthalten, braucht es bewusste Scope-/Datenfreigabe.

## Projekt-Backup vs externer Handoff
Ein vollständiges lokales Projektbackup darf nach expliziter Nutzerentscheidung mehr private Metadaten enthalten; es benötigt Schutz-/Passwort-/Speicherhinweise, wobei die konkrete Verschlüsselung P10 festlegt. Ein Handoff enthält **niemals** ungefragt vollständige Providerprofile oder Credentials. Bei `profiles_export` ist ein Secret-free Manifest Voraussetzung. Export kann offline erfolgen und unterliegt keiner Produktregistrierung.

## Retention und Löschoperationen
User kontrolliert Aufbewahrung von Quarantäne, Arbeits-Candidates, Exports und Log-Inhalten. Löschen darf genehmigte historische Audit-Evidenz nicht unbemerkt aus einem noch gültigen Report entfernen: entweder nachvollziehbarer, userbestätigter Purge mit Invalidation oder blockierter Löschvorgang. Keine versteckte Telemetrie. Query-/Datei-Indizes enthalten nur minimal notwendige Metadata, nicht vorsorglich alle Dokumenttexte.
