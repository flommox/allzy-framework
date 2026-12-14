---
id: yy.scc.p00.contract-trace
kind: architecture-baseline
status: P00_BASELINE_FROZEN
version: 1.0.0
---

# P00 – Kontraktmodell, Identität, Traceability und Evidenz

## 1. Datenhoheit und Lesemodell
Die externe Yin/Yang-Spezifikation bleibt die **autoritative Vertragsquelle**. Der Checker erstellt für einen einzelnen Lauf eine normalisierte, explizit **abgeleitete** Sicht. Diese kann lokal als JSON-Dokument vorliegen oder über austauschbare Adapter geliefert werden. Es gibt keine vom Checker selbst verwaltete Wahrheit über Fachregeln, keine obligatorische Datenbank und keine implizite Online-Registrierung.

Drei getrennte Revisionsräume:
1. **Contract revision:** Yin-/Yang-Vereinbarungen mit unveränderlichem normativem Requirement-Inventar und Applicability-Regeln.
2. **Implementation revision:** konkrete Source-/Build-/Binary-/Runtime-Artefakte mitsamt Hash-Snapshot.
3. **Verification revision:** Checker-Version, Policy, Adapter-Versionen, Umgebung, Trust-Policy, Evidenz und Run-ID.

Gate-Freigaben sind zu ihrem vollständigen Schlüssel `sha256(spec + code + policy + toolchain + environment + requiredEvidence)` gebunden, wobei die kanonische Serialisierung und Hashes dokumentiert sein müssen. Ein Roh-SHA256 ohne bestätigte Herkunft belegt **Integrität, nicht vertrauenswürdige Autorenschaft**.

## 2. Normativer Identifier-Raum
- Namespace: projektunabhängig, im jeweiligen Projekt eindeutig, etwa `urn:yy:contract:auth.lockout:1.2.0` oder ein expliziter Project-URI. Framework kann kein globales Projektnamen- oder User-ID-Schema erzwingen.
- `contract_id` bleibt stabil über redaktionelle Bearbeitungen, wenn Bedeutung unverändert. Semantische Änderungen erhöhen `contract_revision`; vollständige Umbenennungen erzeugen explizite `supersedes`-Beziehungen, nicht stilles ID-Recycling.
- `requirement_id` (Pflicht): eindeutiger Contract mit normativer Definition und `modality: MUST | MUST_NOT | SHOULD | MAY`; nur MUST/MUST_NOT erzeugen standardmäßig harte Gate-Obligationen. Wenn ein Projekt weitere Modalitäten hart gate-t, muss es sie im eingefrorenen `VerificationPolicy` explizit erklären.
- `source_ref`: URI/Pfad, Revision, optional Bereich/Anker und Dokumentfingerprint. Darf nicht aus einem lose gleichen Namen geraten werden.
- `code_ref`: relativer Workspace-Pfad oder URI + Revision + optional Zeilenbereich/AST-Symbol; darf ohne real geprüfte Code-Basis nicht als gesicherte Fundstelle deklariert werden.
- `test_id` und `evidence_id`: eindeutig im Run-Kontext; Testdefinition und tatsächlicher Testlauf sind eigene Objekte.
- `trace_edge`: `yin_to_yang`, `implements`, `verified_by`, `tested_by`, `proves`, `forbids`, `depends_on`, `conflicts_with`, `supersedes`; unbekannte Beziehungen sind validierungsbedürftig, keine stillschweigenden Gleichsetzungen.

## 3. Canonical Contract Anchor
Das P00-Schema `schemas/contract-anchor.schema.json` definiert den kleinsten unabhängigen Vertragsanker:
`schema_version`, `contract_id`, `contract_revision`, `modality`, `kind`, `title`, `normative_text`, `source_ref`, `applicability`, `verification_requirements`, `related_yin_ids`, `related_yang_ids`, `trace_refs`, `expected_outcome`, `prohibited_outcome` optional. `contract_id`, `modality`, normative Source und mindestens eine explizite Prüfmethode sind Pflicht für hard-gated Criteria. Abgeleitete Annotations dürfen Contract-Anker nur referenzieren, niemals Normtexte stillschweigend überschreiben.

