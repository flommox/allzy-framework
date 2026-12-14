# P07 Governance 02 — Gate B ausführbare Prüfkriterien

### B-01 — Upstream approved current
**Prüfbedingung:** P05 Plan current + P06 Gate A current with authorized approval. **Anker:** `IFA-DOC-004`. **Negativ:** fehlende, stale oder semantisch widersprüchliche Evidenz liefert niemals unbelegtes PASS. Die vollständige Autorität liegt im verknüpften Originalvertrag; IDs, Hashes und quellgebundene Pflichtinhalte sind nachzuweisen.

### B-02 — Safe complete return
**Prüfbedingung:** Three logical files with safe transport and immutable hashes. **Anker:** `IFA-DOC-001`. **Negativ:** fehlende, stale oder semantisch widersprüchliche Evidenz liefert niemals unbelegtes PASS. Die vollständige Autorität liegt im verknüpften Originalvertrag; IDs, Hashes und quellgebundene Pflichtinhalte sind nachzuweisen.

### B-03 — Identity and work units
**Prüfbedingung:** Exact package and work-unit membership and frozen plan. **Anker:** `IFA-DOC-005`. **Negativ:** fehlende, stale oder semantisch widersprüchliche Evidenz liefert niemals unbelegtes PASS. Die vollständige Autorität liegt im verknüpften Originalvertrag; IDs, Hashes und quellgebundene Pflichtinhalte sind nachzuweisen.

### B-04 — AGENTS structure
**Prüfbedingung:** Frozen boundaries, prerequisite graph, single-unit rule. **Anker:** `IFA-DOC-005`. **Negativ:** fehlende, stale oder semantisch widersprüchliche Evidenz liefert niemals unbelegtes PASS. Die vollständige Autorität liegt im verknüpften Originalvertrag; IDs, Hashes und quellgebundene Pflichtinhalte sind nachzuweisen.

### B-05 — CONTEXT completeness
**Prüfbedingung:** All mandatory source slices actually available and scoped. **Anker:** `IFA-DOC-006`. **Negativ:** fehlende, stale oder semantisch widersprüchliche Evidenz liefert niemals unbelegtes PASS. Die vollständige Autorität liegt im verknüpften Originalvertrag; IDs, Hashes und quellgebundene Pflichtinhalte sind nachzuweisen.

### B-06 — ACCEPTANCE coverage
**Prüfbedingung:** All completion signals and required tests source-bound. **Anker:** `IFA-DOC-007`. **Negativ:** fehlende, stale oder semantisch widersprüchliche Evidenz liefert niemals unbelegtes PASS. Die vollständige Autorität liegt im verknüpften Originalvertrag; IDs, Hashes und quellgebundene Pflichtinhalte sind nachzuweisen.

### B-07 — Cross-document consistency
**Prüfbedingung:** Same identity, units, ownership, deps, evidence. **Anker:** `IFA-DOC-011`. **Negativ:** fehlende, stale oder semantisch widersprüchliche Evidenz liefert niemals unbelegtes PASS. Die vollständige Autorität liegt im verknüpften Originalvertrag; IDs, Hashes und quellgebundene Pflichtinhalte sind nachzuweisen.

### B-08 — Model-neutral canonical docs
**Prüfbedingung:** Only prompt overlays vary, never normative docs. **Anker:** `IFA-DOC-009`. **Negativ:** fehlende, stale oder semantisch widersprüchliche Evidenz liefert niemals unbelegtes PASS. Die vollständige Autorität liegt im verknüpften Originalvertrag; IDs, Hashes und quellgebundene Pflichtinhalte sind nachzuweisen.

### B-09 — Semantic review
**Prüfbedingung:** Meaning ambiguity / origin not waived. **Anker:** `IFA-DOC-011`. **Negativ:** fehlende, stale oder semantisch widersprüchliche Evidenz liefert niemals unbelegtes PASS. Die vollständige Autorität liegt im verknüpften Originalvertrag; IDs, Hashes und quellgebundene Pflichtinhalte sind nachzuweisen.

### B-10 — Source and revision freshness
**Prüfbedingung:** No stale input, Plan and Spec SHA binding current. **Anker:** `IFA-DOC-012`. **Negativ:** fehlende, stale oder semantisch widersprüchliche Evidenz liefert niemals unbelegtes PASS. Die vollständige Autorität liegt im verknüpften Originalvertrag; IDs, Hashes und quellgebundene Pflichtinhalte sind nachzuweisen.

### B-11 — Evidence completeness
**Prüfbedingung:** No NOT_RUN or unverified mandatory PASS. **Anker:** `IFA-DOC-011`. **Negativ:** fehlende, stale oder semantisch widersprüchliche Evidenz liefert niemals unbelegtes PASS. Die vollständige Autorität liegt im verknüpften Originalvertrag; IDs, Hashes und quellgebundene Pflichtinhalte sind nachzuweisen.

### B-12 — Authorized approval
**Prüfbedingung:** Fresh Report and actor review bound to same docs/sources. **Anker:** `IFA-DOC-011`. **Negativ:** fehlende, stale oder semantisch widersprüchliche Evidenz liefert niemals unbelegtes PASS. Die vollständige Autorität liegt im verknüpften Originalvertrag; IDs, Hashes und quellgebundene Pflichtinhalte sind nachzuweisen.

## Entscheidungsordnung
Zuerst P03/P05/P06 Input- und Rechte-Gate, danach sicherer Return-Parser, danach strukturierte Doc/Coverage-Checks, zuletzt semantische Review und ausdrückliche Approval. Check-Reihenfolge darf keine irreversible Seitenwirkung auslösen. Report enthält alle Check-IDs B-01..B-12 genau einmal und verweist auf Source-Hashes.

PASS ist kein einzelner grüner Check; Pass-Report plus Approval ist ein autoritatives Docs-Gate. Ein blockierter oder nicht ausgeführter Pflichtcheck stoppt Freigabe. Die Ziel-App soll diese Kriterien implementieren, sie sind noch keine erfolgreiche P07-Runtime-Prüfung.
