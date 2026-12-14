---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---


# P10 – Risks, mitigations & non-goals

## P0/P1-Risiken in einer späteren Implementierung
- **False green CI:** Exit0 eines Utility-Kommandos, ein erfolgreich gerendertes SARIF/JUnit oder eine P09-Delivery-Quittung wird als Release-Freigabe fehlinterpretiert. Maßnahme: `command_kind`, explizite P04-Gate-Validierung und Host-Revisionen.
- **Report laundering:** Adapter verändert `UNKNOWN/FAIL` oder `block_reasons`, lässt Evidenz-Refs weg oder dekoriert UI mit unzulässigen Grünsiegeln. Maßnahme: immutable source digest + `losses[]` + prüfbares Manifest.
- **Import laundering:** fremdes JSON `PASS` ohne Trust/Scope. Maßnahme: P08-Qualifikation und `NOT_QUALIFIED`-Zustände.
- **Format-based exfiltration:** Markdown-Bild/HTML-Remote-Asset/Source-URI in SARIF, XML-Entities. Maßnahme: sichere Renderer, kein Remote-Load, URI-Root, Redaction, DTD off.
- **Host policy abuse:** Remote API oder Plugin verlangt Benutzer-/Cloudlogin oder eigenmächtiges Egress. Maßnahme: opt-in Remote und Capability-Probe; offline core path muss funktionieren.
- **Repro drift:** alte Response, fehlender Trust-Revocation-Check, unvollständiges Bundle. Maßnahme: Zeit-/Digest-Bindung, Manifest-Completeness und P08 Snapshot-Verifikation.

## Non-goals (fest)
Keine Sourcecode-Implementierung, keine Compiler/AST-Erstellung, keine P04-Gate-Mutation, keine P09-Reparatur, keine P08-eigene Kryptographie, kein CI-Server, kein Cloud-Dashboard, keine verpflichtende HTTP-API, keine AI-Coding-Agenten, kein obligatorisches Plugin-Repositorium. Synthetische Fixture-Tests sind kein Ersatz für spätere reale Interoperabilitäts-, Fuzzing-, Parser- und Sicherheitsprüfungen.

## Kontrollierte offene Produktgates
Reale SARIF-/JUnit-Konformitätsläufe, sicherer HTML-Renderer, OS-Sandbox/Egress, CI-Gate-Tests, optional API-Authn/-Authz, Cryptographic P08-Verification und die formale Unabhängigkeitsprüfung gehören in die Code-/Runtime-Phase nach P12. Hier bleibt `product_runtime_tests_executed=0`.
