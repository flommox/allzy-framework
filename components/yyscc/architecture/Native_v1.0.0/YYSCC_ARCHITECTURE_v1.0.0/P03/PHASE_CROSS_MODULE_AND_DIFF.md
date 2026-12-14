---
phase: P03
status: ARCHITECTURE_FINAL_FROZEN
version: 1.0.0
owner_scope: Traceability & Coverage Engine
artifact_type: architecture_documentation
---

# P03 – Revisionsdifferenzen, Modulverträge und Recheck-Impact


## 1. Cross-Module-Vollständigkeit
Eine `depends_on`-Kante referenziert einen vorhandenen, materiell aufgelösten Contract oder ein Modul, dessen Version die explizit eingefrorene Compatibility-Policy erfüllt. Reine Gleichheit des Modulnamens genügt nicht. Fehlende Module, unvereinbare Versionen oder Zyklen in `supersedes` sind Blocker. Abhängigkeiten können viele Ebenen haben; es gibt keine Verpflichtung zur zentralen Graphdatenbank. Der Graph wird bei Snapshot/Scopewechsel deterministisch neu oder inkrementell unter Invalidation aufgebaut.

## 2. Diff-Typen
- **ADDED:** Norm im neuen Inventar, nicht im alten. Muss mit eigenen Methoden und Evidence belegt werden.
- **REMOVED:** Norm existiert im alten Inventar, nicht im neuen. Requires Owner Change-/Supersedes-Entscheid, sonst Blocker.
- **MODIFIED:** gleiche Contract-/Criterion-ID, aber geänderte normative Revision, Geltung, Orakel, erforderliche Methode, Scope oder Policy-Härtung. Recheck ist Pflicht.
- **UNCHANGED:** ID/Revision/Normdefinition identisch und unberührte Abhängigkeiten; Evidence-Reuse dennoch nur nach P08-Freshnessregeln.

Für jede Änderung werden `affected_criterion_ids` und die transitive Impact Closure über `depends_on`, `implemented_by`, `tested_by`, `verified_by` ermittelt. Discovery-Änderungen oder neue unreferenzierte Features müssen im Impact berücksichtigt werden. Derselbe bloße Datei-Digest kann mit abweichender Toolchain oder Policy zu einer neuen Verifikationspflicht führen.

## 3. Determinismus
Diff-Eingänge sind zwei festgehaltene, materialisierte `baseline.lock_digest` plus ihre autorisierten Inventare. Algorithmus: nach stabiler Criterion-ID joinen; Revision/semantische Fingerprints vergleichen; Änderungen nach genau einer Kategorie zuordnen; alle entfernten Pflichten und neuen Pflichtprüfungen explizit auflisten. Merge oder Split benötigt `supersedes` mit Owner-Autorität. Mehrdeutige Migration = `UNRESOLVED`, kein automatisches Matching aufgrund Textähnlichkeit.

## 4. Gate-Bedeutung
Eine `TraceDiff` ist kein `VerificationReport`. Diagnostic-Impact darf Wiederholungen beschleunigen, aber nicht finale Pflicht-Coverage ersetzen. Alte grüne Evidence beweist neuen Contract nur mit P08-Freshness und tatsächlich unveränderten Inputs und Trustbedingungen. Ein gelöschter Test wird als `TEST_REMOVED`-Impact erfasst, auch wenn der Code gleich bleibt.

## 5. Negative Graphfälle
Dangling DependOn, inkompatible Module, falsche supersedes-Richtung, zyklisches supersedes, unapproved removal, geänderte Policy ohne neues Baseline-Lock, duplicate Edge, mehrfacher Nachweis aus derselben Evidence und unvollständige Impact Closure müssen gegen den Besitzervertrag gesondert geprüft werden.
