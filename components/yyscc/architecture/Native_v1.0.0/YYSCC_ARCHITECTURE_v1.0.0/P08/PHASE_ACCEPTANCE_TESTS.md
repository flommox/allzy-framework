# P08 – Architekturabnahmestrategie und spätere Runtime-Nachweise

## Testarten und Status
- **ARCHITECTURE MODEL TEST:** Parser-/Schema-/Querverweisprüfung von synthetischen Positiv- und Negativdaten. Die ausführbare `AUDIT/validate_p08.py` gehört ausschließlich zu diesem Paket und ist kein produktiver Checker.
- **PLANNED PRODUCT ACCEPTANCE:** Die **80 Szenarien** in `AUDIT/PLANNED_P08_TESTS.json` beschreiben je P00-Requirement vier positive und vier negative Akzeptanzvarianten; nicht an realem Conformance Checker ausgeführt.
- **FUTURE SECURITY/RUNTIME:** Echte Ed25519-/ECDSA-Testvektoren, private Schlüssel/Trust Roots, Crypto Replay, Manipulationsversuche und isolierte Testläufe dürfen erst nach Implementierung behauptet werden.

## Requirement-Familien
| ID | Positive Abnahme | Negative Abnahme |
|---|---|---|
| YYSCC-EVD-001 | vollständiger Run-/Baseline-/Scope-Lock | fremder Code-Hash oder Run |
| YYSCC-EVD-002 | authentifizierter Issuer/Role/Key und Policy | selbst gemeldeter PASS ohne Trust |
| YYSCC-EVD-003 | Byte-, Signatur-, Assertion- und Oracle-Integrität | veränderter Report/Test |
| YYSCC-EVD-004 | genehmigter Pflichtnenner bleibt unverändert | gelöschter Test/NOT_RUN |
| YYSCC-EVD-005 | Repro-Manifest ohne Secrets | versteckter Key oder unkontrollierter Runner |
| YYSCC-EVD-006 | Freshness/Revocation | abgelaufener oder widerrufener Key |
| YYSCC-EVD-007 | append-only Sequenz + unabhängiger Checkpoint | manipulierte, entfernte Events |
| YYSCC-EVD-008 | Root-/Rollen-/Schlüsselprüfung getrennt vom Hash | Hash ohne authentifizierten Issuer |
| YYSCC-EVD-009 | sensible Contents nur als geschützte Refs | öffentlicher Leak/unsicherer Locator |
| YYSCC-EVD-010 | offline komplettes Paket/Root-Snapshot prüfbar | unbekannte Revocation oder fehlende Bytes |

## Spezielle Kombinationsfälle
1. **Code-Drift:** Gültige Signatur, falscher Code-Digest. Ergebnis qualifiziert nie für den neuen Run.
2. **Self-Attestation:** Unter dem Coding-Agenten selbst kontrollierter Key wird nicht ohne unabhängige Projekttrustpolicy akzeptiert.
3. **Policy-Replay:** Alter signierter Report mit neuer, abweichender Policy bleibt ungültig.
4. **Tampered Oracle:** Testdefinition gleiche ID, Oracle anderer Digest. Coverage bleibt unvollständig.
5. **Revoked after Success:** Frisches Trustsnapshot widerruft zuvor akzeptierten Key. P04 muss Neubewertung blockierend durchführen.
6. **Sealed but Forged History:** Nur Hashkette ohne unabhängigen Checkpoint ist nicht als originärer Run bewiesen.
7. **Offline Snapshot Expired:** alte Checkpoint-Unterschrift kann historische Gültigkeit beweisen, keine aktuelle Unwiderrufenheit.
8. **Evidence Conflict:** zwei gültige gegenteilige Belege, kein automatisches Prioritäts-Raten.
9. **Repro Secret:** Token in CLI-/Logbeispiel verhindert unsicheren Export.
10. **Trusted FAIL:** Verlässlich nachgewiesener Contract-Verstoß wird qualifiziert, aber das globale Gate bleibt blockiert.

## Cross-Audit-Grenze
Der statische Test zählt ausschließlich Syntax, Querverweise, Phase-/Source-Hashes, Metadaten-/Schema-Kohärenz und synthetische Negativvektoren. Es gibt keine reale Laufzeitvalidierung gegen Nutzerquellcode und keine unabhängige externe Sicherheitszertifizierung. Diese Grenze ist bei jedem FINAL-Claim anzugeben.
