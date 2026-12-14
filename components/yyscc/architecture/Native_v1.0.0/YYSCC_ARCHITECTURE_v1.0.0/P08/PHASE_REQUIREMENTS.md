# P08 – vollständiges Pflichtregister (P00-verankert)
Die zehn MUST-IDs sind direkt aus der eingefrorenen P00 übernommen; keine weiteren impliziten MUSTs und kein neues Produktfeature werden erfunden. Jede ID besitzt exakt einen normativen Abschnitt, acht geplante Tests und den unveränderlichen P00-Testanker.


## YYSCC-EVD-001 / P08-EVD-001
**Norm (MUST):** Belegmanifeste revisions- und artefaktgebunden

**Akzeptanz:** Spec/Code/Policy/Tool/Environment-Hashes in Evidence

**Negativfall:** Evidence ohne Scopebezug

**Ursprung:** P00 `registries/requirements.json`, Testanker `TEST-YYSCC-EVD-001`. Testfälle `TEST-P08-001-P01..P04` und `TEST-P08-001-N01..N04`. Owner: nur P08; Produktimplementierung ausstehend.

## YYSCC-EVD-002 / P08-EVD-002
**Norm (MUST):** Evidence-Provenienz und Vertrauen explizit

**Akzeptanz:** Issuer/Attestation/Verifikationstatus vorhanden

**Negativfall:** Selbstberichteter PASS ohne Trust

**Ursprung:** P00 `registries/requirements.json`, Testanker `TEST-YYSCC-EVD-002`. Testfälle `TEST-P08-002-P01..P04` und `TEST-P08-002-N01..N04`. Owner: nur P08; Produktimplementierung ausstehend.

## YYSCC-EVD-003 / P08-EVD-003
**Norm (MUST):** Manipulierte Tests/Ergebnisse erkennen

**Akzeptanz:** Hash/Signer und Änderungshistorie valide

**Negativfall:** Runnerreport nachträglich editiert

**Ursprung:** P00 `registries/requirements.json`, Testanker `TEST-YYSCC-EVD-003`. Testfälle `TEST-P08-003-P01..P04` und `TEST-P08-003-N01..N04`. Owner: nur P08; Produktimplementierung ausstehend.

## YYSCC-EVD-004 / P08-EVD-004
**Norm (MUST):** Entfernte Pflichtprüfungen als Scope-Drift erkennen

**Akzeptanz:** Requirement- und Test-Diff in Gate-Aggregation

**Negativfall:** Test gelöscht und Coverage steigt

**Ursprung:** P00 `registries/requirements.json`, Testanker `TEST-YYSCC-EVD-004`. Testfälle `TEST-P08-004-P01..P04` und `TEST-P08-004-N01..N04`. Owner: nur P08; Produktimplementierung ausstehend.

## YYSCC-EVD-005 / P08-EVD-005
**Norm (MUST):** Reproducibility Bundle ohne Geheimnisse

**Akzeptanz:** Lock/Manifest/Commands/Inputs soweit datenschutzkonform

**Negativfall:** Reproduktion erfordert unbekannten API-Key

**Ursprung:** P00 `registries/requirements.json`, Testanker `TEST-YYSCC-EVD-005`. Testfälle `TEST-P08-005-P01..P04` und `TEST-P08-005-N01..N04`. Owner: nur P08; Produktimplementierung ausstehend.

## YYSCC-EVD-006 / P08-EVD-006
**Norm (MUST):** Belege vor Ablauf invalidieren

**Akzeptanz:** Expiry/Freshness/Revocation abgebildet

**Negativfall:** Veralteter Report bleibt PASS

**Ursprung:** P00 `registries/requirements.json`, Testanker `TEST-YYSCC-EVD-006`. Testfälle `TEST-P08-006-P01..P04` und `TEST-P08-006-N01..N04`. Owner: nur P08; Produktimplementierung ausstehend.

## YYSCC-EVD-007 / P08-EVD-007
**Norm (MUST):** Run-Historie append-only oder nachvollziehbare Ersetzung

**Akzeptanz:** Kette oder Event log nachvollziehbar

**Negativfall:** Altes Ergebnis verdeckt

**Ursprung:** P00 `registries/requirements.json`, Testanker `TEST-YYSCC-EVD-007`. Testfälle `TEST-P08-007-P01..P04` und `TEST-P08-007-N01..N04`. Owner: nur P08; Produktimplementierung ausstehend.

## YYSCC-EVD-008 / P08-EVD-008
**Norm (MUST):** Hash-Integrität ist nicht gleich Ausführer-Vertrauen

**Akzeptanz:** Attestation muss Trust-Roots binden

**Negativfall:** Hash allein beweist seriösen Test

**Ursprung:** P00 `registries/requirements.json`, Testanker `TEST-YYSCC-EVD-008`. Testfälle `TEST-P08-008-P01..P04` und `TEST-P08-008-N01..N04`. Owner: nur P08; Produktimplementierung ausstehend.

## YYSCC-EVD-009 / P08-EVD-009
**Norm (MUST):** Nachweise referenziert statt sensible Artefakte dupliziert

**Akzeptanz:** Speicher-/Retention-Policy und Hash-Refs

**Negativfall:** Quellcode versehentlich in öffentlichen Report

**Ursprung:** P00 `registries/requirements.json`, Testanker `TEST-YYSCC-EVD-009`. Testfälle `TEST-P08-009-P01..P04` und `TEST-P08-009-N01..N04`. Owner: nur P08; Produktimplementierung ausstehend.

## YYSCC-EVD-010 / P08-EVD-010
**Norm (MUST):** Detached Report kann eigenständig überprüft werden

**Akzeptanz:** Offline-Validator von Manifest und Signaturen soweit vorhanden

**Negativfall:** Report ohne Belegbarkeit als audit-fähig behauptet

**Ursprung:** P00 `registries/requirements.json`, Testanker `TEST-YYSCC-EVD-010`. Testfälle `TEST-P08-010-P01..P04` und `TEST-P08-010-N01..N04`. Owner: nur P08; Produktimplementierung ausstehend.
