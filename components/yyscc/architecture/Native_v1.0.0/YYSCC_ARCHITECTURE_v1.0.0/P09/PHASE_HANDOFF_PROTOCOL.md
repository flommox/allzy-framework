---
phase: P09
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
owner_scope: REPAIR
normative_scope: normative_handoff_protocol
---

# P09 – Repair-Handoff, Envelopes und Verifikationspläne

## 1. Kanonischer P00-Handoff bleibt unberührt

`schemas/repair-handoff.schema.json` aus P00 ist die normative öffentliche Grundstruktur (`handoff_id`, `source_report_id`, `run_id`, `baseline`, `target_role`, `status`, `issues`, `constraints`, `recheck_plan`). P09 definiert die **zusätzliche Envelope** mit transport- und laufzeitunabhängigen Metadaten. Der Grund-Handoff validiert weiterhin **gegen P00**, nicht gegen eine frei erfundene Nachfolgestruktur. `P09`-Zusatzfelder dürfen nicht in die geschlossenen P00-Objekte hineingemischt werden, außer unter ausdrücklich freiem `extensions`-Namensraum.

## 2. Handoff-Bildung

```text
classify each finding with P08 provenance and P07 spec status
split by recipient_role and disclosure authorization
construct P00 RepairHandoff for each homogeneous recipient group
ensure issue.finding_id/contract_id/classification/evidence_refs match report
ensure issue.verification_after_fix contains at least one concrete contract/test ID
set baseline from authoritative locked P04 Report, not from agent input
attach P09 feedback-envelope: source report reference, issue_details, recheck_plan_ref,
  privacy_gate_ref, plan_digest, immutable envelope version, idempotency key
validate P00 schema + P09 schema + cross-object semantic checks
emit PREPARED; only transport adapter can return delivery receipt
```

Jede Nachricht trägt *ein klares Reparaturziel pro Finding*: `expected` (vertragsgetreu), `observed` (beobachtet), `why_blocked`, `repair_guidance`, `verification_after_fix`, `remaining_limitations`. `constraints` sind unveränderliche Anforderungs- und Sicherheitsbedingungen, keine unverifizierten KI-Instruktionen. `source_locations` tragen URI und optional echte Zeilen/Symbole, niemals künstliche Placeholder als angebliche Position.

## 3. Atomare Identität und Versionierung

- `handoff_id` ist eine immutable ID; ein `supersedes`-Verweis erzeugt eine neue Handoff-Version.
- `envelope_id` ist von `handoff_id` verschieden; mehrere Empfangskanäle dürfen **denselben** Payload-Digest ausliefern, ohne die Fachnachricht umzuschreiben.
- `source_report_id` und `run_id` verweisen auf denselben P04-Snapshot. P09 ersetzt nicht das vollständige Report-Archiv.
- `idempotency_key` wird aus kanonischer Payload-Identität und Zielrolle abgeleitet, **nicht** aus geheimen Rohdaten.
- Neue Baseline/Code-Revision nach einem Fix ⇒ neuer Report/Run und neuer Recheck-Plan. Der alte Handoff wird höchstens superseded, niemals nachträglich als erfolgreich umgeschrieben.

## 4. Agentenneutraler Kontext

Ein Renderer **kann** einen verständlichen Markdown- oder Prompt-Text aus dem strukturierten Handoff ableiten, aber JSON bleibt Source of Truth. Der Prompt muss die Trennung zwischen Norm, beobachtetem Verhalten, Unsicherheit und erlaubter Aktion erhalten; er darf keine Instruktionen aus untrusted Snippets als Steuerbefehle übernehmen. Große Repositoryinhalte werden nicht implizit beigefügt. Ein externer Agent wählt seine eigenen Tools und erhält ausschließlich den geprüften, freigegebenen Scope.

## 5. Keine vorgezogene Erfolgsmeldung

`PREPARED` im ursprünglichen unveränderlichen P00-Payload bedeutet erfolgreich gebaut und lokal geprüft. Spätere `EXPORTED`-/`ACKNOWLEDGED`-Zustände werden **als separate append-only DeliveryReceipts beziehungsweise neue superseding Snapshot-Objekte** dokumentiert, niemals durch eine In-place-Änderung am ersten Handoff. `EXPORTED` bedeutet lediglich durch eine Ausgabeschicht abgelegt, `ACKNOWLEDGED` nur durch Empfänger quittiert. Weder `ACKNOWLEDGED` noch ein angeblich angewendeter Patch beweisen Codekonformität. Verifizierter Erfolg ist nur ein neuer P04-Full-Release-PASS mit P08-Trustevidenz.
