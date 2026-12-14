---
id: ifa.p08.09
phase: P08
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07
requirement_anchors: [IFA-HOF-009, IFA-HOF-004, IFA-HOF-005]
language: de
---

# P08.09 — Fehlerbericht, Reparaturübergabe und Grenzen

**Geltung:** Normativer P08-Architekturvertrag, keine tatsächliche IFA-Implementation und keine KI-/Codeausführung. Vorphasen bleiben byteunverändert. Bei Konflikt hat P00 bzw. der fachliche Vorgänger-Owner Vorrang; Fehlstellen werden als `UNRESOLVED` dokumentiert, nicht kreativ ergänzt.


## Repair-Vertrag
Ein `P08_REPAIR_HANDOFF` referenziert unverändert das Original `project_id`, `handoff_id`, `attempt_id`, `source_snapshot_id`, `package_id` / optional `work_unit_id`, `gate_report_ref`, `failed_checks[]`, `missing_outputs[]`, `blocked_source_refs[]`, `freshness` und die genehmigte Task-/Output-Specifikation. Er ändert keine Genesis/Yin/Yang/Acceptance-Fachentscheidung. Reparaturauftrag und Quellmanifest bleiben vom selben Authority-Owner abgeleitet.

## Diagnose
Jeder Fehler nennt maschinenlesbaren `issue_code`, konkrete betroffene IDs/Dateien, Sollwert, Istwert (ohne Secrets), Check-Algorithmusversion, Beweismittel und Handlungsoption. Bei mehreren Gate-Fails priorisiert die UI Sicherheit/Source-Mismatch vor Strukturfehlern und dokumentiert alle Fails ohne Verschweigen.

## Exportoptionen
Ein Repair-Handoff kann als Copy-Prompt, getrennte Dateien oder ZIP gerendert werden, mit je Zielprofil spezifischer Anweisungshülle. Das Instruktionspaket enthält einen geordneten Fehlerbericht und alle erforderlichen, freigegebenen Referenzen. Der Nutzer kann denselben oder einen anderen externen Agenten wählen; Modellwechsel ändert weder eingefrorene Anforderungen noch den früheren Fehlreport.

## Grenzen
Beim erneuten Import entsteht immer eine neue Attempt-/Returnrevision; der alte geprüfte Versuch bleibt unverändert nachvollziehbar. Keine automatische Korrektur des Quellmaterials durch IFA. Fehlt eine notwendige fachliche Entscheidung, muss der Output `NEEDS_REVIEW` bleiben, kein erfundenes Fix. P09 ist für Code-/Testfehler-Evidenz zuständig; P08 ist nur Transport-/Fehlerhüllenowner.
