---
phase: P09
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
owner_scope: REPAIR
normative_scope: normative_handoff_delivery
---

# P09 – agentenneutraler Transport, Receipts und Zustandsbindung

## 1. Kein verpflichtender Agenten-/Cloudtransport

Normative P09-Nachrichten können in JSON-Dateien, `stdout` oder einen vom Host autorisierten Stream geschrieben werden. REST, MCP, gRPC, IDE-/CI-/Agent-Adapter sind **optionale** P10-/Consumer-Transportprofile. P09 definiert das Portverhalten und die transportneutralen Receipts; keine OAuth-Registrierung, Cloud-Datenbank oder spezielle Agentenidentität ist Core-Pflicht.

## 2. Receipt-Vertrag

`DeliveryReceipt` enthält `handoff_id`, `payload_digest`, `recipient_role`, `transport_kind`, `delivery_status`, `attempt_id`, `occurred_at`, optionale `response_ref` und `error_code`. Ein Receipt bescheinigt ausschließlich den Status der Übergabe, nicht die Umsetzung. Ein `ACKNOWLEDGED` darf ausschließlich auf einer echten, zum Originaldigest passenden Empfängerbestätigung basieren. Ein bloßes lokales File-Writing entspricht `EXPORTED`, nicht `ACKNOWLEDGED`.

## 3. Retry-Semantik

Übertragung kann at-least-once erfolgen. `idempotency_key`, Payload-Digest, `handoff_id` und Empfängerrolle verhindern unkontrollierte Doppelauslieferung; Consumer muss mit Duplikaten rechnen. Der Checker soll dieselbe immutable Nachricht erneut senden können, ohne neue Contract-/Code-Fakten zu behaupten. Nach einem echten inhaltlichen Update neue ID und `supersedes`.

## 4. Antwort vom externen Agenten

`AgentResponse` meldet lediglich `ACCEPTED`, `DECLINED`, `CHANGE_PROPOSED`, `CHANGE_SUBMITTED`, `NEEDS_CLARIFICATION`, `FAILED` oder `NO_ACTION`, verknüpft mit `handoff_id`, Code-/Patch-Ref und Revision soweit vorhanden. Die neue Revision wird vor dem Recheck atomar eingesammelt und geprüft; ein bloßes „fertig“ führt zu **keinem** neuen gültigen PASS.

## 5. Fehlerfälle

Transportablehnung, fehlende Berechtigung, inkonsistente Role, Payload-Hash-Abweichung, Scheitern des Redaction-Gates oder nicht gemeldete Netzunterbrechung führen zu `DELIVERY_FAILED/UNKNOWN`, niemals zu fingiertem `ACKNOWLEDGED`. Fehler werden am gleichen Handoff referenziert, ursprüngliche Bytes bleiben unverändert. Die Authentisierung gegen Empfänger und Rate-/Backoff-Policies bleiben P10/P11-Realisierungspflichten.
