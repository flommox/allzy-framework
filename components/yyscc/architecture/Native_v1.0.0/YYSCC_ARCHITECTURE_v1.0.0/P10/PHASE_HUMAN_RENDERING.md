---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---


# P10 – Markdown / HTML reports (YYSCC-INT-005)

## Contract P10-INT-005
Markdown und HTML sind für Menschen lesbare, **nichtautoritative** Views des strukturierten JSON-Reports. Beide Views müssen auf identischem Scope, Report-/Evidence-Manifest und qualifizierter Quelle beruhen.

### Pflichtstruktur
1. Report-ID, Run-ID, Prüftyp (`diagnostic` oder `release`), Baseline-Hashes und erzeugt-am (aus Quelle); 2. P04-Status und Blocking-Reasons in Originalterminologie; 3. Contract Coverage inklusive Denominator/Geltungsentscheide/Unknowns; 4. Findings gruppiert nach Class/Severity und Evidence-Qualifikation, mit Verweisen auf die nicht erfundenen Source-Locations; 5. fehlende Prüffähigkeiten, Spec-Konflikte, Runner-Probleme und Ausnahmen; 6. reproduzierbare Prüf- und Recheck-Hinweise; 7. Companion-JSON/Manifest-Digests und redaction/loss flags.

### Sanitization contract
- Alle freien Strings aus Source, Report, Agenten-Outputs, Dateinamen, URIs, Markdown-Dokumenten, Trust-Claims werden als **Daten** behandelt. Kein ungeprüftes Raw HTML und keine automatisch nachgeladenen JavaScript-/CSS-/Bildressourcen.
- HTML exportiert vorzugsweise in statisches Dokument mit restriktiver CSP, ohne Remote-Skripte und ohne aktive Links, die bei bloßem Öffnen Netzwerkanfragen erzeugen. Dynamische interaktive Report-UI ist out-of-scope. Escaping für HTML-Kontext, Attribute, URLs und `script` ist kontextspezifisch.
- Markdown muss gefährliche URL-/HTML-/Image-Links neutralisieren, damit ein Renderer nicht erst beim Öffnen Information exfiltriert; keine direkte Einbettung fremder Source-Markdown-Passagen als interpretiertes HTML. Quelltext in escaped code fences nur mit sicherem Delimiter.
- Content-Limits, Trunkierung und Redaction werden als `losses[]` protokolliert und mit Präfix/Suffix-Hash oder Quellreferenz nachvollziehbar gemacht.
- Keine eigenmächtige Lokalisierung von Contract-IDs, Status-Enumwerten oder Severity-Semantik; Sprache der Prosa optional, maschinenlesbare IDs unverändert.

### Negative cases
`<script>` in Finding wird aktiv, bösartige Markdown-Bild-URL lädt remote, gefilterte `UNKNOWN`s verschwinden aus Summary, unterdrückte Blocker ergeben hübsche grüne Anzeige, URL mit `javascript:` wird aktiv, User-Data ohne Redaction im HTML.