**`kind`-Katalog:** `schema`, `api`, `state_machine`, `error`, `invariant`, `authorization`, `privacy`, `boundary`, `user_workflow`, `non_functional`, `architecture_pattern`, `integration`, `test_acceptance`, `scope_prohibition`. Projektspezifische `kind`-Erweiterung möglich via Namespaced Extension, nicht über unkontrollierten Freitext.

**`applicability`:** boolesche Entscheidungsregel oder mit benannten Variablen ausdrückbare Predicates; Ergebnis ist `IN_SCOPE`, `OUT_OF_SCOPE` oder `UNRESOLVED`. Nur `OUT_OF_SCOPE` mit vom Contract Owner signierter/autorisiert definierter Geltung kann `NOT_APPLICABLE` legitimieren; `UNRESOLVED` führt zu `UNKNOWN` bzw. `SPEC_GAP`.

**`verification_requirements`:** pro Vertrag mindestens eine verpflichtende Prüfspezifikation mit `verification_method`, `verification_profile`, `required_capabilities`, `required_evidence_type`, `acceptance_criteria` und `negative_assertions` sofern sicherheitsrelevant. Ein `annotation_present`-Test allein belegt kein fachliches Verhalten.

## 4. Traceability-Graph
Eine Mindestgraph-Struktur benötigt `nodes` mit `type`, `ref`, `revision`, `scope` und `edges` mit explizitem `relation`, `source_id`, `target_id` und `provenance`. Er ist **kein verpflichtender Graphdatenbankserver**. Eine Dateiliste, Git-Blob-Layer oder relationales Modell kann denselben Graph deterministisch materialisieren.

Pflichtkanten und Prüfansprüche:
- Jede normative Yin-Anforderung besitzt mindestens eine autorisierte `yin_to_yang`-Kante oder wird als `SPEC_GAP` blockiert. Nicht jeder Yin-Satz ist normativ; das Manifest bestimmt die Pflichtmenge.
- Jede normative Yang-Obligation gehört zur gültigen Spec-Baseline, besitzt Prüfkriterien und ist auf Code und/oder Testartefakte als Evidence verknüpfbar; unbelegte Verbindung erzeugt `UNKNOWN`/`NOT_RUN`.
- Jedes `PASS` besitzt eine gerichtete `proves`-Kette von vertrauenswürdiger Evidence zur exakt passenden Anforderung und Revision.
- Beziehungen können `many-to-many` sein, die Coverage-Zählung ist dennoch pro **eindeutiger Requirement-ID**.
- Statusänderungen, gelöschte Tests und hinzugekommene Pflichtknoten erzeugen nachvollziehbare Delta-Events.

## 5. Coverage-Algebra
Sei `R` die eingefrorene Menge aller Pflicht-Requirements, `A ⊆ R` die nach autorisierter Scope-Entscheidung anwendbaren Anforderungen und `V ⊆ A` die durch zulässige, frische, vertrauenswürdige Evidenz bestandenen Anforderungen.

- `inventory_count = |R|`; `applicable_count = |A|`; `verified_pass_count = |V|`.
- `mandatory_coverage = |V| / |A|`, **nur wenn `|A| > 0`, alle Geltungsentscheidungen gelöst sind und das Baseline-Inventory vollständig ist**.
- Falls `A` leer oder Inventar unbekannt, ist der Quotient **nicht** als `100 % PASS` interpretierbar. Ein bewusst leerer konfigurierter Scope kann `NO_APPLICABLE_CHECKS` erzeugen, aber nicht den Release-PASS vortäuschen.
- Jede Pflichtprüfung erhält `PASS`, `FAIL`, `UNKNOWN`, `ERROR`, `NOT_RUN` oder durch autorisierte Scopebegründung `NOT_APPLICABLE`. `FAIL`, `UNKNOWN`, `ERROR`, `NOT_RUN` blockieren.
- `verified_pass_count` zählt jede Requirement-ID maximal einmal, auch wenn mehrere Tests oder Adapter dasselbe Kriterium belegen. Bei widersprechenden Ergebnissen gewinnt nicht blind die Mehrheit: Evidenzklasse, Trust und Konflikt lösen `EVIDENCE_CONFLICT` aus.

