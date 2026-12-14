---
id: ifa.p02.06
phase: P02
version: 1.0.0
status: P02_DOCUMENTED_ARCHITECTURE
source_authority: P00_AND_P01
p00_zip_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_zip_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
requirement_anchors: [IFA-ONB-008, IFA-ONB-010]
language: de
---

# P02.06 — ZIP-/Dateiimport, Sicherheitsvorprüfung und Quellenreview

**Status und Reichweite:** Normativer P02-Bedienvertrag, keine implementierte Oberfläche. Die auf P03–P10 entfallenden technischen Verifikations-, Schema-, Adapter- und Promptformate werden nicht vorweggenommen. Alle Anforderungen gelten für den vollständigen manuellen Ablauf ohne KI-Verbindung.

**P00-Anker:** IFA-ONB-008, IFA-ONB-010. [P00 `02_CONTRACTS/13_UI_UX_ONBOARDING.md`; P01 `01_PRODUCT_MASTER/02_STAKEHOLDERS_AND_JOURNEYS.md`].

## 1. Einheitlicher Rücklauf-Einstieg
Drag & Drop und normaler Dateipicker sind gleichwertig; ZIP und einzelne Dateien werden nach demselben unveränderlichen Quell-/Ergebnisreview verarbeitet. Ein Drag & Drop Ereignis führt **nicht** zu automatischer Freigabe. Die UI benennt erwarteten Rückgabe-Typ (Genesis, Segmentation, Modules, Yin/Yang, Implementation Docs, Code/Testnachweise) und betroffenen Handoff bzw. Source-Snapshot.

## 2. Importsequenz
`Select → Safe intake/quarantine → Validate container/path/limits → List files → Link to expected return → Show source/revision diff → Human acknowledge → Candidate commit`. P03/P10 verantworten technische Atomik und Limits. UI behält bei Abbruch den bisherigen approved source unverändert. Erst nach erfolgreichem quarantänisierten Review wird eine neue Kandidatenrevision für die weitere Prüfung verfügbar.

## 3. Review-Tabelle (pflichtweise sichtbare Spalten)
| Spalte | Bedeutung | Interaktion |
|---|---|---|
| Relativer sicherer Pfad | Originaldatei benannt, ohne Root-escape | Kopieren, Sichten |
| Größen-/Sicherheitsstatus | Grenzen, Pfad, Typ und Archivintegrität | Fehlerdetails öffnen |
| SHA-256/Quelle | konkrete empfangene Bytes | Vergleich Original/Handoff |
| Erwartungszuordnung | welche erwartete Datei/Fragment-ID | Zuordnung bestätigen oder `UNMATCHED` |
| Revision | Original-, Candidate-, Superseded-Status | Diff öffnen |
| Policy-Befund | Warnung, Blocker, nicht überprüfte Semantik | Review-Entscheidung |

## 4. Warn- und Fehlerklassen
**Unsafe ZIP:** absolute Pfade, `..`, Links, Duplikatnamen, Bomben-/Archivrationrisiko, fehlende Integrität oder unzulässige Größe → `QUARANTINE_REJECTED` mit konkreter Ursache; keine ungeprüfte Extraktion in den Projektbereich.

**Falscher Source-Snapshot:** `BLOCKED_SOURCE_MISMATCH` und Original-/Rücklaufvergleich, kein stiller Ersatz durch „neueste“ Datei.

**Unvollständig:** `PARTIAL_RETURN`, Liste fehlender erwarteter Dateien; Teilreview möglich, kein Gesamtabnahme-PASS.

**Unklare Parent-ID/Work Unit:** `NEEDS_REVIEW_ASSIGNMENT`; Nutzer kann anhand des Manifests manuell zuordnen, wenn sicher; kein blindes Dateinamenraten.

**Doppelter Rückimport:** Bytes identisch → idempotenter Hinweis, keine neue falsche Unit; Bytes abweichend → Candidate-Vergleich/Versionserhöhung, kein stilles Überschreiben.

**Prompt-Injection im Quelltext:** als untrusted Inhalt anzeigen, nie als hostseitige Aktion ausführen.

## 5. Screen-States und Entscheidungsaktion
Import-Progress abbrechbar; `SCANNING`, `QUARANTINED`, `VALIDATING`, `PARTIAL`, `READY_FOR_REVIEW`, `NEEDS_REVIEW`, `REJECTED`, `COMMITTED_CANDIDATE`, `RESTORE_CONFLICT`. Labels beschreiben **Imports** und nie automatisch Gate A/B/C. Buttons: „Dateien ansehen“, „Bericht öffnen“, „Kandidat übernehmen“ (wenn zulässig), „Anderen Rücklauf auswählen“, „Abbrechen“, „Korrektur-Handoff vorbereiten“. „Freigeben“ nur im separaten Gate nach zugehöriger Validierung.

## 6. Belegbarkeit und Sensitivität
Keine ungefragte Anzeige aller Dokumentinhalte; zunächst Metadaten/Dateilisten, sensible Ausschnitte nur nach Nutzerauswahl. Keine automatisierte Cloud-Übermittlung. Originale werden als unveränderte Provenienzreferenz behandelt; spätere Reparaturen sind neue Revisionen.

## 7. Negative Prüffälle
`../escape.md` → reject; 10 valide von 12 erwarteten Yin/Yang-Dateien → 10 Kandidaten + 2 fehlend, kein PASS; Copy-Prompt verweist auf `handoff H17`, Return auf `H18` → Zuordnungsreview; Offline-Betrieb importiert identisch; OS-Dateiauswahl statt DnD deckt alle Funktionen ab.
