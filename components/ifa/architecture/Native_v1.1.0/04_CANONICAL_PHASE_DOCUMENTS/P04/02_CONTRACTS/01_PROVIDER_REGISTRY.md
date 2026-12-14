---
id: ifa.p04.01_provider_registry
phase: P04
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
requirement_anchors: IFA-PRO-001, IFA-PRO-002
language: de
---

# P04.01 — Freie Provider-Registry


## Provider-Definition
Ein Provider ist eine vom Nutzer benannte **Absender-/Dienstklasse** für manuelle oder externe Bearbeitung. Pflicht: stabile interne `prov-` ID, Revision, `provider_kind` (`HOSTED`, `LOCAL`, `SELF_HOSTED`, `CUSTOM`), Anzeigename und Erstelleridentität im lokalen Ledger. Providerkonto, Endpoint, Auth-Token und Netzwerk erreichbar sind **nicht Pflicht**. Provider-Profile können ohne jeden API-Zugang benutzt werden; einzig der manuelle Export muss funktionieren.

Der Anwender kann einen Provider anlegen, duplizieren, umbenennen, deaktivieren und als globalen/projektspezifischen Default vorschlagen. Löschen eines referenzierten Profils entfernt niemals historische, eingefrorene Handoff-Referenzen: Soft-Delete/Tombstone oder immutable Snapshot; neue Handoffs mit inaktivem Profil erhalten `BLOCKED_PROFILE_DISABLED` (Benutzer darf gültigen Ersatz explizit auswählen).

## Reale Anbieter vs benutzerdefinierte Labels
Vorlagen dürfen bekannte Namen als **optionale Beispiele** vorsehen; der Registry-Code hat keinerlei zwingende Markenliste. `provider_kind=LOCAL/SELF_HOSTED` sagt nur etwas über die Konfiguration des Nutzers aus, nicht über die tatsächliche Ausführung oder Datensicherheit eines Modells. Nutzer kann ein neues Profil ohne jeden registrierten Formatadapter anlegen und mit generischem Format beginnen.

## Bestimmungen
Die Implementierung **darf** einen optionalen Anbieter-Katalog mit manuell aktualisierbaren Metadaten liefern. Keine stille Änderung vorhandener lokaler IDs/Revisionen auf Basis externer Modellankündigungen. Kein Pflichtnetzwerk, keine API-Schlüssel für reinen Copy-/ZIP-Workflow, keine spezifische Marke als Architekturpflicht. Exporte dürfen keine privaten Endpoints oder Secret Handles automatisch mitnehmen.

## Konflikte
`PROVIDER_ID_EXISTS` bei ID-Kollision, `PROVIDER_UNKNOWN` bei nicht auffindbarer Referenz, `PROVIDER_DISABLED` bei deaktiviertem Profil, `PROVIDER_REVISION_MISMATCH` bei stale-Referenz. Sichtbare Warnung bei Profilnamen, die wie ein Provider aussehen, aber nicht die tatsächliche Existenz bestätigen.
