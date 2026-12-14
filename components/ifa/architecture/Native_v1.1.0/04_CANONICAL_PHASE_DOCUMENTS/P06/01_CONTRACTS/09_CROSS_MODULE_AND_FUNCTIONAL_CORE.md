---
id: ifa.p06.09
phase: P06
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05
requirement_anchors: [IFA-YYA-009, IFA-YYA-010]
language: de
---

# P06.09 — CROSS_MODULE_AND_FUNCTIONAL_CORE

**Normstatus:** Verbindlicher P06-Architekturvertrag. Keine Softwareimplementierung und kein erfolgreicher Laufzeit- oder KI-Test wird behauptet. Normative Vorphasen bleiben byteunverändert; diese Phase besitzt ausschließlich die Yin/Yang-Auftragserstellung, Eingangsprüfung, Gate-A-Abnahme, Reparatur und Übergabe an P07.

## Moduleigentum
Jeder normative Primär-Scope hat genau einen Owner aus P05. `CONSUMED / CONTEXT ONLY` darf keine eigene Business-Entscheidung erzeugen. Cross-Module Yang-Regeln nennen Provider-/Consumer-API-Verträge samt Revision und eindeutigen Handoffs. Ein Scope, der in einem zweiten Modul als neuer Primärvertrag auftaucht, verlangt Änderung des genehmigten Modulplans über P05, keine P06-Abkürzung.

## Cross-Module Checks
Globale Namen und Interface-IDs dürfen in kollidierenden Namespaces nicht doppelt vergeben sein. Typ-/Version-/Fehlerverträge von Provider und Consumer müssen kompatibel sein; jeder abweichende State-Owner, Datenschutzwiderspruch, nicht deklarierte API und zyklische Mandatory-Dependency wird als Finding mit Quellenref geführt. Partielle Lieferungen verbergen keine unprüfbaren Cross-Package-Abhängigkeiten. Cross-Module-Checks sind projektweite Aggregationspflicht, auch wenn jedes einzelne Spec-Paar formal gültig erscheint.

## Functional Core / Imperative Shell
Pure Core verarbeitet validierte Inputs und injizierte Zustände/Zeitkontexte deterministisch zu strukturierten Entscheidungen und vorgeschlagenen `Actions` ohne IO. Shell autorisiert und erledigt extern Side Effects (Datei, DB, Netzwerk, Jobs). Yang benennt Actions mit Name, Input/Output, Errors, Side-Effect-Klasse, Idempotency und Sicherheitsvoraussetzungen; Framework-Normen bleiben maßgeblich. Ein Yang, das eine Dateisystem-Operation als deterministischen Pure-Function-Aufruf beschreibt, ist strukturell fachlich fragwürdig und braucht echten Review, nicht kosmetische Umbenennung.

## Error und Security Surface
Für jedes API- und Side-Effect-Kontrakt sind AuthZ/AuthN-, Guard-/Deny-, Retry-/Idempotency-, Fail-Closed-, Privacy-, Compensation- und Observability-Fragen entsprechend Scope zu adressieren. Die Prüfanwendung führt keine Actions, Datenbanktransaktionen oder Tests aus. Ein Pflichtrisiko ohne negativen Testvertrag verhindert die freigabefähige technische Spezifikation.

## Kein falscher Gate-Transfer
Gate A ist Dokument-/Spezifikationsprüfung. Ein bestandener Yang-Vertrag beweist weder, dass Code existiert, noch dass Build-, Security- oder Integrationstests ausgeführt wurden. P07 und P09 übernehmen nur freigegebene, frische Contract-Referenzen.

## Delegation und transitive Contracts
Ein konsumierter API-/Action-Vertrag wird mit Publisher-ID, Vertragsrevision, Consumervariante und benötigten Rechten referenziert. Fehlende Upstream-Bytes bleiben `BLOCKED_DEPENDENCY_UNAVAILABLE`, nicht „vermutlich kompatibel“. Mehrere Yang-Spezifikationen können dieselbe pure Entscheidung konsumieren, ohne sie erneut als Primary Scope zu besitzen. Die P06-CrossModule-Matrix muss solche Beziehungen erhalten, damit P07 später den passenden *Supporting Context* der Work Unit materialisieren kann, ohne Ownership oder die Implementierungsreihenfolge umzuschreiben.
