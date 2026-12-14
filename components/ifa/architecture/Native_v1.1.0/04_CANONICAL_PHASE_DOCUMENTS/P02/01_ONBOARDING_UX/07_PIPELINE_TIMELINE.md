---
id: ifa.p02.07
phase: P02
version: 1.0.0
status: P02_DOCUMENTED_ARCHITECTURE
source_authority: P00_AND_P01
p00_zip_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_zip_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
requirement_anchors: [IFA-ONB-008, IFA-ONB-009]
language: de
---

# P02.07 — Projektboard, Timeline und mehrdimensionale Zustandsanzeige

**Status und Reichweite:** Normativer P02-Bedienvertrag, keine implementierte Oberfläche. Die auf P03–P10 entfallenden technischen Verifikations-, Schema-, Adapter- und Promptformate werden nicht vorweggenommen. Alle Anforderungen gelten für den vollständigen manuellen Ablauf ohne KI-Verbindung.

**P00-Anker:** IFA-ONB-008, IFA-ONB-009. [P00 `02_CONTRACTS/13_UI_UX_ONBOARDING.md`; P01 `01_PRODUCT_MASTER/02_STAKEHOLDERS_AND_JOURNEYS.md`].

## 1. Informationsarchitektur
Die Startübersicht zeigt **aktuellen nächsten manuellen Schritt**, Quelle/Revision, betroffene Dependencies und Prüfstatus. Unter jedem Projekt existieren die fünf kanonischen methodischen Stufen `Genesis → Segmentation → Modularization → Yin/Yang Specification → Execution`, mit differenzierten externen Handoff- und internen Gate-Schritten. Gate A zwischen Specification und Implementation Docs; Gate B vor Code; Gate C nach externem Code; Project Integration Gate separat. UI darf keine zusätzliche neue Methodik erfinden.

## 2. Fünf Statusachsen statt einer Prozentzahl
| Achse | Mögliche UI-Bezeichnung | Bedeutung |
|---|---|---|
| Arbeit | Nicht begonnen / In Bearbeitung / Zurückgegeben / Abgehakt | Nutzer- oder externer Fortschritt |
| Verifikation | Nicht geprüft / Blockiert / Fehlgeschlagen / Review nötig / Bestanden | belegte Prüfresultate, nicht Checkboxen |
| Freigabe | Ausstehend / Zur Prüfung / Genehmigt / Abgelehnt / Zurückgezogen | explizite Approval-Entscheidung |
| Aktualität | Aktuell / Veraltet / Ersetzt | Bezug zu Source-Snapshot |
| Transport | Vorbereitet / Kopiert / Heruntergeladen / Gesendet / Empfang unbekannt | nur Handoff-Zustand |

**UI-Präsentation:** Bei verdichteten Karten stehen `Verification` und `Freshness` vorn. Die Detailansicht zeigt alle Achsen mit Zeit, Actor und Source-Ref. Ein `Manual done` Häkchen darf nie zu einem grünen „Verifiziert“-Badge führen; ein Export darf nur „bereitgestellt“, nicht „Agent arbeitet“ heißen.

## 3. Progress-Beispiel und Wahrheit
Projekt enthält drei Packages: A `Gate C passed`, B `Gate B passed / Coding pending`, C `Gate A needs review`. Das Board darf „2/3 Packages bearbeitet“ nur mit expliziter Zählgrundlage anzeigen; „Projekt 67% fertig“ ohne definierte Metrik ist untersagt. Gesamtfreigabe bleibt blockiert, solange C oder required integration evidence offen sind.

## 4. Timeline-Karte
Pflichtfelder: Stage-/Unit-Name, Parent Package, Pflichtquelle+Revision, aktueller Status mit Bedeutung, Blocker/Issue-Codes, letzte validierte Revision, Next Action und verantwortlicher Akteur. „Nächsten Handoff vorbereiten“ nur wenn Quellen/Prereqs gemäß P00 existieren; bei Blockade ist stattdessen „Blocker ansehen“ Primäraktion. Für Arbeit mit vielen Units existieren Filter nach Stage, Owner, Gate, Stale, Blocked und Handled/Not Handled.

## 5. Rückkehr/Resume
Beim Wiederöffnen navigiert die Anwendung zum zuletzt offenen **nächsten erlaubten Schritt**; sie startet weder Agenten noch setzt sie Handoff-Fertigstellung voraus. Eine alte Rückgabe nach Source-Änderung wird als Candidate/Stale präsentiert, niemals still in current umgebucht. Undo gibt es nur bei sachlich zulässigen lokalen Entwürfen; Approval-Revoke ist ein eigenes journaliertes Ereignis, kein unprotokollierter Undo.

## 6. Zeitlicher Kontext und parallele Arbeit
Mehrere unabhängige Handoffs dürfen parallel „awaiting external return“ sein. Die Oberfläche sortiert nach expliziten Dependencies, nicht nach Datum allein; ein Paket hinter blockierten Prereqs erscheint mit ursächlicher Blockerliste. Keine automatischen Termin-/ETA-Versprechen für externe KI. Batch-Zeilen mit 38/50 Returns zeigen `PARTIAL`, nicht 50/50 abgeschlossen.

## 7. Status-Glossar
Der UI-Hilfetext erklärt `PASS` als „nachweislich bestanden für Umfang X/Revision Y“, `NEEDS_REVIEW` als „Fachbewertung offen“, `BLOCKED` als „benötigter Eingang fehlt“, `FAILED` als „prüfbare Regel verletzt“, `STALE` als „Quelle nach Validierung geändert“, `NOT_RUN` als „notwendige externe Tests nicht nachgewiesen“. Labels dürfen nicht durch Farbe allein transportiert werden.

## 8. Testfälle
Manuelles Häkchen auf Gate-C-pflichtiger Unit bei `NOT_RUN` → `work_status` geändert, `verification_status` unverändert. Stale-Revision nach Approval → „Veraltet“ und kein aktueller Gate-PASS. Handoff exportiert, keine Rückgabe → `awaiting_result` und Anzeige „Rückgabe ausstehend“, niemals „KI arbeitet gerade“.
