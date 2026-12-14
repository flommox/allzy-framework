---
id: ifa.p04.06_custom_formats
phase: P04
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
requirement_anchors: IFA-PRO-009, IFA-PRO-010
language: de
---

# P04.06 — Generisches Markdown und Custom-Formate


## Standard
Jeder Anbieter kann ohne Spezialprofil einen **modellneutralen Markdown-Handoff** erhalten. Überschriften: Task/Scope, harte Vertragsgrenzen, Input-Manifest, Source-Refs, Zielplattformen, geforderte Outputs, Prüf- und Korrekturanforderungen. Nicht vertrauenswürdige Quellen als separate Dateien bzw. eindeutig markierte, sicher quotierte Datenabschnitte; niemals mit dem Task-Steuertext verschmelzen.

## Konfigurierbare Formate
Formatprofile (`format-generic`, `format-xml`, eigene IDs) regeln ausschließlich `renderer_kind` (MARKDOWN, XML, USER_DEFINED_TEXT), `mime_type`, erlaubte Dateiendung, Steuer-/Datenlayout, Header/Separator/Escaping sowie Mapping von Outputkontrakten. Es gibt keinen Anspruch auf universelle Semantik bei frei importierter proprietärer Syntax. USER_DEFINED_TEXT kann sichere literal-text Templates und Slot-Markierungen nutzen, aber keine Turing-komplette Auswertung. Validierung prüft deterministische Ausgabe und alle Pflichtelemente.

## Mehrmodellpaket
Bei ausgewählten Zielmodellen wird pro Profil genau eine passende Promptvariante gerendert (wenn zwei Profile gleiche Format-ID nutzen, bleiben ihre **Prompt- und Profilreferenzen** getrennt, die Bytes dürfen nach Hash dedupliziert werden, ohne Zuordnung zu verlieren). Ein `HANDOFF_INDEX.md` referenziert jedes Zielprofil auf seine Promptdatei; ein gemeinsamer `sources/`-Bestand und eine gemeinsame AGENTS/CONTEXT/ACCEPTANCE-Triple, sofern Stage = Implementation, bleiben kanonisch und unverändert. Ungewählte Modelle erhalten keine vorgeblichen Spezialprompts. Ein Wechsel benötigt lediglich neue Promptmaterialisierung.

## Fallback
Gibt es kein nachweislich geeignetes Spezialformat oder fehlt ein erforderliches Profil, muss der Zustand unterschieden werden: generischer Fallback ausdrücklich zugelassen ⇒ `UNIVERSAL_FALLBACK`; Spezialformat ist verbindlich/fachlich erforderlich ⇒ `BLOCKED_FORMAT_PROFILE`. Ein stilles Umschalten auf das vermeintlich nächstbeste Modell ist verboten.
