# P08 – Normative Quellenhierarchie und Cross-Owner-Matrix

## Quellenautorität
1. Explizite Nutzerentscheidungen und gefrorene P00; **nicht** das historische proprietäre Legacy-Framework-Layout.
2. P01 Framework-/Consumer-Grenzen; P02 Spec-/Baseline-/Contract-Authority; P03 Trace/Coverage; P04 Gate Policy; P05 Static Candidate; P06 Runtime Candidate; P07 Cross-/Semantic Candidate.
3. Alle Originalvorgänger sind in byteidentischen ZIPs referenziert, nicht als frei editierbare neue P08-Normen kopiert.
4. Synthetische P08-Fälle und dieser neue Entwurf ergänzen ausschließlich den P08-Owner-Bereich.

## Konkrete Imports ohne Zuständigkeitswechsel
| Quelle | P08 Import | Nicht übernehmen |
|---|---|---|
| P00 `schemas/evidence-manifest` | Evidence-ID/Run/Method/Trust Status | Keine Mutation des P00-Schemas |
| P00 `schemas/verification-report` | baseline/coverage/criterion_refs/gate_status | Kein eigener PASS-Status |
| P02 Baseline-Lock | signierter Spec-/Code-/Policy-/Tool-/Environment-Scope | Kein eigenständiger Contract-Generator |
| P03 Coverage/Test Planning | geschlossener MUST-Nenner und Test/Geltung | Kein stilles N/A |
| P04 Gate Status/Task DAG | block reasons und run_id | Kein Release-Orchestrator |
| P05 Static Proof | methodisch begrenzter Analyzer-Witness | Kein beliebiges AST-Verfahren |
| P06 Runner/Test Oracle | hostseitige Beobachtung und negatives Oracle | Kein Exitcode-only-Bewerten |
| P07 Semantic/Cross | Conflicts, Advisory, Witnesses | KI nie als PASS-Oracle |

## Nutzerentscheidungen aus diesem Chat
Der Checker wird **nach der Codeerstellung** gegen gefrorene Yin/Yang-Spec betrieben. Freigabe nur für vollständig mit zulässiger Evidenz verifizierten Pflichtscope. Fehlende/unklare Belege blockieren. Handoff an beliebige externe Coding-Agenten statt Codeänderungen durch Checker. Universelle Formate, lokale Nutzung, kein Cloud-/LLM-Zwang. Entfernte Tests und manipulierte Reports dürfen keine 100-%-Quote erzeugen. Cross-Module-Diff und Reproducibility sind Teil des bestätigten Funktionsumfangs.

## Architekturstatus
Quellen-Crosswalk weist auf echte FINAL-Archiv-Hashes, nicht auf eine erfolgreiche Implementierung. Alle Quellkategorien sind nachvollziehbar als Nutzer/P00, direkter Upstream, informativ/historisch oder neue Owner-Entscheidung klassifiziert. Veröffentlichte Code-/Lizenzanforderungen sind separat, kein Grund für falschen P08-Runtime-PASS.
