---
phase: P04
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: GATE_ENGINE
---

# P04 – Enforcement Handoff

## Resultat vs Enforcement
Der Checker erzeugt prüfbare Informationen, aber kein unübergehbares Deployment-Verbot gegenüber einem unkooperativen fremden Controller. `gate-decision` ist die normative Entscheidung **für** den geprüften Scope; `enforcement-handoff` ist die neutrale, serialisierte Anweisung an einen externen Integrator. P10 spezifiziert CLI-Exitcodes und CI/HTTP/IDE-Transporte; P04 definiert nur die minimalen unverwechselbaren Semantikfelder.

Für ein gültiges strict Release-PASS kann `controller_action=ALLOW` gesetzt werden, jedoch nur bei `mode=release`, `gate_profile=strict`, `eligible_for_release=true`, vollständiger Lockgleichheit und `gate_status=PASS`. Alle anderen Fälle müssen `controller_action=BLOCK` tragen. `external_enforcement_required=true` ist **immer** verpflichtend. Kein Handoff darf stillschweigend eine Plattformanbieter-Authentifizierung oder einen bestimmten CI-Provider verlangen.

Handoff referenziert den vollständigen VerificationReport, GateDecision, Source-/Policy-/Code-Snapshots, alle Blockgründe und den unveränderlichen Run. Der Controller muss bei Parsingfehlern, fehlenden Handoff-Feldern, falschen/alten Hashes, ungültigem Trust oder eigener Deaktivierung fail-closed handeln. Letzteres ist eine **Integrationsanforderung**, keine vom Checker garantierbare Tatsache.
