# P05 – Adapter And Capabilities


## P00-Adapteridentität, P05-Capability-Projektion
P00 `adapter-descriptor` ist weiterhin die **primäre** öffentliche Adapterbeschreibung (`kind=static_verifier`). P05 `analyzer-capability` ist ein *zusätzliches*, verknüpftes Capability-Attest und ersetzt das P00-Schema nicht. P03 `capability-map` bleibt Quelle für verpflichtende Prüfmethoden. Abgleichschlüssel: `(adapter_id, adapter_version, capability_id, source_language, language_version, grammar_revision, build_profile_digest, schema_version, required_verification_id, scope_id)`. Keine freien Aliasannahmen.

## Capability-Matching
1. Gleiche validierte P00 Adapter-ID/-Revision und P05 statische Capability; `static_verifier` nötig.
2. Schema-/API-Verträge kompatibel; keine stille Major-Version-Aufwertung.
3. Sprache, Dialekt, Standard, Parser-/Compiler-Modus und Build-Konfiguration von Snapshot exakt im declared support envelope.
4. Capability (`ast`, `types`, `schema_parity`, `api_surface`, `cfg`, `dataflow`, `state`, `pattern`, `source_location`) + passende Verifierklasse vorhanden.
5. `proof_ceiling` erklärt, welche formalen Claims unter welcher Domänenabdeckung möglich sind, nicht dass der Adapter automatisch zuverlässig ist.
6. Trust-Status separat von Capability: P03 kann `AVAILABLE_VERIFIED` verlangen; P08 prüft Evidenzsignaturen/Freshness.
7. Nicht unterstützter Fall `UNSUPPORTED` → P04 `UNKNOWN` und Blocker `UNSUPPORTED_CAPABILITY`; Analyzercrash `EXECUTION_ERROR` → `ERROR/RUNTIME_ERROR`.

## Bindung und Laufvorbereitung
Input ist unveränderlicher Snapshot aus P02/P03/P04. P05 analysiert nicht mutierend; keine Datei- oder Spec-Änderungen. Alle notwendigen Parser-/Resolver-Abhängigkeiten müssen entweder vorhanden oder als fehlend ausgewiesen werden. Netz-Zugriffe sind nur nach expliziter Policy und Ausführungsautorisierung zulässig; OFFLINE ohne Netzwerk bleibt ein gültiges Basisszenario für unterstützte lokale Prüfungen. Kein automatisches Ausführen oder Importieren nicht vertrauenswürdiger Projektdateien durch den Core. P11 präzisiert Isolation, P06 Ausführung.

## Fallback-/Kombinationsregeln
Mehrere Parser dürfen innerhalb verschiedener unterstützter Teilumfänge Ergebnisse liefern. Für einen verbindlichen Prüfvertrag zählen ihre ausdrücklich nachgewiesenen Deckungsbereiche; Widersprüche sind kein Mehrheitsvotum. Kein Fallback von nicht unterstütztem AST zu Grep-PASS. Kein unerklärter Merge unterschiedlich kompilierten Source-Snapshots. Auditmetadaten müssen `analyzer_id`, Version, Regelsatz-Digest, Transformationskette, `capability_id` und Capability-Scope enthalten.
