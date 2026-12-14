---
id: ifa.p06.01
phase: P06
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05
requirement_anchors: [IFA-YYA-001, IFA-YYA-011, IFA-YYA-012]
language: de
---

# P06.01 — AUTHORITY_AND_SCOPE

**Normstatus:** Verbindlicher P06-Architekturvertrag. Keine Softwareimplementierung und kein erfolgreicher Laufzeit- oder KI-Test wird behauptet. Normative Vorphasen bleiben byteunverändert; diese Phase besitzt ausschließlich die Yin/Yang-Auftragserstellung, Eingangsprüfung, Gate-A-Abnahme, Reparatur und Übergabe an P07.

## Purpose und Owner-Grenze
Die IFA nimmt den extern und menschlich freigegebenen `P05_PACKAGE_PLAN` samt Genesis-, Segmentation- und Modul-Snapshots entgegen. Sie materialisiert daraus anhand vorhandener, byteverifizierter Templates einen **Spezifikations-Handoff**, erhält die extern geschriebenen Yin/Yang-Dateien zurück und prüft deren Form, Beziehungen, Quellen- und Pflichtabdeckung. **Sie erschafft keinen neuen fachlichen Inhalt und ruft kein KI-Modell auf.** `P05` besitzt Modul- und Work-Unit-Planung; `P04` besitzt den Renderer und die Modellprofile; `P03` besitzt Status-/Persistenz- und Evidence-Regeln; `P07` besitzt Implementation-Dokumente; `P09` besitzt Codekonformität. P06 darf deren Enums, Owners, Referenzen oder Statusachsen nicht ändern.

## Autorität und Vorrang
1. Verifizierte eigene Genesis- und Human-Entscheidungen des betrachteten Projekts mit Geltungsbereich und Revision.
2. Die freigegebenen P05-Block-/Modul-/Package-Pläne, die den Genesis-Snapshot referenzieren, und normative Framework-Yin/Yang-Templates.
3. Die verbindlichen P00→P05-Phasenverträge; P03 bestimmt Status/Evidenz, P04 die reine Darstellung.
4. Extern generierte Yin/Yang-Inhalte sind **Kandidaten**, bis Gate A sie gebunden an ihren Input-Snapshot genehmigt.
5. Formatprofile und Promptformulierungen sind keine neue Fachautorität. Ein AI-Selbstbericht ist keine automatische Abnahme.

## Erlaubt / Verboten
Erlaubt: source manifest/Hash/IDs prüfen, Entitäten referenzieren, unveränderte Quellbytes in ein freigegebenes Handoff kopieren, Prompts mit P04 formatieren, Dateiliste berechnen, deklarative Schema-/Trace-/Graph-Regeln auswerten, Reports und Reparaturanforderungen aus Befunden deterministisch erstellen, menschliche Freigaben protokollieren. Verboten: autonome Agenten-/KI-/Codeausführung, fachliches Erfinden von Yin/Yang, neue Work Units, heimliches Zuordnen von Owners, automatische semantische PASS-Bewertung per Parser, unbestätigte Publishing-/Release-Aussagen.

## Multi-Platform und Modellneutralität
Die Projekt-Zielplattformen sind die in Genesis und Projektkonfiguration freigegebene Menge (z.B. Desktop + Web, ohne Mobile). P06 darf nicht durch Modellpräferenzen eine zusätzliche fachliche Plattform einführen. Prompt-Modelle dürfen pro Handoff variieren; `specification`-Dokumente bleiben identisch, ob der KI-Agent mit XML-, Markdown- oder Plaintext-Handoff arbeitet.

## Definition of Done dieser Architekturphase
Zwölf owner-spezifische Verträge, strukturierte Schemas/Beispiele, Gate-A-Entscheidungstabelle, Reparaturprozess, P03/P04/P05-Kompatibilitätsmapping und nachweisbare Dokumentationsaudits; **keine** Laufzeitimplementation.
