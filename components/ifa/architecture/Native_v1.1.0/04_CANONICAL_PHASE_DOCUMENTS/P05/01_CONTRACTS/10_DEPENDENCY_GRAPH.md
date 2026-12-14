---
id: ifa.p05.10
phase: P05
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04
requirement_anchors: IFA-GEN-010
language: de
---

# P05.10 — Dependency Graph

**Normstatus:** Verbindlicher P05-Architekturvertrag; kein implementiertes System und keine autorisierte KI-Ausführung. P00 ist unveränderliche höhere Quelle, P01–P04 sind konsumierte, nicht überschreibbare Vorphasen.


## 1. Abhängigkeiten als getypte gerichtete Kanten
`depends_on` bezeichnet eine echte zeitliche/vertragliche Voraussetzung und ist kein bloßes „ist verwandt mit“. `consumes_contract`/`provides_contract` dienen Schnittstellenplanung, `supports` markiert nichtnormative Bezugnahme, `parent_of` die Modulhierarchie. P03 speichert das generische Graphformat; P05 definiert nur stage-spezifische Kantenregeln.

## 2. Prüfpflicht
Alle Edge-Endpoints müssen in der freigegebenen Modulrevision existieren. Self-Loops sind unzulässig. Ein Topological Sort ist für `depends_on` als Prüfmechanismus zulässig (deterministisch), aber die App entscheidet nicht, welche neue fachliche Abhängigkeit fehlen könnte. Bei Zyklus: `BLOCKED_DEPENDENCY_CYCLE`, außer es existiert ein explizit fachlich freigegebener Plan zur Auflösung (beispielsweise Aufteilung eines Vertrags), der als neue Revision durch externen Agenten vorgeschlagen und vom Nutzer genehmigt wird. Der Algorithmus darf den Zyklus nicht durch willkürliches Entfernen einer Kante „lösen“.

## 3. Pseudocode für reines Validieren
```text
assert all(edge.from in known_ids and edge.to in known_ids)
assert all(edge.from != edge.to)
assert no duplicate edge IDs
for edge in edges where edge.type == depends_on:
    assert acyclic(graph)
if cycle: emit BLOCKED_DEPENDENCY_CYCLE(paths)
else: emit topological_groups_for_display_only
```
Sortierung ist technische Visualisierung, keine Erfindung von Work Units. Parallelisierung nur, wenn alle extern definierten Prerequisites kompatibel sind.

## 4. Plattform- und Sicherheitsrandfälle
Ein Modul darf nur Zielplattformen aus akzeptierten Projekt-/Genesis-Constraints übernehmen. Security/Privacy-Zusagen dürfen nicht allein durch getrennte Module zu offenen „später“ Punkten verschoben werden. Bei nicht auflösbarem Dependency-Scope: `NEEDS_REVIEW_UNKNOWN_EDGE`, keine blanket `PASSED`-Markierung.

## 5. Versionsimpact
Für jede Kante wird InputSnapshot/Revision gespeichert. Wenn Source/Parent/Dependency geändert wird, markiert P03 die betroffenen Child-Snapshots `STALE` und erzwingt neue Review-Cycles. An unveränderten branch-exklusiven Scopes darf nicht ohne Impact-Beleg alles invalidiert werden.
