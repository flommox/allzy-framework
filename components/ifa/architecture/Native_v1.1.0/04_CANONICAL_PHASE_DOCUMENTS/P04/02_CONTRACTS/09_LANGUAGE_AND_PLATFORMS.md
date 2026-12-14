---
id: ifa.p04.09_language_and_platforms
phase: P04
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
requirement_anchors: IFA-PRO-006, IFA-PRO-005
language: de
---

# P04.09 — Sprachen, Zielplattformen und Agentumgebungen


## Drei Achsen
`instruction_language` (z. B. de/en), `target_platform_ids[]` (wo das spätere Produkt laufen soll), `agent_runtime_profile_ref` (externe Eingabe-/Laufzeitoberfläche) und `model_profile_id` sind unabhängig. Sprachauswahl wirkt nur auf genehmigte Task-Prompt-Wortlaute und UI; darf keine ursprünglichen Zitate, Normanforderungen oder Codeidentifier unbemerkt übersetzen. Fachliche Quelltexte bleiben mit unverändertem Hash gespeichert.

## Multi-Select
Desktop + Web ohne Mobile ist ein gültiges Projektziel. Plattformen aus P03-Record `target_platforms` referenzieren nur vom Nutzer gewählte Einträge; bei ACTIVE-Projekt muss mindestens ein Plattformrecord existieren. `platform_constraints` müssen auf vom Anwender bestätigte Quelle zurückführbar sein. Kein Modellprofil bestimmt automatisch die Programmierplattform. Beim ersten Genesis-Prompt darf ein noch offener Plattformdetailpunkt als `UNRESOLVED_PLATFORM_DETAIL` erscheinen, sofern der zugrunde liegende Stage-Contract dies zulässt.

## Sprach-/Outputkontrakt
Die Templateversion erklärt ihre unterstützten `instruction_languages`; bei nicht vorhandener Übersetzung universelles Format mit vom Benutzer genehmigter Sprache oder `BLOCKED_LANGUAGE_VARIANT`, nicht automatisch erfundene Fachübersetzung. Operator-Anweisungen für den Zielagenten können auf Englisch ausgegeben werden, während Quellen und Projektdokumente unverändert deutsch bleiben. Modell- und Transportprofile können unterschiedliche Formatpräferenzen für dieselbe Sprache besitzen.

## Plattformänderungen
Eine Änderung der fachlichen Zielplattformen kann Genesis-/Yin/Yang-/Acceptance-Abhängigkeiten invalidieren und muss über den P03-Impact-Graph laufen. Eine Änderung der UI-Anzeigesprache allein ändert keine approvten fachlichen Normbytes.
