---
id: ifa.p08.10
phase: P08
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07
requirement_anchors: [IFA-HOF-007, IFA-EXT-009, IFA-EXT-010]
language: de
---

# P08.10 — Transportjournal, Failure, Retry, Offline

**Geltung:** Normativer P08-Architekturvertrag, keine tatsächliche IFA-Implementation und keine KI-/Codeausführung. Vorphasen bleiben byteunverändert. Bei Konflikt hat P00 bzw. der fachliche Vorgänger-Owner Vorrang; Fehlstellen werden als `UNRESOLVED` dokumentiert, nicht kreativ ergänzt.


## Auslieferungsstatus
`PREPARED`: Paketbytes und Hash geprüft, kein Transport. `COPIED`: Nutzeraktion konnte Clipboard schreiben; keine Aussage zu Empfänger. `DOWNLOADED`: lokale Dateiausgabe erfolgreich, kein Empfangsbeleg. `DISPATCHED`: expliziter Adapter-Handoff versucht und OS-/IPC-Ziel aufgerufen; kein Agentenstartversprechen. `ACKNOWLEDGED_UNKNOWN`: Adapter kann keinen überprüfbaren Empfang belegen. Ein echter, verifizierter Empfangsnachweis bleibt separates Evidence-Objekt und ändert nicht automatisch P03-Approval.

## Journal
`P08_DELIVERY_RECEIPT`: `receipt_id`, `handoff_id`, `transport_kind`, `delivery_status`, `actor_id`, `payload_root_digest`, `target_identity` (bei Direct), `timestamp`, `adapter_revision`/`consent_id` wenn relevant, `result_code`, `is_external_ack_verified`. Jede Nutzeraktion genau ein protokollierter Versuch. Download ohne verifizierte Bytes erzeugt keinen vollständigen Receipt.

## Idempotenz und Wiederholung
Copy darf wiederholt werden: jeder Copy-Versuch hat eigene `receipt_id`, referenziert aber denselben aktuellen Handoff. Beim Fehler wird ein neuer Versuch explizit vom Nutzer gestartet. Nie automatischer Retry auf Timeout, da ein fremdes Tool trotz fehlender Bestätigung bereits Bytes erhalten haben kann. Dispatch-Status sollte nach Absturz rekonstruierbar sein, ohne eine fiktive Success-Bestätigung zu erstellen.

## Offline / Wiederherstellung
Ein offline erstelltes ZIP kann ohne Verbindung exportiert und später importiert werden. Nach Crash werden atomar bestätigte Manifest-/Receipt-Events aus P03-Journal rekonstruiert. Unfertige temporäre Exporte werden nicht als vollständig präsentiert; das erneute Laden der unveränderten Source-Bytes ist erforderlich. Ohne Netzwerk müssen alle Manual-Core-Features funktionieren.

## Akzeptanzverbot
Ein `DELIVERED`-ähnliches UI-Label darf niemals als `WORK_UNIT_ACCEPTED` oder `PACKAGE_ACCEPTED` erscheinen. P08-Receipts sind Transportbelege, keine vertrauenswürdigen AI-, Code- oder Testnachweise.
