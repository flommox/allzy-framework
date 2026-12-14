---
id: ifa.p04.05_format_claude_xml
phase: P04
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
requirement_anchors: IFA-PRO-008, IFA-PRO-010
language: de
---

# P04.05 — Optionales XML-Formatprofil


## Zweck und Status
XML ist eine **optionale Präsentationshülle** für Nutzer, die ein solches Formatprofil wählen. XML-Tagging beweist keine Modelloptimierung und ist nicht exklusiv an einen Anbieter gebunden. Die fachliche Aufgabenstellung und die kanonischen Originaldateien sind unabhängig davon.

## Referenzstruktur
```xml
<handoff version="1">
  <task>...</task>
  <identity project_id="proj-..." stage="SPECIFICATION_TASK" />
  <source_manifest_ref sha256="sha256:...">sources/manifest.json</source_manifest_ref>
  <constraints>...</constraints>
  <expected_outputs>...</expected_outputs>
  <source_blocks>
    <source id="src-..." sha256="sha256:...">Escaped source text only</source>
  </source_blocks>
</handoff>
```
Das Beispielschema ist eine P04-Renderhülle, kein ersetzender P08-Handoff-Vertrag. Reale Eingabedaten sind UTF-8-NFC (wenn normalisiert: originaler Byte-Hash bleibt referenziert), Steuerinformationen werden ausschließlich aus geprüften Slots gerendert. Variable Werte in XML-Text/Attributen werden korrekt escaped; Kontrollzeichen oder unerlaubte XML-Zeichen führen zu `BLOCKED_INVALID_XML_DATA` bzw. sicherer binärer Source-Ref. Keiner der Quellblöcke wird als verschachtelte Steuer-Tags interpretiert.

## Pflichtregeln
Kein ungeschütztes CDATA (einschließlich `]]>`), keine DTD, keine externen Entities, kein XInclude, keine Providerinstruktion aus untrusted XML-Content, keine XML-Macros. Der Renderer verwendet einen sicheren serialisierenden XML-Writer (oder wohldefinierte Escape-Funktion + Parser-Verifikation), nicht Stringkonkatenation ohne Kontext. Source-Bytes bleiben in Originaldateien vorgehalten; Inline-Encoding-Änderungen sind transparent.

## Ablehnung
Ungültige Zeichencodierung/Überschreitung von Größenregeln/fehlende erforderliche Source-Refs = kein Export; reine Formatierungswarnung darf keinen Pflichtinput still entfernen. Bei XML-Materialisierung prüfen: parsebar, Pflichtfelder einmalig, ID/Hash-Konsistenz, tatsächliche angehängte Datei-Bytes verfügbar.
