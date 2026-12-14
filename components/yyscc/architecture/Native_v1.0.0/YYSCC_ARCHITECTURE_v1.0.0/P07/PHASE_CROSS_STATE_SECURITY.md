---
phase: P07
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: SEMANTIC_CROSS
---

# Cross-Module State, Time and Security Invariants

## Zusammensetzung
P02-Verträge und P03-Relationen definieren die zusammengesetzten Teilzustände. Globale Invarianten dürfen sich auf mehrere Module, Claims und Rollen beziehen. Cross-State-Prüfung umfasst Zustandsautomat-Komposition, erlaubte/unerlaubte Übergänge, fehlende Guards, Timeouts, Retry-/Race-Bedingungen, Fehler-/Rollbackpfade und Security-Limits. Globale Preconditions/Assumptions stehen sichtbar am Beweis.

## Beispielmodell
Modul A `session_state=LOCKED`; Modul B `token_issuer=ACTIVE`; globale Sicherheitsnorm `LOCKED -> no_token_issued`. Beide lokalen Modulprüfungen können bestehen und dennoch ein verbotenes Cross-Module-Ereignis erlauben. Ein Witness benötigt Eventfolge mit Quellenbezug, nicht bloße LLM-Vermutung. Eine modellierte Nicht-Erreichbarkeit gilt nur innerhalb des explizit geprüften State-/Threat-Modells, nicht als universeller End-to-End-Beweis.

## Sicherheitssemantik
AuthN vs AuthZ, Tenant-/Scope-Isolation, Identity-Binding, Data Classification, Confidentiality, Integrity, Permission Downgrade, Token Rotation, stale async events und Fehlerinformationen müssen als deklarierte Contracts verglichen werden. Keine erfundene Security-Policy: P07 prüft bindende Spec; allgemeine Bedrohungs- und Betriebsvorgaben gehören P11. Ein fehlender Schutzvertrag, der aus einem existierenden Muss-Invariant erforderlich folgt, ist Spec-Gap.

## Modellprüfung
Komposition (state1,state2,…) mit Transition- und Guards. Explizites State-Budget und Search-Fairnessannahmen; keine Erschöpfung des gesamten unendlichen Universums behaupten. Reachability-Fehler sind belastbare Gegenbeispiele; Erfolg nur `PROVED_WITHIN_ASSUMPTIONS`; `UNKNOWN` bei Bounds/Undecidable/Unsupported. Tests unter echten Runtime-Races gehören P06, nicht P07-Simulationsbehauptung. P08 qualifiziert die Evidence und P04 entscheidet.
