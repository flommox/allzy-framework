---
id: ifa.p04.07_input_output_conformance
phase: P04
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
requirement_anchors: IFA-PRO-010, IFA-PRO-007
language: de
---

# P04.07 — Input/Output Contracts und Handoff-Provenienz


## Inputs vor Materialisierung
Erforderlich: gültiger Stage-Contract (P05/P06/P07/P09 Owner), vollständiger SourceSnapshot mit aktuellen Byte-Hashes, benötigtes Template tatsächlich lesbar, Template-Version/Hash, eindeutige IDs, Prompt-/Model-/Formatprofilrevisionen, erwarteter Ausgabevertrag, bei Einzelausführung exakte Work-Unit-ID und gegebenenfalls genehmigte Dependency-Handoffs. Fehlt einer dieser Pflichtinputs, wird nicht geraten: `BLOCKED_MISSING_CONTRACT`, `SOURCE_UNAVAILABLE`, `BLOCKED_HASH_MISMATCH` oder entsprechender spezifischer Blocker.

## Outputs
Der Compositor darf ausschließlich `prompts/*.md|*.xml|*.txt`, einen geordneten `HANDOFF_INDEX.md`, überprüfbare Manifeste und Quellenkopien/Refs (mit User-Freigabe) erzeugen. Ein generierter Text **darf keine neue Genesis-/Yin-/Yang-/Work-Unit-/Acceptance-Anforderung erfinden**. Das erwartet-für-Agenten Outputset stammt aus dem genehmigten jeweiligen Stage-Contract; der Compositor setzt es nur wort- und bytegetreu ein.

## Eingangs-/Ausgangskontrolle
- Alle im Prompt behaupteten Source-IDs müssen existieren, aktuelle Revision/Hash behalten und im exportierten Source-Manifest aufgelöst sein.
- Jeder `required_input` muss an ein tatsächliches Byteobjekt, klar aufgelösten Manifest-Ref oder ausdrücklich autorisierte, zugängliche Ressource gebunden sein; ein toter URL-Verweis genügt nicht.
- `expected_outputs` sind positive, eindeutige, nicht leere, sichere relative Dateien/Records; bei Docs-Package A/C/C erfolgt genau die externe Ausgabe, nie App-eigene Dokumentenerzeugung.
- Handoff zeigt `profile_snapshot`, `template_sha256`, `source_snapshot_digest`, `output_contract_id` und deterministischen `content_digest`.
- Transportoperationen und Agentenantworten sind P08/P09-Zuständigkeit; Handoff-Text darf eine Ausführung **nicht** als begonnen oder erfolgreich markieren.

## Validierung
Der Strukturvalidator darf Parsbarkeit, exakte Quellenreferenzen, Pflichtslots, erlaubte Ausgabe-Dateien, Escape-Konformität und deterministischen Re-Render prüfen. Kein Parser kann ohne externe semantische Evidenz garantieren, dass ein KI-Agent den Text richtig verstehen oder beantworten wird.
