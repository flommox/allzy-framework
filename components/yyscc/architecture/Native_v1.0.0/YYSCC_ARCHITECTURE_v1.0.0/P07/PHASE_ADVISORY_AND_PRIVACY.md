---
phase: P07
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: SEMANTIC_CROSS
---

# Optional Semantic Review – Adapter, Governance und Privacy

## Zwei unabhängige Prüfpfade
(1) Normative/deterministische Prüfung auf materialisierten Verträgen, strikt providerfrei. (2) Zusätzlich opt-in-basierter semantischer Reviewer als Hypothesen- und Ambiguitätsgenerator. Beide Pfade sind separat abschalt-/erweiterbar; keine generische KI, SaaS, Cloud oder Online-Berechtigung ist Core-Voraussetzung. Ein rein lokaler Offlinebetrieb bleibt möglich.

## Descriptor / Capability Negotiation
`semantic-adapter.schema.json` besitzt adapter_id/version, execution LOCAL/REMOTE, deklarierte Unterstützung (Ambiguity, Spec Conflict Proposal, Interface Review, Source Annotation), Inputpolicy (network DENY, Opt-in, Datenminimierung, Secret Redaction, Retention), Output-Autorität ADVISORY_ONLY und Limitations. Der Host prüft deklarierte und tatsächlich verfügbare Capabilities. Ein Toolnamen-Match ist noch kein Proof. Unsupported Pflichtmethode ⇒ UNKNOWN/P04 Blocker.

## Eingabeverarbeitung
Nur ausdrücklich freigegebene, auf den relevanten Normbereich begrenzte Textauszüge. Vor Remote-Versand berechtigungsspezifische Sourceklassifikation, PII-/Secret-Minimierung, Quoten, Einwilligung und Empfänger-/Retentionoffenlegung. Keine versteckten Uploads oder unkontrollierten Follow-up-Aufrufe. Redaction darf nicht den geprüften Normsinn heimlich verändern: wenn textliche Aussage durch Redaction unentscheidbar, Ergebnis UNKNOWN statt künstliche Bestätigung.

## Review Output
`advisory-review.schema.json` bindet run, source/contract, code/spec/policy hashes, Prompt-Template-Hash, Input-Digest, Adapter-/Modelversion, Consentreferenz, Suggestionstyp, explizit unkalibrierte Konfidenz, Belegstellen, injection flags und Grenzen. `confidence=1.0` bleibt subjektive Kennzahl; niemals formales `PROVEN`. Ein Advisory erzeugt maximal einen prüfbaren Owner-Review-Auftrag oder optionalen zusätzlichen Testvorschlag; beide benötigen unabhängige Autorisierung.

## Modelle und Testbarkeit
Keine Modellliste, Provider-SDK, API-Key, Modellhost oder Netzwerkkonfiguration gehört zum Kernschema. Adapter werden über plattformneutrale JSON-Verträge angebunden; die spätere P10-Schnittstelle kann Streams und Responses standardisieren. Synthetische negative Fixtures beweisen, dass Advisory/PASS-Eskalation im Payload-Schema scheitert. Das beweist keine echte Prompt-Injection-Resistenz eines späteren Modells.
