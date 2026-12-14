# Test Definitions And Oracles


## Testdefinition und autoritatives Oracle
Die maßgeblichen Prüfregeln stammen aus `P02 verification-profile.method=runtime`, der P02 `yang-obligation`, dem gesperrten Contract-Registry-Revisionsraum und dem P03-Coverage-Plan. Die P06-Tests sind **Ausführungsinstanzen dieser Regeln**, nie neue Requirements. `test_id` ist dauerhaft projektlokal eindeutig und nicht aus Dateiname oder Framework abgeleitet. Für jede definierte Revision gelten `contract_id`, `contract_revision`, `criterion_id`, `verification_id`, `scope_id`, `oracle_ref` und `baseline` (spezifiziert durch Run-Lock) als untrennbares Tupel. Generierte oder unverifizierte Testvorschläge sind gesondert markiert.

### Lifecycle
`PROPOSED` → (Review) → `APPROVED` → `LOCKED` → (Planung) → `SCHEDULED` → `EXECUTED` → `EVALUATED` → (Trust P08) `QUALIFIED`. Zurückziehen/Ersetzen eines Tests erzeugt einen neuen Revisionsnachweis; keine stille Mutation desselben Digests. Testdefinition und Ausführung sind getrennte Objekte. P06 führt keine formale finalen Freigabestatus einer Contract-Revision ein.

### Oracle-Grenzen
Oracle-Arten: **assertion** (konkreter Wert/Predicate), **schema** (Outputform), **state_transition** (gültiger Guard/Transition), **error_condition** (Fehlerpfad), **temporal** (bounded timing/interleaving), **metamorphic** (definierte Relationsinvariante). Jedes Oracle dokumentiert erwartete, verbotene und beobachtete Ergebnisse sowie die zulässige Beobachtungsdomäne. Zeit-/Race-Tests brauchen deklarierte Zeitstempelquelle, Toleranz, Wiederholungsplan und Störmodell. Ein externer Prüfmechanismus evaluiert die Assertion; Guest-eigene Erfolgsclaims sind nicht autoritativ.

### Positiv/Negativ
Ein positiver Test beweist die beabsichtigte Funktion innerhalb des definierten Eingabeuniversums. Ein negativer Test beweist eine **explizite** Ablehnung / Error-State / Rollback-Regel. Er ist nur erfolgreich, wenn die **vorgegebene** Fehlersignatur und alle nötigen Side-Effect-Assertions beobachtet wurden. `exit_code=1` oder generisches Timeout ohne nachgewiesene Oracle-Assertion ist kein bestandener Negativtest. Test-Suites mit 100 % ausgeführten Happy-Path-Tests können dennoch unvollständig sein, wenn P03 negative Fälle verlangt.

### Integrationsszenarien
API-/IPC-, Event-, DB- und Modulgrenzen werden nur dann als verpflichtend getestet, wenn P02/P03 konkrete Schnittstellenverträge und Methodenbedarf fixiert haben. Eingangs-/Ausgangsgeräte und Netzwerk-Doubles sind austauschbare Testports. Es gibt keinen verpflichtenden HTTP-Stack, Containeranbieter, CI-Service oder Secret Manager. Testharness und Emulatoren müssen ihre Semantik und Limitierungen offenlegen.

### Vollständigkeitsentscheidung
P06 meldet Testinventar und einzelne Candidate Results. Nur P03 kann Pflichtnenner/Geltung auflösen; nur P04 kann eine final aggregierte Gate-Freigabe treffen. Fehlender obligatorischer Negativtest wird nicht durch mehrere positive Tests kompensiert.
