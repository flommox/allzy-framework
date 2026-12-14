---
id: ifa.p05.09
phase: P05
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04
requirement_anchors: IFA-GEN-009
language: de
---

# P05.09 — Module Ownership

**Normstatus:** Verbindlicher P05-Architekturvertrag; kein implementiertes System und keine autorisierte KI-Ausführung. P00 ist unveränderliche höhere Quelle, P01–P04 sind konsumierte, nicht überschreibbare Vorphasen.


## 1. Ein Owner je normativem Scope
Jeder relevante Scope erhält genau einen `primary_owner_module_id` (oder `primary_owner_submodule_id`) über die gesamte fachlich freigegebene Modulhierarchie. `consumer_ids[]` und `guard_ids[]` können zusätzliche Beziehungen dokumentieren, aber niemals den Primary Owner heimlich ersetzen. Ein Scope ist entweder geplant/owned oder explizit `OPEN_DECISION`/`OUT_OF_SCOPE_APPROVED`; eine stille Lücke ist Fail.

## 2. Parent-/Submodule-Beziehung
Submodule erben die zulässigen Parent-Grenzen; sie dürfen nur explizit delegierte Teilscopes besitzen. Wenn Parent und Kind dieselbe Scope-ID beanspruchen, muss das Ownership-Modell deklarieren, ob Parent übergeordnet/administrativ oder Primary Owner auf Blattstufe ist; zwei normative Primärbesitzer sind unzulässig. `parent_module_id` muss existieren und zum gleichen Projekt/Snapshot gehören.

## 3. Supporting Contracts
`consumes_contracts` zeigt nur erforderliche verifizierte Eingangsverträge; `provides_contracts` zeigt die geplanten Ausgänge. Wenn ein Vertrag noch gar nicht existiert, `CONTRACT_PLANNED_NOT_IMPLEMENTED` markieren. Ein fremdes oder privates Product-SDK ist keine Pflicht im offenen Framework; neutrale Schnittstellen werden erst nach belegter Anforderung eingeführt.

## 4. Qualitätsgate
- ID-Eindeutigkeit über Module/Submodule; Projektfremd-IDs blockieren.
- Jedes `source_block_id` existiert in geprüfter Segmentation-Revision.
- Eigentumsmenge und Scope-Trace vollständig, Konkurrierende Primary Owner blockieren.
- `excluded_scope` darf kein bestätigtes Human Requirement ausradieren.
- Quell-/Geltungsbereich jeder Plattform ist konsistent mit Onboarding + Genesis.
- Cross-cutting Requirements bekommen expliziten Guard-/Consumer-Plan, aber keine Duplikat-Hoheit.

## 5. Konfliktbeispiele
Zwei Module beanspruchen Delete-Permission als Primary Owner → `BLOCKED_DUPLICATE_OWNER`. Modul A konsumiert von B denselben Datenvertrag und bleibt Consumer → erlaubt. Ein Modul führt Mobile-Support ein, obwohl der Nutzer nur Web/Desktop bestätigte → `NEEDS_HUMAN_REVIEW` und keine automatische Plattformrevision. Ein Submodul ohne Quellblock ist `BLOCKED_MODULE_AUTHORITY`.

## 6. Review und Freeze
Ein `MODULE_PLAN_APPROVED`-Datensatz enthält Module-IDs, Genome-/Segmentation-Snapshots, Coverage-Report, Owner, Actor und Hash. Nach Approval dürfen die Module nicht in-place umbenannt/umgeowned werden; Revision erzeugen und abhängige Gates mit P03-Impact prüfen.
