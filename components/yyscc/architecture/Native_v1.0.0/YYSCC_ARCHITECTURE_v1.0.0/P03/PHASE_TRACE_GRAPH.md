---
phase: P03
status: ARCHITECTURE_FINAL_FROZEN
version: 1.0.0
owner_scope: Traceability & Coverage Engine
artifact_type: architecture_documentation
---

# P03 – Graphsemantik, Kardinalität und Referenzauflösung


## 1. Datenstrukturen
Ein `TraceGraph` besteht aus `graph_id`, unveränderlichem `baseline`-Anker, `nodes[]` und `edges[]`. Jeder `TraceNode` enthält mindestens `node_id`, `kind`, `ref`, `revision`, `scope_id`, `provenance`. Knotenarten: `YIN_INTENT`, `YANG_CONTRACT`, `CRITERION`, `MODULE`, `CODE_ARTIFACT`, `TEST_DEFINITION`, `TEST_RUN`, `EVIDENCE`, `VERIFIER_CAPABILITY`, `PROHIBITION`. P03 legt logische Kanten fest; ein relationale Tabelle, flache JSON-Datei oder Graphengine darf alle dieselbe API erfüllen.

Jede `TraceEdge` besitzt `edge_id`, `relation`, `source_id`, `target_id`, `source_revision`, `target_revision`, `scope_id`, `provenance`, `status=RESOLVED|DECLARED|UNRESOLVED`. Die Idempotenzidentität ist das Tupel `(relation, source_id, target_id, source_revision, target_revision, scope_id, verification_id?)`. Zweimal dieselbe Kante mit unterschiedlichen IDs ist ein **Duplicate**, kein zweiter Nachweis. `DECLARED` ohne Materialisierung darf in einer Visualisierung erscheinen, kann aber kein Proof-Criterion erfüllen.

## 2. Zulässige Kanten (Typmatrix)
| Relation | Source type | Target type | Effekt |
|---|---|---|---|
| `yin_to_yang` | YIN_INTENT | YANG_CONTRACT | autorisierter technischer Vertrag für Intent |
| `requires_criterion` | YANG_CONTRACT | CRITERION | atomare normative Pflicht |
| `verified_by` | CRITERION | VERIFIER_CAPABILITY | definierte Methode/Capability, nicht Run |
| `implemented_by` | CRITERION | CODE_ARTIFACT | deklarierter Implementierungskandidat |
| `tested_by` | CRITERION | TEST_DEFINITION | Testdefinition / Oracle |
| `executes_definition` | TEST_RUN | TEST_DEFINITION | tatsächlich ausgeführte Testdefinition |
| `produces` | TEST_RUN | EVIDENCE | Run-Provenienz; Beleg kann untrusted sein |
| `proves` | EVIDENCE | CRITERION | nur P08-qualifizierter Beweis ist zählbar |
| `forbids` | PROHIBITION | CODE_ARTIFACT | explizite Zielverbotseigenschaft, noch kein Fail ohne Prüfung |
| `belongs_to` | CODE_ARTIFACT / YANG_CONTRACT | MODULE | Modul-Scope |
| `depends_on` | MODULE / YANG_CONTRACT | MODULE / YANG_CONTRACT | revisionsgebundene Abhängigkeit |
| `conflicts_with` | YANG_CONTRACT | YANG_CONTRACT | Konflikt bis Owner-Auflösung, symmetrisch als eine gerichtete Kante normalisiert |
| `supersedes` | YANG_CONTRACT | YANG_CONTRACT | explizite Normmigration, revision-sensitive |

P00 benutzt teilweise kürzere Bezeichner wie `implements`; P03 stellt `implemented_by` als **lokale Darstellung** bereit und dokumentiert die reversible Abbildung `implements ↔ implemented_by`. Derselbe physische Edge darf nicht mit beiden Namen doppelt gezählt werden. Das gilt ebenso für `verified_by` (P00) im Unterschied zu Proof-Edges; die P03-Präzisierung ist eine zusätzliche Struktur, keine inkompatible Änderung der P00-Relevanz. Externe Adapter müssen das angebotene Schema/Profil explizit deklarieren, keine stillschweigende Synonymauflösung.

## 3. Kardinalitäten und Integritätsprüfungen
- Jede aktive normative YIN_INTENT hat mindestens eine resolved `yin_to_yang`-Kante; `yang_contract_ids` und `related_yin_ids` müssen die gleiche Beziehung behaupten.
- Jede angewandte YANG_CONTRACT hat mindestens eine `requires_criterion`-Kante, sofern sie eine eigenständige Verpflichtung enthält; bloßes Struktur-/Informations-Element wird nicht automatisch gezählt.
- Jeder CRITERION hat mindestens eine `verified_by` und eine `tested_by`-Kante **oder** einen explizit normierten alternativen Verifikationsmodus ohne Testdefinition (z. B. Formalbeweis mit Oracle); Capability fehlt → UNKNOWN. Die P02-Pflichtmethoden sind authoritative; P03 darf sie nicht abschwächen.
- CODE_ARTIFACT muss existieren und im aktuellen CodeSnapshot auflösbar sein, andernfalls CodeLink `DECLARED`/`UNRESOLVED`.
- EVIDENCE führt `run_id`, code-/spec-/policy-/environment-revision und einen P08-bewerteten Truststatus. Eine reine `proves`-Edge ohne Trustvalidierung ist nicht countable.
- Jeder `target_id` und `source_id` liegt in `nodes`; Revisionen der Kante passen genau zum jeweiligen Knoten.
- Abgeleitete Backlinks werden aus gleichen `edge_id`s erzeugt; ein gespeicherter Rückwärtsindex muss hash-/synchronisationsgeprüft werden.
- Zyklen in normalen `depends_on` dürfen nicht durch Graphrekursion Daten verlieren; SCCs müssen als konfliktrelevante Einheiten gemeldet werden, wenn sie die Projektpolicy verletzen. `supersedes` darf keine Zyklen enthalten.

## 4. Fehlerauflösung ohne Phantomidentität
Resolver erhält `(node.kind, node.ref, node.revision, baseline.lock_digest)`. Kein Fallback auf „Datei mit ähnlichem Namen“, `HEAD`, `latest`, zufällige LLM-Ähnlichkeit oder Git-Remote-Stand. Vergleiche revisionssensitiv. Stale Cache mit fremdem Baselinehash darf nicht als gültige Kante dienen. Bei mehrere möglichen Treffern ist Resolution `UNRESOLVED`, nicht First-Match.

## 5. Graph-API (konzeptionell, keine Verpflichtung zu HTTP)
`buildGraph(baseline, registry, snapshots) -> TraceGraph | PreflightBlockers`; `resolveNode(ref, revision) -> Resolved | Ambiguous | Missing`; `outbound(nodeId, relation?)` / `inbound(nodeId, relation?)` liefern dieselben Edge-IDs; `tracePath(source, target)` liefert referenzierte, überprüfte Kanten mit Status; `findOrphans()` liefert Gruppen nach Failure-Reasons. Austauschformate stehen in `PHASE_DATA_SCHEMAS/trace-graph.schema.json`.

## 6. Complexity/DoS
Graph-Aufbau muss begrenzte Knoten-/Kantenmengen, maximale Pfadlänge und stabile Topologie-Sortierung erlauben; konkrete sichere Grenzwerte sind P11-Policy und dürfen nicht global künstlich beschränkt werden. Adapter dürfen keine untrusted Source-URIs unbeschränkt dereferenzieren. Der Kern muss bei Ressourcenlimit sauber `UNKNOWN/ERROR` liefern.
