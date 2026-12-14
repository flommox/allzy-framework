---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---


# P10 – Generic CI/CD & Exit Codes (YYSCC-INT-006)

## Contract P10-INT-006
CI/CD ist ausschließlich ein **externer Consumer**. Kein GitHub Actions, GitLab CI, Jenkins, Buildkite, CircleCI oder anderer Anbieter wird normativ vorausgesetzt. Die Schnittstelle besteht aus einer lokalen Prozessausführung oder einem neutralen API/Datei-Handshake und einem P04-GateDecision mit geprüfter P08-Evidenz.

### Gate consumption algorithm (specification)
1. Pipeline fixiert Revisionen von Source/Spec/Policy/Tooling und erzeugt einen P00 `VerificationRequest` mit `mode=release`.
2. `yyscc verify` wird mit einem absichtlich isolierten Workspace und dem gültigen P04-Policy-Kontext aufgerufen.
3. Consumer validiert die maschinenlesbare `cli-result`-Ausgabe, `command_kind=VERIFY_RELEASE`, `gate_status=PASS`, `exit_code=0`, die referenzierte P04-Entscheidung, Manifest-Digest und den CI-eigenen Build-/Commit-Digest; Abweichung → **BLOCK**.
4. Bei Exitcode ≠0, fehlender Datei, ungültiger JSON-Ausgabe, Timeout, unbekannter CLI-Version, unverifizierter Evidence, verändertem Source-Snapshot oder invalidiertem P08-Trust → **BLOCK**. Ein UI-
Grünstatus des CI-Anbieters oder eine zurückgelieferte Transportquittung ersetzt dieses Gate nicht.
5. Der CI-Consumer erzwingt Merge-/Release-Blocking selbst. Der Checker dokumentiert einen nicht kontrollierbaren oder ausgeschalteten Consumer als Integrationsrisiko und kann keine Plattformmacht vortäuschen.
6. Bei der Wiederverwendung alter Reports müssen P08-Revalidierung, P04-Baseline- und Inventory-Closure erneuert werden; bloße Exit-0-Logs genügen nicht.

### Exit & Failure Semantics
- Release `verify`: `0` = `PASS`; `1` = Contract-/Coverage-/Spec-Block; `2` = Policy-/Schema-/Trust-/Preflight-Block; `3` = Runner-/Timeout-/Cancel-Block; `4` = CLI-Usage-Fehler. Andere Exitcodes und Signale sind **immer** Blocker.
- Utility-Verben tragen `command_kind=UTILITY`, `gate_status=NOT_EVALUATED`. Utility-Exit0 ist Bedienungserfolg, kein Release-Pass. Diese Auslegung der P00-Spannung ist im Cross-Audit offengelegt.
- `ci-verdict` ist eine read-only Projektion auf eine authentifizierte P04-GateDecision, kein weiterer Reducer: `eligible_for_release=true` nur wenn gültiger P04-Release-PASS, Binding-Closure, qualifizierte Evidence, identische Host-Revision und kein offener Blocker.

### Negative cases
`report`-Utility Exit0 als Branch-Erfolg, `diagnostic`-0 als Release-PASS, fehlender CI-Commit-Abgleich, stale Evidence, externe Runner-Exception in grüne Pipeline verschluckt, `allow_failure: true` ohne sichtbares Integrationsrisiko, unqualifizierter `PASS`-JSON-String.
