---
id: ifa.p06.07
phase: P06
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05
requirement_anchors: [IFA-YYA-004, IFA-YYA-005, IFA-YYA-006]
language: de
---

# P06.07 — LANGUAGE_FORMAT_AND_RISK_POLICY

**Normstatus:** Verbindlicher P06-Architekturvertrag. Keine Softwareimplementierung und kein erfolgreicher Laufzeit- oder KI-Test wird behauptet. Normative Vorphasen bleiben byteunverändert; diese Phase besitzt ausschließlich die Yin/Yang-Auftragserstellung, Eingangsprüfung, Gate-A-Abnahme, Reparatur und Übergabe an P07.

## Dokumentformat versus Promptformat
Die Wahl `Claude XML`, `Markdown` oder eigene Templates ist ausschließlich die P04-Übergabeebene, niemals ein alternatives fachliches Yin/Yang-Dokumentformat. Nach Rückimport erwartet Gate A die zum Originalframework passende Markdown-/YAML-Spezifikation. XML-escaped Transporttext muss nicht wörtlich als YAML gespeichert sein. Quellfragmente werden vom Prompt durch Datentrennung geschützt.

## Risikoabhängige Scopematrix
`LOW` darf Compact/Direct nur bei expliziter genehmigter Scopeentscheidung und überzeugender Nicht-Kritikalität verwenden. `MEDIUM` erfordert begründete Reviewentscheidung, wenn Full ausgelassen wird. `HIGH` und `CRITICAL` verlangen bei implementierungsrelevanten Verträgen volle Yin/Yang-Absicherung, es sei denn das Framework sieht eine explizit nachweisbar äquivalente Ausnahme vor; ein bloßes Human-Waiver kann kein fehlendes Pflichttemplate oder eine kritische Intent-Regel ersetzen. Auth, Privacy, Security, APIs, Persistenz, Zahlungs-/Schreiboperationen und Reconciliation sind Full-Priorität. Der P05-Plan wird bei Bedarf **extern revidiert**, nicht heimlich von P06 umgeschrieben.

## Revisionsschonender Providerwechsel
Für jede Modellvariante bleiben `source_snapshot_id`, `scope_mode`, `expected_outputs` und kanonische Dokumentationsanforderungen identisch. Ein Wechsel von Modell A nach B muss nicht die Genesis oder Yin/Yang-Spezifikation neu interpretieren. Jede resultierende alternative Agentenantwort ist neuer Attempt und eigene Candidate-Revision, keine stille Ersetzung eines genehmigten Dokuments.

## Model Capabilities und Budget
Ein Prompt wird nur erzeugt, wenn die ausgewählten Template-/Sourcebytes mit Kontext-/Größenannahmen abgleichbar sind. Bei `SIZE_UNVERIFIED`, ungültiger XML-Escaping-Konfiguration, unbekannten Required Slots oder unvollständigem Profil wird der Export mit P04-Status blockiert oder zur menschlichen Review gemeldet. Automatisches Kürzen von Genesis-/Template-Normtext, um ein Context Window passend zu machen, ist verboten.

## Multiple Platforms
Onboarding-Ziele sind eine Menge. Für Desktop+Web müssen beide autorisierten Plattform-Scopes in Coverage/Tests erscheinen; nicht gewähltes Mobile darf vom Agenten nur als Nichtziel referenziert werden, nicht als heimlich hinzugefügte Anforderung. Bestandsquellen dürfen jedoch dokumentiert werden, ohne sie als Scope zu aktivieren.
