# P08 – Qualifikation, Fehlerkategorien und P04-Handoff

## Referenzalgorithmus – **normative Semantik, kein produktiver Code**
```
qualify(evidence_candidate, authoritative_lock, policy, trust_state, mandatory_inventory):
    parse_schema_and_limits(evidence_candidate) or return REJECTED(CORRUPT_INPUT)
    verify_binding_matches_lock() or return REJECTED(LOCK_MISMATCH)
    dereference_authorized_artifact_and_rehash() or return UNKNOWN(MISSING_ARTIFACT)
    verify_source_role_method_and_oracle() or return REJECTED(POLICY_MISMATCH)
    verify_signature_or_authorized_collector_channel() or return REJECTED/UNKNOWN
    verify_issuer_root_keyusage_and_policy() or return REJECTED/UNKNOWN
    check_freshness_expiry_revocation() or return REJECTED/UNKNOWN
    verify_test_inventory_and_witnesses() or return REJECTED/UNKNOWN
    bind_qualification_to_run_scope_artifact_and_policy()
    return QUALIFIED(original_claim_result, full_reasoned_provenance)
```
Ein `FAIL` mit gültigem Witness darf `QUALIFIED(FAIL)` sein. Ein `PASS` ohne ausreichende methodische Beweisdeckung darf selbst bei gültiger Signatur **nicht** zum P04-Criterion-PASS werden; P05/P06/P07 liefern Prüfmethodenstatus, P03 die Methoden-/Pflichtabdeckung, P04 das Endgate. Die P08-Schicht qualifiziert nur Trust und Beleggültigkeit.

## Fehlerkategorien
- `LOCK_MISMATCH`/`BASELINE_DRIFT`: Run, Spec/Code/Policy/Tool/Environment oder Inventory stimmt nicht.
- `ARTIFACT_TAMPERED`: tatsächlich gelesene Bytes widersprechen Hash/Signatur. `SIGNATURE_INVALID`: echte Signaturprüfung fehlgeschlagen.
- `UNTRUSTED_ISSUER`/`KEY_REVOKED`: Authentizität/Root oder aktuelle Autorität fehlt.
- `REVOCATION_UNKNOWN`/`EXPIRED`: zeitgebundene Verwendung nicht zulässig.
- `TEST_REMOVED`/`TEST_DEFINITION_CHANGED`/`ORACLE_DRIFT`: MUST-Inventar wurde manipuliert; P03/P04 blockieren Coverage.
- `MISSING_REPRO`: erforderliche Beweise oder Wiederholungsparameter fehlen.
- `CONFLICTING_EVIDENCE`: widersprüchliche qualifizierbare Ergebnisse für denselben Vertrag/Scope; keine implizite Präferenz.
- `ADVISORY_ONLY`: formale Beweismethode fehlt bei KI-/Review-Kandidaten.

## Ergebnisaggregation
`EvidenceBatch` referenziert Records, Qualifikationen, Snapshot, Run-Historie, Repro-Bundle, Inventory Seal und Detached Report. Status `QUALIFICATION_COMPLETE` ist nur zulässig, wenn alle erwarteten Records gegen autorisierte Policy qualifiziert sind und keine relevanten ungelösten Beweise bestehen; ein qualifizierter FAIL bleibt trotzdem P04-`BLOCKED`. `PARTIAL` dient Diagnostik, niemals finaler Releasefreigabe.

## Race-/Replay-Guards
Zwischen Qualification und P04 Gate darf kein TOCTOU entstehen: die konsumierte Qualifikation bindet den unveränderten atomic run lock und aktuelle Trust View Version. Bei neuen Revocations wird der konsumierte PASS invalidiert und P04 neu geprüft. Kein mehrfaches Qualifizieren alter Runnerreports unter neuer Code-Revision.
