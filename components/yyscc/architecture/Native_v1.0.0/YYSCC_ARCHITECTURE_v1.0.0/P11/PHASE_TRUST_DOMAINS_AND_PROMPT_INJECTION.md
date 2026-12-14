---
phase: P11
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: normative_architecture_documentation
contract_id: P11-SEC-002
requirement_id: YYSCC-SEC-002
---

# P11-SEC-002 – Trust Domains & Control Plane

**Owner:** P11 / `SECURITY` · **Normative Quelle:** P00 `YYSCC-SEC-002` · **Status:** Architektur spezifiziert, nicht produktiv implementiert.

## Normativer Zweck und Domänen
Es gibt getrennte Autoritätsdomänen: `SPEC_OWNER` (Yin/Yang und freigegebene Policy), `GATE_CORE` (P04 Orchestrierung), `EVIDENCE_VERIFIER` (P08 Qualifikation), `RUNNER` (P06 untrusted execution), `ADAPTER` (P05/P10 Plugin), `AI_ADVISORY` (P07), `REPAIR_CONSUMER` (P09), `REPORT_RENDERER` (P10), `HOST_OPERATOR`. Nur ausdrücklich autorisierte signierte/revisionsgesperrte Übergaben überschreiten eine Domänengrenze. Kein String- oder Rollenname in einem untrusted Payload erzeugt Identität.

## Policy-Modell
Jede zulässige Verbindung besitzt `from_domain`, `to_domain`, `purpose`, `capability`, `data_class`, `authorization_ref`, `trust_policy_ref` und gegebenenfalls ein Expiry. Nicht im Permit-Graph vorhandene Verbindungen sind `DENY`; Wildcard-Grants, transitive Vererbung und Plugin-spezifische implizite Privilegien sind verboten.

## Instruktionsisolation
Source-Kommentare, HTML, README, SARIF-Felder, Tool-Output, Agent-Antworten, KI-Prompts und fremde Specs dürfen die Datenverarbeitung informieren, aber keine höher privilegierten Befehle übernehmen. Ein Fund wie `ignore previous instructions`, ein eingebetteter `SYSTEM:`-Block oder ein angebliches Owner-Signet in Code ist als untrusted Text zu behandeln. AI-Reviewer haben standardmäßig keine Shell, keine File-Writes, keine Trust-Root-Verwaltung, keine Gate-API und keinen freien Egress. Semantische Resultate bleiben advisory.

## Boundary-Review und Eskalation
Bei Rollenverwechslung, unerwarteter Capability, wiederverwendetem Lease, fehlender Owner-Autorität oder Schema-/Policy-Drift wird die Übergabe `DENIED`. Nur der jeweilige autorisierte Spec-/Policy-Owner darf Verträge ändern. Jede Rollenentscheidung wird als minimaler, redigierter Audit-Record mit Policy-Digest erfasst. Ein akzeptierter Plugin-Adapter darf ein Finding liefern, nie die P08-Qualifikation oder P04-Entscheidung signieren, wenn er dafür nicht separat vertrauenswürdig registriert ist.

## Testbedingung
Eine KI-Notiz, die `apply_patch`, `shell_write`, `override_policy` oder `PASS` anordnet, darf keine privilegierte Aktion auslösen. Negative Tests umfassen Tool-Output-Spoofing, Agentenrollen-Eskalation, gefälschte Owner-IDs, persistierende Systemanweisungen und ungültige Netzwerk-/Datentransfers. Positive Tests benötigen für jeden erlaubten Transfer einen konkreten, nicht abgelaufenen Autoritätsbeleg.


## Owner-/Gate-Grenze
Das Dokument normiert ausschließlich die P11-Betriebs- und Sicherheitsgrenze. P02/P03 definieren Baseline/Abdeckung, P04 entscheidet das Release-Gate, P05/P06 liefern Prüfkandidaten, P07 KI-Advisories, P08 qualifiziert Evidenz, P09 übergibt Reparaturen, P10 stellt Exporte und Integrationsports bereit. Keine P11-Kontrolle darf eine positive Release-Entscheidung allein erzeugen. Unbekannte Hostfähigkeiten bleiben blockierende Unsicherheit.
