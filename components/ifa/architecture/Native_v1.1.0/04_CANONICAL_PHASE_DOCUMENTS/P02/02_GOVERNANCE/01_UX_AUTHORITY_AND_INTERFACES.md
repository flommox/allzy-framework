# P02 — Autorität, Schnittstellen und Grenzen

## Source chain
- `P00_ORIGINAL_BYTE_IDENTICAL.zip` SHA-256 `e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f` (identisch zu P00-FINAL-FROZEN, 26 Dateieinträge).
- `P01_ORIGINAL_BYTE_IDENTICAL.zip` SHA-256 `efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024` (identisch zu P01 PRODUCT MASTER FINAL, 55 Dateieinträge); enthält selbst P00 als Original und ausgepackte Kopie.
- `P00_BASELINE/` sowie `P01_BASELINE/` enthalten zusätzlich direkte byteidentische Dateikopien der jeweiligen Originale, um die P02-Prüfung ohne Entpackung verschachtelter Archive zu ermöglichen.
- Reihenfolge: explizite aktuelle Entscheidung → kanonische Framework-Regeln soweit kompatibel → P00 frozen → P01 product master → P02 UX owner → illustrative Beispiele. P02 beansprucht keine Code-/Schema-/Adapter-/Providerautorität.

## Owned scope P02
10 requirements: IFA-ONB-001, IFA-ONB-002, IFA-ONB-003, IFA-ONB-004, IFA-ONB-005, IFA-ONB-006, IFA-ONB-007, IFA-ONB-008, IFA-ONB-009, IFA-ONB-010. Zwei P00-Entscheidungen: `D020` und `D025`. P02 erzeugt keine neuen Mandatory-Fachanforderungen für P03–P10, sondern beschreibt UI-Prüfbedingungen für bereits fixierte Verhaltensregeln.

## Cross-phase interfaces
| Phase | Eingang aus P02 | Normative Zuständigkeit bleibt dort |
|---|---|---|
| P03 | Feld-/Entitätsbedürfnisse, Statusachsen, Recovery-/Resume-Anzeige, Actor-Auditfelder | Schemas, Persistenz, Migration, echte Transition/Impact-Regeln |
| P04 | Profil-Eingabemasken, Prompt-Preview, Formatwarnung/Modelle, Template-Choice | Provider-/Modell-/Template-Schema, Prompt-Composition, Token-Budget, XML-Output |
| P05 | Onboarding→Genesis→Seg/Mod-Anzeigen und Quellenreview | Genesis-/Segmentierung-/Modularisierungs-Handoff/Ownerlogik |
| P06 | Yin/Yang-Paare, Needs-Review- und Gate-A-Ergebnisvisualisierung | fachliche/strukturelle Gate-A-Regeln |
| P07 | Drei-Dokumente-Ansicht, Work-Unit-Check und Gate B | kanonischer Docs-Vertrag und Gate-B-Coverage |
| P08 | „Send with“-/Batch-/Offline-Fallback-UX | Transporte, Adapter-Consent, Capability-Regeln, Fragment-/Returnprotokolle |
| P09 | Code-Return, Gate-C-Evidenz und Unit/Package/Project-Close | Code- und externe Test-Evidence-Regeln, Gate C, Close Semantik |
| P10 | Accessibility-Tests, Sicherheitswarnungen, Importscope | Security Controls, Threat Model, QA und unabhängiger Full Audit |

## Non-negotiable safety and truth claims
Die Application schreibt weder Genesis noch Yin/Yang noch die drei kanonischen Implementation Docs noch Code; sie führt keine KI-Inferenz, fremden Code, Tests, Buildjobs oder selbständige Agenten aus. Jeder Handoff ist manuell möglich; ein optionaler externer Adapter kann höchstens mit ausdrücklichem Nutzer-Consent transportieren. Keine benannten proprietären Tools, Verträge, Logos, Domains oder Provider als Pflicht. Farbige UI-Statusanzeigen sind keine Grundlage für technisches PASS.

## Open handoffs, not hidden decisions
- `O-01` (App Client/runtime) bleibt nach P02 eine **nicht festgelegte technische Implementierungsentscheidung**; P02 ist runtime-agnostisch.
- `O-14` (UI/Designsystem/Shortcuts) ist als *verbindliches Verhalten* geklärt: Screenstruktur, Tastatur-/Semantik-/WCAG-Kriterien und Statusdesign. Konkrete Farben, Component Toolkit, UI Framework und Layout-Token sind bewusst nicht festgelegt.
- Schema-/Hash-/Writer-Algorithmen P03, Modelle-/XML-Prompt exact P04, fachliche Gates P06/P07/P09, Adapterdetails P08, Security-Limits P10 offen.
- Ein vollständig ausgearbeiteter UI-Vertrag ersetzt keinen empirischen Nutzertest oder WCAG-AT-Test.
