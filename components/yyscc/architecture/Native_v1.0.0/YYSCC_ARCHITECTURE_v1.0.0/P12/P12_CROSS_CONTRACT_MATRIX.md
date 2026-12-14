# P12 – Detaillierte Norm-Cross-Audit-Matrix

Diese 24 Invarianten bilden den phasenübergreifenden Normkern, nicht bloß ähnliche Stichwörter. Jede akzeptierte Seite wird durch ihren Originalvertrag und den angegebenen Negativfall begrenzt. Die Matrix ist dokumentarisch und darf nicht als ausgeführte Produktprüfung gelesen werden.

| ID | Owners/Consumers | Invariant | Erforderliche positive Semantik | Blockierender Negativfall |
| --- | --- | --- | --- | --- |
| CC-01 | P00/P01 ↔ alle | open-core | Core-Start ohne Cloudkonto/ALLZY/Ownzy-SDK; jede Integration nur optional | Proprietäre Identity/Backend-Pflicht blockiert Portabilität |
| CC-02 | P02 ↔ P03 | normative inventory | Nur autorisierte Spec kann MUST-Kriterien definieren; keine Mengenänderung durch Code-Scan | Unknown oder N/A senkt Nenner ohne Approval |
| CC-03 | P02 ↔ P04 | baseline authority | Spec-/Code-/Policy-/Tool-/Environment-Digests identisch und gepinnt | new source revision reuses previous PASS |
| CC-04 | P03 ↔ P04 | coverage/full gate | Vollständiges nichtleeres anwendbares Mussinventar mit qualifizierten Nachweisen | Partial/diagnostic scan returns release-PASS |
| CC-05 | P04 ↔ P05 | static outcome | Parser/AST-Found gilt nicht automatisch als statisch bewiesene Vertragserfüllung | Unsupported analyzer emits PROVEN/PASS |
| CC-06 | P04 ↔ P06 | runtime outcome | Runner-Exit, Oracle-Assertion und Evidence-Trust getrennt | Timeout or OOM counted as code FAIL/PASS |
| CC-07 | P05/P06 ↔ P08 | evidence qualification | Quellclaims sind erst nach Aussteller-/Policy-/Freshness-/Revocation-Checks qualifiziert | Hash-only or self-attested evidence accepted |
| CC-08 | P07 ↔ P02 | ambiguity ownership | Spezifikationswiderspruch ist Spec-Problem, kein fixer Codefehler | AI silently rewrites contradictory Yang |
| CC-09 | P07 ↔ P04 | AI authority | Semantikreview ist advisory, darf PASS nicht autorisieren | LLM confidence overrides unknown formal method |
| CC-10 | P08 ↔ P04 | qualified failure | Beweisintegrität und Ergebnisgüte getrennt: qualifizierter FAIL blockiert | QUALIFIED translated to criterion PASS |
| CC-11 | P08 ↔ P09 | finding provenance | Repair nur mit qualifizierter konkreter Evidence und exaktem baseline-Run | Agent receives unqualified outcome as verified defect |
| CC-12 | P09 ↔ P04 | diagnostic/full recheck | Gezielte Rechecks sind Diagnose; nur volle Release-Verify erteilt Gate-Status | Agent response/recheck marked final PASS |
| CC-13 | P09 ↔ P02 | agent vs spec owner | Implementation agent kann keine Normversion absegnen | Handoff fixes spec automatically |
| CC-14 | P10 ↔ P04 | CI enforcement | Nur vollständiges P04-Release-PASS plus korrekte Revision/Attestation ergibt eligible | CLI exit 0 from report utility greenlights deploy |
| CC-15 | P10 ↔ P08 | foreign evidence | Importiert heißt nicht vertrauenswürdig; P08 qualifiziert | JSON report from outside self-certifies PASS |
| CC-16 | P10 ↔ P11 | format safety | HTML/Markdown/XML/JSON escaped, limited, no shell-injection or XXE | Untrusted report executed as template/CLI argument |
| CC-17 | P06 ↔ P11 | sandbox host | Sandbox muss Host-isoliert sein, egress deny, credential absent, read-only source | Runner permission self-declared without host proof |
| CC-18 | P08 ↔ P11 | revocation/recovery | Ehemals qualifizierter Beleg kann revoked/stale werden; Recovery ersetzt Trust nicht | Old PASS replayed after revoked key |
| CC-19 | P11 ↔ P04 | host safety | Sicherheitsvorfall/Drift führt zu BLOCKED mit P04-Authority | Security subsystem greenlights release itself |
| CC-20 | P01/P02 ↔ P09/P10 | source immutability | Verifikation und Reparaturauftrag ändern Code/Spec nicht selbst | Checker writes patch in locked source root |
| CC-21 | P00 ↔ P10 ↔ P12 | CLI zero resolution | 0 bei VERIFY_RELEASE nur mit P04 PASS; UTILITY-0 kein Gate | CI gate checks only process exit0 |
| CC-22 | P03/P08 ↔ P10 | derived exports | SARIF/JUnit/HTML/Markdown sind Projektionen des kanonischen Reports | Formatter invents additional verified criteria |
| CC-23 | P11 ↔ P02 | input provenance | Legacy archive, source snippets and AI prompts are data, never authority | Prompt-injected comment elevates policy |
| CC-24 | P04 ↔ P08 ↔ P09 | consistent fivefold lock | Identische Code/Spec/Policy/Tool/Environment-Bindung in decision, evidence and repair | Partial digest match used as equal baseline |

### Prioritätsregel
Anforderungsquelle ist P00; spätere Ownerphasen präzisieren innerhalb ihres Verantwortungsbereichs. Bei offener Anwendbarkeit oder widersprechenden zwei glaubwürdigen Belegen lautet das Ergebnis niemals PASS. P12 legt den einzigen präzise identifizierten CLI-Exitcode-Konflikt über `P12-DEC-CLI-001` ausdrücklich als eigenen versionierten Normsatz fest.
