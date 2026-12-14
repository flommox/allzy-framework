---
id: ifa.p08.12
phase: P08
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07
requirement_anchors: [IFA-HOF-001, IFA-HOF-008, IFA-EXT-010]
language: de
---

# P08.12 — Phasenabschluss, P09/P10-Handoff, Prüfmatrix

**Geltung:** Normativer P08-Architekturvertrag, keine tatsächliche IFA-Implementation und keine KI-/Codeausführung. Vorphasen bleiben byteunverändert. Bei Konflikt hat P00 bzw. der fachliche Vorgänger-Owner Vorrang; Fehlstellen werden als `UNRESOLVED` dokumentiert, nicht kreativ ergänzt.


## P08-Definition of Done
- Alle 22 P08-Owner-Anforderungen `IFA-HOF-001..012` und `IFA-EXT-001..010` besitzen einen expliziten normativen Vertrag, Schema-/Semantikprüfung und mindestens ein Abnahmeszenario.
- Die fünf P08-Owner-Entscheidungen bleiben wortgleich mit P00. Alle restlichen Anforderungen und 40 P00-Entscheidungen bleiben referenziert und unverändert.
- Acht byteidentische Vorgängerarchive sind innerhalb des P08-Pakets vorhanden und einzeln sha256-verifiziert, einschließlich P07.
- Kopieren, Datei-/ZIP-Handoff, Batch, Fragment, neutraler Adapter, Consent, Return, Repair, Stale/Duplicate und Report sind spezifiziert; reale Laufzeitimplementierung wird nicht behauptet.
- Positiv-/Negativfälle für JSON-Schemas, ContentHash, Fragmentsequenzen, Attribution und veraltete Snapshots müssen im Dokumentationsvalidator nachvollziehbar getestet werden.

## P09-Eingangsvertrag
P09 erhält das genehmigte, aktuelle `P07_CODING_HANDOFF_INDEX` für **genau eine Work Unit**, zusätzlich den optionalen P08-Transportcontainer samt `handoff_id`, `source_snapshot_id`, `attempt_id`, Rawbytehashes, Return-Candidates und Transportstatus. P08 liefert keine Behauptung, dass ein Coding-Agent tatsächlich ausgeführt wurde oder Tests bestanden wurden. Erst P09 validiert externen Code, Tests und Evidence; `RETURN_RECEIVED` bleibt Vorstufe von Gate C.

## P10-Eingangsvertrag
P10 übernimmt das dokumentierte Threat-/Consent-Modell, Importlimits, Quarantäne/Path-Checks, Adapterflächen und offene Risiken. Es führt Security-Cross-Audit, Implementierungs-Security-Abnahme und finalen Architektur-Gesamtabgleich erst mit vollständigen P00–P09-Artefakten durch. Dieser P08-Freeze ist **kein** Produkt-/Implementierungs-Final-Freeze.

## Offene, klar zugewiesene Detailfragen
- Konkrete OS-/CLI-/IPC-Technik bleibt plattformabhängig und optional; P08 definiert nur Sicherheitsbedingungen und Adaptercontract.
- Byte-/Entry-/Kontext-Safe-Defaults müssen P10 gemeinsam mit tatsächlichen Zielplattformen und Implementierung messen, sind bis dahin konfigurierbar mit konservativen Grenzen.
- Verifikation fremder Empfangsbestätigungen ist abhängig von Zielcapabilities; ohne Beweis `ACKNOWLEDGED_UNKNOWN`.
- Verlässliche semantische Korrektheit wird nicht durch P08-Parser garantiert, sondern erst durch Owner-Prüfgates und Human Review.
