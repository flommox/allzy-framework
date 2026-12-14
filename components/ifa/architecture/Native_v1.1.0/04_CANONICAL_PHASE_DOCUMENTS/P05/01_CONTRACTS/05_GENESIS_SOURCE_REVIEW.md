---
id: ifa.p05.05
phase: P05
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04
requirement_anchors: IFA-GEN-004, IFA-GEN-005
language: de
---

# P05.05 — Genesis Source Review

**Normstatus:** Verbindlicher P05-Architekturvertrag; kein implementiertes System und keine autorisierte KI-Ausführung. P00 ist unveränderliche höhere Quelle, P01–P04 sind konsumierte, nicht überschreibbare Vorphasen.


## 1. Source-of-Truth Review
P05 autorisiert nicht automatisch Agentenbehauptungen. Es ermittelt, ob die eingesandte Genesis als **fachlicher Eingang** für Segmentation freigegeben werden kann. Der Review erfasst menschlich bestätigte Aussagen, unveränderte Quelltext-Slices, externe Vorschläge, abgelehnte Optionen, Nichtziele, Lücken und noch nicht zugewiesene Verantwortung.

## 2. Source-Slice-Vertrag
Ein Source Slice besitzt stabile `requirement_id` oder `source_slice_id`, `document_id`, `revision`, `byte_sha256`, `locator`, `decision_status`, `authority_kind`. Locator kann Textanker, Start-/Endposition oder dokumenteigene ID sein, muss gegen eingefrorene Originalbytes auflösbar sein. Nicht persistierte Textanker ohne Quellbytes sind kein vollständiger Nachweis. Bei Umbenennung alter Dateien bleibt Source-ID stabil, die neue Dateirevision wird separat eingefroren.

## 3. Review-Matrix
| Prüffeld | Strukturell prüfbar | Menschlich/inhaltlich zu bestätigen |
|---|---|---|
| Master auffindbar und Hash korrekt | Ja | – |
| Bestätigte Anforderungen besitzen SourceRefs | Ja (Existenz) | Aussage trifft menschliche Intention |
| Ziele/Nichtziele/Plattformen widerspruchsfrei | Teilweise | Mehrdeutige Bedeutung |
| NFR/Security/Privacy | Existenz/Klassifikation | Vollständigkeit, Risikoangemessenheit |
| Offene Entscheidungen | ID/Vollständigkeit | Priorisierung, neue Entscheidung |
| Verbotene Vorwegnahme von Module/Yin/Yang | Marker/Heuristik | Grenzfälle im Review |

## 4. Freigabe
`GENESIS_SOURCE_VERIFIED` wird nur vergeben, wenn ein `P05_REVIEW_REPORT` die strukturellen Pflichtchecks als PASS oder mit expliziter Waiver-Referenz führt, die fachliche Freigabe durch den zuständigen Menschen erteilt ist und `source_snapshot_id` CURRENT ist. Unklare offen gelassene Punkte dürfen im Master bestehen, wenn sie ausdrücklich nicht blockierend für spätere Segmentation sind. Jede blockierende Frage trägt Owner, Grund und Gate.

## 5. Konfliktpolitik
Eine spätere neue Genesis-Revision invalidiert nur betroffene Segmentation-Blöcke/Module/Pläne über belastbare TraceEdges. Ist der Impact-Graph unvollständig: `NEEDS_REVIEW_SCOPE_UNKNOWN`, keine pauschale Wiederfreigabe und keine unbewiesene Totalinvalidierung. Zwei widersprüchliche menschliche Entscheidungen werden nicht nach Zeitstempel auto-priorisiert; explizite Authority-/Owner-Review nötig.

## 6. Reparatur
Quellenfehler erhalten genau lokalisierte Findings mit ID, Schwere, SourceRefs, erwarteter Regel und Korrekturziel. Die App erstellt daraus nur einen **Korrektur-Handoff**. Sie schreibt die Genesis nicht um.