**Beispiel:** 500 verpflichtende Anforderungen, alle anwendbar; 480 durch valide Tests nachgewiesen, 20 nicht bewertet. `mandatory_coverage=96 %`; trotz 100 % grüner ausgeführter Tests bleibt das Release-Gate `BLOCKED`.

## 6. Identität von Tests, Belegen und Reports
- `test_definition_id`: statischer Testvertrag, inklusive Inputklasse, Orakel/Assertions, erwarteten negativen Verläufen und Contract-Revisionsanker.
- `test_run_id`: konkrete Ausführung, die Test-Definition plus Runner/Sandbox/Environment/Code-Revision bindet.
- `evidence_id`: unveränderlicher Nachweis-Eintrag; referenziert Artifact Hash, Issuer-Trust, Beobachtung, Methodik, Status, Zeit und optional Verifikationssignatur.
- `finding_id`: stabiler Digest aus `contract_id + finding_class + location fingerprint + baseline` pro Run; nicht aus LLM-Fließtext ableiten.
- `run_id`: eindeutiger, vom Controller definierter Identifier; Replays referenzieren `parent_run_id` und werden nicht unbemerkt mit altem PASS verschmolzen.

## 7. Minimal-Kardinalitäten
| Objekt | Pflichtbeziehungen | Unzulässige Zustände |
|---|---|---|
| SpecBaseline | ≥1 normative Contract-Anker oder explizit leeres Scope-Verbot | Normstatus ohne Hash/Revision |
| Contract Anchor | genau eine autoritative semantische Definition je Revision | zwei widersprechende Definitionen gleicher ID/Version |
| Criterion | ≥1 autorisierte Methode, ≥1 erwartetes Resultat | ungetestete Pflicht als PASS |
| Code Snapshot | ≥1 tatsächlicher Quell-/Binary-/Interface-Fingerprint | wildcard HEAD als unveränderlicher Hash |
| Evidence | 1 Run + 1 Spec/Code/Policy Scope + Trust-Resultat | nackter PASS-Text als Beleg |
| Finding | ≥1 Requirement/Contract-ID oder explizit Preflight-Klasse | generisches Fehlerprompt ohne Quelle |
| RepairHandoff | 1 verifizierter Report + deterministisch referenzierte Findings | ungeprüfte Codeänderung durch Checker |
| VerificationReport | 1 Run, 1 Baseline, Status, Pflichtinventar und Evidence-Zuordnung | aggregierter PASS ohne Scope |

## 8. Versionierung und Migrationsregeln
`schema_version` bezeichnet die Austauschformatversion; `contract_revision` die normative Vertragsrevision; `run_id` einen einzelnen Versuch; `tool_version` die Checker-Implementierung; `policy_revision` die Gate-Policy; `adapter_version` eine Capability-Implementierung. Diese Felder sind niemals austauschbar.

Breaking Changes in Schemas erfordern neue Major-Version und deklarierte Migration. Unbekannte Pflichtfelder im inkompatiblen Schema führen zu einem sicheren Parser-/Preflight-Fehler. Optionaler Extension-Bereich darf unter registriertem Namespace Payload erweitern, aber keine bekannte Norm abschwächen.

## 9. Grenzen der maschinenlesbaren Formalisierung
Nicht jeder Yin-Satz ist unmittelbar mathematisch prüfbar. Die Architektursuite muss einen autorisierten Transformationsweg in eine explizite Yang-Obligation oder einen beschlossenen `SPEC_GAP` definieren. Ein generisches Textverständnis durch LLM ist **kein Ersatz** für maschinenlesbare Anforderungen, gültige Testorakel oder autorisierte Menschenentscheidungen. Jeder Anspruch auf Conformance muss daher `verification_method`, `evidence_strength` und `limitations` nennen.
