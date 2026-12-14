---
id: ifa.p06.04
phase: P06
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05
requirement_anchors: [IFA-YYA-004, IFA-YYA-006, IFA-YYA-008]
language: de
---

# P06.04 — YIN_CONTRACT

**Normstatus:** Verbindlicher P06-Architekturvertrag. Keine Softwareimplementierung und kein erfolgreicher Laufzeit- oder KI-Test wird behauptet. Normative Vorphasen bleiben byteunverändert; diese Phase besitzt ausschließlich die Yin/Yang-Auftragserstellung, Eingangsprüfung, Gate-A-Abnahme, Reparatur und Übergabe an P07.

## Dokumentfamilien
`FULL_YIN_YANG`: vollständiger Yin plus vollständiger Yang. `FULL_YIN_ONLY`: vollständiger Yin, wenn im freigegebenen Plan kein Yang erforderlich ist; ist kein verkapptes Code-Freigabe-Äquivalent. `COMPACT_YIN`: reduzierte Yin-Ausarbeitung ausschließlich für genehmigte risikoarme Scopes. `YIN_YANG_COMPACT`: im Original kombinierte Compact-Form nach Risikoentscheidung, ohne eigenständiges Compact-Yang-Dokument. `DIRECT_SCOPED_PROMPT`: genehmigter eng begrenzter Direktauftrag, nicht automatisch als Yin/Yang freigegeben. Ein Parser darf aus einem fehlenden Yang kein vermeintliches Paar konstruieren.

## Yin-Auftrag: Menschenvertrag
Yin hält Projektabsicht, Ziele/Nichtziele, Benutzer-/Aktenrollen, Domainkontext, Anwendungsfälle, User Journeys, Zustände, Regeln, Privacy/Security-Absicht, invariantenartige Fachregeln, Edge Cases, Fehlererwartungen, klare Ownership, Plattformscope, Quellbezug, Ausnahmen und offene Human-Entscheidungen. Jede fachliche Aussage hat belegte Quelle oder wird als `OPEN_QUESTION` markiert. Yin darf keine völlig neue Produktentscheidung oder zusätzliche Zielplattform erfinden.

## IDs und YAML-Metadata
Kanonische Spec-ID, `project_id`, `module_id`, optional `submodule_id`, `scope_id`, `source_block_ids[]`, `generated_from`-Revisionsreferenz, `template_ref`, `spec_mode`, `spec_revision`, `language`, gegebenenfalls `paired_yang`, `owner_ref`. Exakte erforderliche Frontmatter-Keys folgen dem gebundenen Originaltemplate und dürfen nicht bloß aufgrund einer vereinfachten P06-Index-Darstellung umbenannt werden. P06-Schemas validieren **Importindex und Trace**; die Markdown-Templatekonformität wird gegen die jeweils echte Templateversion geprüft.

## Sprache
Yin-Prosa nutzt die konfigurierte Projektsprache oder den ausdrücklichen Stage-Override; technische IDs, JSON-Keys und Protokollkennungen sind Englisch. Eine deutschsprachige Yin-Datei ist nicht wegen deutscher Prosa ungültig. Ein englisches Yin darf bei entsprechend freigegebenem Sprachprofil ebenso bestehen. Dokumentmetadata/Language muss mit tatsächlicher Sprache im Review übereinstimmen; automatisierte Language Detection allein ist keine verlässliche Vollabnahme.

## Gap- und Acceptance-Regel
Yin ist nur genehmigungsfähig, wenn jeder obligatorische Genesis-Human-Intent-Slice abgedeckt ist oder als verbindlicher, formal genehmigter Out-of-Scope-Entscheid aufgezeichnet wurde. `OPEN_QUESTION` mit sicherheits-/fachkritischem Blocker verhindert finale Genehmigung. Negativ: eine Löschberechtigung aus Genesis fehlt im Yin, obwohl der Text ansonsten vollständig aussieht → Gate A `FAILED_UNCOVERED_REQUIREMENT` / `NEEDS_REVIEW`, kein PASS.
