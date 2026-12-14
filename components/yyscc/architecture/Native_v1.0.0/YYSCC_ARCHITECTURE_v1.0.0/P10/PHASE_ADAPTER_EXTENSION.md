---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---


# P10 – Capability Registry & Plugin Extension Interfaces (YYSCC-INT-007)

## Contract P10-INT-007
Adapter ergänzen **austauschbare Implementierungsmechanismen**, keine neue normative Wahrheit. Das P00 `adapter-descriptor.schema.json` ist unverändert bindend und wird durch P10 `adapter-probe` und `adapter-selection` erweitert. Adapter-Typen: `specification_reader`, `source_snapshot_reader`, `static_analyzer`, `runtime_runner`, `semantic_reviewer`, `evidence_verifier`, `report_renderer`, `handoff_transport`, `run_store`, optional `ci_adapter`. Fachliche P05-/P06-/P07-/P08-Kompatibilitäten werden von ihren jeweiligen Owner-Schemas bestimmt.

### Discovery / Registration / Probe
1. Ein Host installiert oder autorisiert den Adapter **außerhalb des Checker-Core**. Registry liest ein versioniertes, lokal verfügbares Descriptor-Manifest, ohne beim bloßen Lesen fremden Code auszuführen.
2. Descriptor-Validierung: ID eindeutig, SemVer gültig, Typ, Capabilities, unterstützte Sprachen/Formate, Ausführungsmodus, side_effects, Netzwerkbedarf, Isolation, Timeout, Schema-Support.
3. Capability Probe läuft im begrenzten Host-Kontext; tatsächliche verfügbare Capabilities müssen die behaupteten Fähigkeiten einschränken können. `UNAVAILABLE`, `INCOMPATIBLE`, `TRUST_UNQUALIFIED`, `PROBE_FAILED` ⇒ nicht auswahlfähig für verpflichtende Claims.
4. Die Auswahl erfolgt deterministisch: erfüllte Capabilities → Trust-/Isolation-/Privacy-/Policy-Check → versionskompatible Candidate → explizite Policy-Priorität → stabile Adapter-ID als Tie-Breaker. LLM-Präferenz und Marketing-Ranking sind keine Norm.
5. Wird kein kompatibler Adapter gefunden, generiert die Engine eine explizite Capability-Lücke für P03/P04 (`UNKNOWN/BLOCKED`) und nennt Alternativen nur als Advice, nicht als erfolgreiche Prüfung.

### Lifecycle / Trust / Scope
- `adapter_id` + `adapter_version` + manifest digest + signature/trust decision werden pro Run festgehalten; dynamischer Austausch invalidiert betroffene Evidence.
- Unbekannte Sprache kann keine angebliche AST-Verifikation produzieren. Ein opt-in Remote-Adapter muss ein eigenes Data-Egress-/Consent-Profil vorweisen; Netzwerk standardmäßig aus.
- Plugins erhalten nur minimale ausdrücklich deklarierte Ressourcenrechte. Host entscheidet über Installation, Updates, Remove, Credentials, Secrets, Filesystem- und Prozessrechte; P11 analysiert die Bedrohungslage.
- Quellcode und Kommentare im Adapter-Ausgang bleiben untrusted und können keine Policies oder Verifikationsauthorität anheben. Äquivalente Adapter müssen interoperabel sein, aber nicht gleiche Resultate behaupten; Unterschiede sind Evidence-Diff.

### Negative cases
Provider-Hardcode, fehlende Capability als `PASS`, Probe ohne Isolation, heimliches Netz, unbekannte Adapter-Version, gleiche ID mit unterschiedlichem Digest, Trust via lokalem Pfadnamen, Adapter-Update ohne Invalidierung.
