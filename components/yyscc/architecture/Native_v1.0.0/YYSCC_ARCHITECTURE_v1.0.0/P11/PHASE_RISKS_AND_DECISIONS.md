# P11 – Risk Register, Architecture Decisions und Nichtziele

## Entscheidungen
- `DEC-P11-01`: Sicherheitsfähigkeiten sind Host-Probes, nicht Flags. Tradeoff: In Virtual-/Shared-Umgebungen werden manche Runs bewusst blockiert; Sicherheitsgarantien werden nicht erfunden.
- `DEC-P11-02`: Offline-/headless-first ohne Cloudzwang. Tradeoff: automatische aktuelle Supply-Chain-Advisories können offline fehlen; Datenalter anzeigen.
- `DEC-P11-03`: Untrusted Testcode nur in separatem Runner; stärkere VM-Isolation optional. Tradeoff: Host-Beschränkungen variieren; immer Test-/Capability-Matrix nötig.
- `DEC-P11-04`: Input-Parser streamt mit kumulativen Budgets und Root-Handles. Tradeoff: manche große Archive werden abgelehnt; explizite authorisierte Budgetänderung erfordert neuen Policy-Digest.
- `DEC-P11-05`: P08 qualification bleibt eigener Vertrauensnachweis, P11 bindet nur Security Preconditions. Tradeoff: zusätzlicher Auditaufwand statt Fake-PASS.
- `DEC-P11-06`: Datenminimierung und sichere Retention sind Owner Policies, nicht universal festgelegte Frist. Tradeoff: weniger Reproduzierbarkeit nach Löschung; beim Replay klar als Limitierung ausweisen.
- `DEC-P11-07`: Keine Source-/Spec-Writes im Core. Tradeoff: Reparatur erfordert externen Agent und danach vollständigen Check.
- `DEC-P11-08`: Run-Resume replays terminale Entscheidungen idempotent statt neu auszustellen. Tradeoff: authoritative commit-store muss bei unklarer Persistenz zuerst untersucht werden.

## Offene Betriebsrisiken
Hostile Kernel/Admin, unvollständiges OS-Sandboxing, parser zero-days, CPU side channels, unvollständige PII-Erkennung, signierte bösartige Plugins, Cross-Platform-Filesystem-Semantik, stale offline Trust-Data, unerwartete third-party CI-Konfiguration, nachträgliche externe Löschungen, Hardware-/Storage-Failure und nichtdeterministische Integrationstests. Diese verbleibenden Risiken sind als `RESIDUAL` zu benennen; sie dürfen nicht mit `0 bugs` oder `100% secure` vertauscht werden.

## Nichtziele
Keine produktive Sandbox/VM/Container-Runtime; kein neuer Credential Vault, Trust-Provider, Cloud-Account oder Billing; kein Autopatch und keine Spec-Veränderung; kein neues Produktportfolio; keine freiwillige Außennetznutzung; keine automatische rechtliche Zertifizierung. Nur Architektur, Schemas, synthetische Beispiele und lokal ausführbarer **Architekturvalidator**.
