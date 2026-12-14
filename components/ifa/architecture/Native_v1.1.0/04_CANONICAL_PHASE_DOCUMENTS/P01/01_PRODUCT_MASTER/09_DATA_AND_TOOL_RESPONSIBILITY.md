---
id: ifa.p01.09
document_type: product_architecture
phase: P01
status: P01_DOCUMENTED_ARCHITECTURE
version: 1.0.0
p00_baseline_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
source_authority: P00_ARCHITECTURE_BASELINE_FROZEN
language: de
---

# P01.09 — Daten- und Toolverantwortung sowie Vertrauensgrenzen

## Quell- und Artefaktklassen

| Klasse | Was gehört dazu? | Veränderbarkeit | Produktverantwortung |
|---|---|---|---|
| `SOURCE` | vom Nutzer angelieferte Genesis/Frameworktemplate/approved Revision | Originalbytes unveränderlich | Provenienz/Hash/Import; P03-Schema |
| `PROPOSAL` | extern generierte Segmentation-/Modularization/Yin/Yang-/Docs-Kandidaten | Neue Candidate-Revision statt In-Place-Mutation | Import/Review/Rule-Checks; P05–P07 |
| `DERIVED` | Handoff-Prompts, ZIP-Manifeste, fragmentierte Exporte, Indizes | regenerierbar aus fixierten Inputs | deterministische Render-/Pack-Regeln; P04/P08 |
| `EVIDENCE` | Tests/Logs/Reports/Buildartefakte externer Tools | unveränderte Referenzen + Prüfmethoden | statische Prüfung, Nachweisstatus; P09/P10 |
| `APPROVAL` | Freigabeentscheidung mit Actor, Quelle, Prüfung und Timestamp | append-only Revision/Revocation | Gate-/Auditregeln; P03/P09 |
| `PROFILE` | Provider/Modell/Prompt-/Tool-Konfiguration | versionierter Nutzer-Override | P04/P08; keine fachliche Produktautorität |

## Fachliche Owner-Grenzen

**APP OWNED:** Projektindex/-konfiguration, Importquarantäne, Output-Metadaten, Source-/Revision-Ledger, Handoff-/Return-Verknüpfung, Reportstatus, manuelle Fortschrittsmarkierungen, autorisierte Freigabereferenzen. Dies sind Kontrollmetadaten, keine unbeschränkte zweite Framework-Wissensdatenbank.

**FRAMEWORK OWNED:** Methodik, Yin/Yang-Inhaltsmodelle, Originaltemplates, Reihenfolge und Konformitätsbegriffe. IFA konsumiert gültige, vorhandene Inhalte. Fehlen autoritative Dateien, darf IFA nur blockieren/auf fehlende Source hinweisen.

**USER/AGENT OWNED:** Genesis, Module, Yin/Yang, drei Docs, Code und Testausführung. IFA kann diese versioniert speichern und prüfen, hat aber keine Autorenschaft.

**OPTIONAL EXTERNAL TOOL OWNED:** Adapter-Transport, externe Verarbeitung, Tool-interne Agenten-/Dokumentenabläufe. Keine App-Vorgaben zur internen Architektur; kein Aufruf fremder Agentenjobs als eigene App-Methode.

## Datenfluss und Trust Boundaries

```text
USER / OFFLINE FILE / UNTRUSTED ZIP
                │
                ▼
       SAFE INGEST QUARANTINE
     (limits/path/entry/byte hash)
                │ accepted file candidate
                ▼
    PROJECT SOURCE + REVISION LEDGER
                │  authorization and approvals
                ▼
       HANDOFF MATERIALIZATION
       (template + source slices)
                │ user confirmation
           ┌────┴─────┐
       COPY/ZIP     OPTIONAL TRANSPORT
           └────┬─────┘
          EXTERNAL HUMAN/AGENT
                │ external results only
                ▼
           RETURN QUARANTINE
                │ structural/evidence checks
                ▼
        GATE REPORT / APPROVAL
```

Die Grafik ist ein **logisches Produktmodell**, keine Anweisung, eine konkrete Sandbox- oder Storage-Engine zu bauen. Auch wenn ein Nutzer lokal ohne Netz arbeitet, muss Copy/ZIP den kompletten Prozess ermöglichen.

## Datenschutz und Secrets

Sensible Originale werden nicht automatisch exportiert. Der Handoff Builder zeigt explizit, welche Source-Slices, Templatefragmente, erwartete Rückgaben und Zielprofile enthalten sind. Ein bewusster Nutzer muss eine Übertragung an externe Tools bestätigen. Credentials sind für Copy/ZIP nicht nötig. `API_KEY`-Text ist kein zulässiges Manifestfeld; falls später Adapter Zugangsdaten benötigen, nur geschützte lokale Handles außerhalb des Paketexports.

## Rückführung und Fremdoutput

Extern zurückgegebene Inhalte dürfen die Zustandsmaschine nicht über versteckte Anweisungen steuern. Ein Agent kann keinen `APPROVED`-Status durch Text in `ACCEPTANCE.md` oder `manifest.json` erzwingen. Return-Zuordnung erfordert Source-/Package-/Unit-/Handoff-Referenzen; unklarer Origin bleibt `UNKNOWN_ORIGIN` bis zur bewussten Zuordnung. Inhaltsdiff ist ein Review-Tool, keine automatische Quellenreparatur.

## P03–P10 Übergabekontrakte

P03 detailliert Entity-/ID-/Hash-/FK-/State-/Persistenzverträge; P04 Prompt-/Profilserialization; P05/06/07 Handoff-Input- und Prüfschemas; P08 Transport/Batch/Adapter; P09 Code-/Test-Evidenz; P10 ZIP-Sicherheit, Datenschutz-/Threat- und Cross-Audit. P01 legt **keine** Programmiersprache, Datenbank, Netzprotokolle, Betriebssystemerweiterungen oder Framework-Stack fest.
