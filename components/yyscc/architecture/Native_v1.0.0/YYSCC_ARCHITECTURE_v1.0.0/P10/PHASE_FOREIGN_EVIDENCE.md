---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---


# P10 – Import of foreign evidence (YYSCC-INT-010)

## Contract P10-INT-010
Externe Testreports (SARIF, JUnit XML, JSON, Signatur-/Attestation-Artefakte) sind **nicht automatisch qualifizierte Evidence**. P10 übernimmt ausschließlich Parsing, Provenienz- und Kompatibilitätsprüfung und leitet normativ an P08-Qualifikation weiter. Kein fremder `PASS` wird direkt als P04-Kriterium akzeptiert.

### Import pipeline
1. **Ingest** nur explizit ausgewählte, begrenzte Bytes (kein globbender Root-Scan, kein automatischer Internetabruf).
2. **Parse** mit fest zugeordneter Format-/Major-Version, deaktivierten XML-Entities, Duplicate-Key-Reject für JSON, URI-/Size-/Depth-Grenzen; unknown fields werden nicht blind trusted.
3. **Bind** an nachgewiesene `run_id`, `spec_digest`, `code_digest`, `policy_digest`, `tool_digest`, `environment_digest` und vollständige Source-Inventar-/Testszenario-Refs. Ungebundenes Format bleibt `UNBOUND`, niemals PASS-fähig.
4. **Provenance**: Quellissuer, Artifact-Digest, Toolchain/Runner, Ursprungskanal, Attestation-/TrustPolicy-Ref, Signing-/Revocation-Zustand und Zeitfenster; fehlende Angaben ⇒ `INSUFFICIENT_PROVENANCE`.
5. **Qualify** über P08-EvidenceVerifier einschließlich Key-Trust, Freshness, Repro, Revocation, Claim-Scope, qualifiziertem Testinventory; P10 speichert **nur den resultierenden Ref** und den nachvollziehbaren Importstatus.
6. **Aggregate** nur qualifizierte und baseline-kompatible Evidence in die normative P04-Entscheidungslogik; Import erfolgreicher Parser-Bytes ist nicht gleich Verifikation.

### Import states
`RECEIVED → PARSED → BOUND → QUALIFICATION_PENDING → QUALIFIED | REJECTED | UNKNOWN`. Ein `QUALIFIED`-Beleg darf einen echten `FAIL` stützen; `QUALIFIED` ist kein Gate-Status. `REVOKED`, `STALE`, `AMBIGUOUS`, `UNSUPPORTED_FORMAT`, `BASELINE_MISMATCH`, `UNTRUSTED_ISSUER` sind Block- und Quarantänegründe.

### Forensische Korrektheit
Originalbytes unverändert erhalten oder content-addressed referenzieren; sanitizte Anzeige getrennt speichern. Import darf Belege nicht „verbessern“, Tests erfinden, fehlende Assertions aus Prozess-Exitcodes ableiten oder P08-Trust-Root eigenmächtig erweitern.

### Negative cases
SARIF mit `level:none` als Evidence-PASS, fremder JUnit 100%-Grünstatus, unterschiedliche Source-Digests, gefälschter Signer, abgelaufene Revocation, unbekannte Formatversion, XML-XXE, unverifizierter Report aus untrusted Agentenantwort.
