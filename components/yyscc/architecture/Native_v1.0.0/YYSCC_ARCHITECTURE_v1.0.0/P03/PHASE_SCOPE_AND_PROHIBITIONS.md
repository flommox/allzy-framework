---
phase: P03
status: ARCHITECTURE_FINAL_FROZEN
version: 1.0.0
owner_scope: Traceability & Coverage Engine
artifact_type: architecture_documentation
---

# P03 – Unreferenzierter Code, Scope und negative Verträge


## 1. Discovery als eigener Index
Ein `CodeSnapshotInventory` umfasst verifizierte Arbeitsbereichsdateien, erzeugte Artefakte, Build/Binary-/ABI-Schnittstellen und ggf. gesetzte Exclusions. Diese Menge entsteht vor und unabhängig von `implemented_by`-Links. Alle Ignore-/Vendor-/Generated-Ausnahmen müssen durch eingefrorene Scope-Policy erlaubt sein. Parser dürfen nicht durch Pfad-Traversal, Symlink-Loop oder untrusted Source-Link fremde Daten lesen; das konkrete Sicherheitsprofil gehört P11.

## 2. Vier Klassen
- `REFERENCED`: Code ist einem gültigen Contract/Scope zugeordnet. Das allein beweist Konformität nicht.
- `EXPECTED_EXTENSION`: Code liegt innerhalb explizit erlaubter Extension-/Hilfscode-Grenzen; Warnung/Begründung statt pauschalem FAIL.
- `PENDING_REVIEW`: kein beweisbarer Contract/Extension; kann eine unzulässige Featureausweitung sein, ist aber noch nicht belegt. Strikte Closed-World-Policy kann bis Review blockieren, ohne bereits `FAIL` zu behaupten.
- `PROHIBITED_FEATURE`: eine konkrete MUST_NOT-/No-Go-Regel wurde mit qualifizierbarer Evidenz verletzt; Contract-FAIL erst nach P05–P08-Validierung.

## 3. Nicht jede Codezeile verlangt einen Contract
Hilfscode wie Imports, Testfixtures, generierte Clients und Logging können legal sein, obwohl nicht jede Zeile einer Einzelanforderung entspricht. Das Verhältnis `unreferenced lines / total lines` ist kein korrektes Feature-Nachweiskriterium. P03 registriert Artefakt-Scope, klassifiziert und delegiert die fachliche Entdeckung. Offene Erweiterungen dürfen keine bestehenden Verbote oder Sicherheitsanforderungen außer Kraft setzen.

## 4. Verbotsprüfung
`MUST_NOT` und negative Contract-Facets werden als echte Criteria im R-Inventar geführt. Ein Verbot ohne verifizierbares Negativorakel erzeugt `SPEC_GAP`, nicht `PASS`. Das Finden eines verdächtigen Symbols ist kein definitiver Nachweis des verbotenen Laufzeitverhaltens. So kann `forbids` eine Kandidatenreferenz liefern, die P05/P06/P07 mit einer spezifischen Methode und P08-Trust prüft.

## 5. Offene Punkte und Repair
Unbekannte Features werden als nachweisgebundene Findings an P09 übergeben, z. B. `location`, `scope_id`, `norm_candidate`, `policy_reason`, `confidence/verification_state`, `requires_owner_decision`. Der Checker darf die Spec nicht aus dem gefundenen Code erweitern. Eine freigegebene Erweiterung erfordert neuen P02-Baseline-Lock und danach neue P03-Coverage.
