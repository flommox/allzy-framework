---
id: ifa.p10.08_ui_a11y_error_recovery
title: "P10.08 — UX-Integrität, Barrierefreiheit und sichere Fehlermeldungen"
version: 1.1.0
phase: P10
status: ARCHITECTURE_NORMATIVE_DOCUMENTED_NOT_IMPLEMENTED
document_type: normative_architecture

requirements:
  - IFA-SEC-005
  - IFA-SEC-006
  - IFA-AUD-005
---

# P10.08 — UX-Integrität, Barrierefreiheit und sichere Fehlermeldungen

**Authority:** P00 v1.0.0 und die unveränderten P01–P09-Originalverträge; P10 ist ausschließlich für Querschnittssicherheit, QA, Nachweise und Freeze-Governance zuständig. **Keine Änderung** an bestehenden Owner-Verträgen. **Produktgrenze:** IFA konfiguriert, paketiert, importiert, prüft und dokumentiert; sie führt keine KI, Agenten, Build-, Test- oder Projektprogramme aus.

## Zustandsgetreue Oberfläche
P02 definiert Screen Catalog und User Journeys; P10 überprüft, dass keine visuelle Darstellung technische Evidenz ersetzt. Statusfelder differenzieren mindestens `NOT_STARTED`, `WORK_IN_PROGRESS`, `HANDOFF_PREPARED`, `AWAITING_EXTERNAL_RESULT`, `IMPORTED_UNVERIFIED`, `CHECK_FAILED`, `NEEDS_REVIEW`, `APPROVED`, `STALE` nach den existierenden P03-/Owner-Achsen. Es werden keine neuen Datenbank-Statuswerte ohne Owneränderung eingeführt; Labels sind UI-Projektionen.

## Prüfresultate und semantische Informationen
Ein grüner Haken für manuell erledigten Schritt bedeutet nur Benutzerprogress. Ein Gate-Check zeigt seine tatsächliche Prüfklasse, Input/Revision, Zeitpunkt, verantwortlichen Reviewer und konkrete Reason Codes. `NOT_RUN` und `EVIDENCE_MISSING` bleiben auch in zusammengeklappten Ansichten klar sichtbar; ein Gate ist nicht passierbar, wenn Pflichtchecks fehlen. Accessible Status wird durch Text und Icons, niemals nur Farbe, vermittelt.

## Onboarding-Grenzen
Projektname und Entwurf sind auch bei noch offener Plattformkonfiguration lokal speicherbar; Aktivierung eines Projekts benötigt die nach P02/P03 vorgeschriebenen gültigen Ziele. Mehrfachauswahl wie Desktop + Web ohne Mobile ist zulässig. Provider-Defaults je Phase lassen sich überschreiben, aber Formatänderungen dürfen die Quellenversionsbindung nicht lösen. Die App erzeugt inhaltlich keine Genesis, Yin/Yang, AGENTS/CONTEXT/ACCEPTANCE oder Code.

## Barrierefreiheit
WCAG 2.2 AA als UI-Abnahmekriterium: Tastaturnavigation, sichtbarer Fokus, Fokusfolge in Handoff-/Importdialogs, verständliche Labels, ausreichend Kontrast, Skalierung/Zoom, Screenreader-Statusansagen, Fehlerbeschreibung mit Quelle und Reparaturweg, keine unfreiwillige Bewegung, klar bestätigte destructive Aktionen. Langer Dateikatalog muss per Tastatur erreichbar, tabellarisch sortierbar und mit robustem Such-/Filtermodus nutzbar bleiben. Asynchrone Berichte haben nicht-unterbrechende, aber auffindbare Statusmeldungen.

## Datenschutz in der UI
Dateinamen und Quelltext sind potenziell vertraulich. Fehlerdialoge redigieren sensible Teile, ohne wichtige Forensik zu zerstören. Externe Dispatch-Preview zeigt Dateisatz, Ziel, Klassifikationswarnungen und separates Zustimmungsfeld. Prüflogs lassen sich lokal inspizieren, aber nicht automatisch an externe Anbieter senden.

## Zu testende Journeys
Keyboard-only Projektstart; Modellprofilwechsel während Handoff; Screenreader bei `NOT_RUN`; ZIP-Import mit Path Traversal; Tool nicht installiert; Batch mit fehlendem Fragment; Promptgröße über Budget; Gate-A/B/C-Rückweisung; Bearbeitung einer alten Quelle; Restore-Konflikt; Dark-/High-Contrast; de/en, RTL-Strings; 2000 Einträge mit stabiler ID-Zuordnung. Diese Fälle sind **runtime not run**, bis eine reale UI existiert.

**Normative Requirement-Zuordnung (P10-Korrektur v1.1.0):** `IFA-SEC-005`, `IFA-SEC-006`, `IFA-AUD-005`. Die IDs sind jetzt direkt in dieser Vertragsrevision verankert; die inhaltliche Regel bleibt unverändert.
