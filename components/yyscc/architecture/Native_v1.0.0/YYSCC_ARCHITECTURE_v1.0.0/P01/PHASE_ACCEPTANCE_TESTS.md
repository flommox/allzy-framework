---
project: Yin/Yang Spec-to-Code Conformance Checker
phase: P01
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
language: de
machine_keys: en
P00_version: 1.0.0
P00_sha256: e4870728abd5979e7eb738ed1808da5b2ab0392a53c2b09a80f79c47542faa78
---
# P01 – Acceptance-, Negative- und Cross-Audit-Tests

## Statussemantik
Die folgenden Fälle sind dokumentierte **Architektur-Testdesigns**. Die P01-Lieferung validiert statisch, ob normative Statements und Beispiel-Schemas konsistent sind; sie hat keine externe Checker-Runtime ausgeführt. Die IDs sind stabile, P01-gebundene Testplanreferenzen und dürfen nicht als „test run PASS“ für Implementierungssoftware interpretiert werden. Jeder Fall prüft eine separate beobachtbare Bedingung.


## YYSCC-FND-001 – Core-/Consumer-Trennung und Zero Vendor Dependency

### P01-AT-001-A – Positivfall 1
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Eine lokale Baseline mit vorhandenem Code, Policy und Evidence erzeugt ohne Serverkontakt einen interpretierbaren lokalen Prüfbericht.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-001-B – Positivfall 2
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Eine externe IDE bindet einen austauschbaren Adapter an; der Core prüft dessen Capability, nicht die Marke.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-001-C – Positivfall 3
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Der Core erzeugt bei fehlender erforderlicher Capability einen offenen Blocker statt eines PASS.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-001-A – Negativfall 1
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Import eines proprietären SDKs als Pflicht-Dependency für Core-Start.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-001-B – Negativfall 2
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Core kann nur nach Login beim Hersteller betrieben werden.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-001-C – Negativfall 3
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Provider-spezifische Statuscodes verdrängen die kanonische Gate-Semantik.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.


## YYSCC-FND-002 – Prüfung ausschließlich gegen vorab autorisierte Norm und realen Code

### P01-AT-002-A – Positivfall 1
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Run-Scope referenziert autorisierte Spec-Baseline und getrennte Source-Revision.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-002-B – Positivfall 2
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Prüfplan verlangt vor Gateauswertung beide Identitäten; ohne Code-Snapshot nur Blockade/Diagnose.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-002-C – Positivfall 3
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Neuer Code-Commit erfordert eine neue auf diese Code-Revision bezogene Aussage.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-002-A – Negativfall 1
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Yin/Yang-Text allein erzeugt einen Implementierungs-PASS.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-002-B – Negativfall 2
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Provisorischer nicht gemergter Agenten-Patch gilt ohne Code-Snapshot als verifizierte Implementierung.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-002-C – Negativfall 3
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Checker „fixiert“ die Spezifikation erst nach dem Testausgang.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.


## YYSCC-FND-003 – Prüfer diagnostiziert und schreibt nicht den zu prüfenden Code

### P01-AT-003-A – Positivfall 1
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Ein validierter Finding-Report beschreibt die gewünschte Korrektur ohne automatische Codeänderung.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-003-B – Positivfall 2
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Eine eingeschränkte Test-Arbeitskopie kann nach bewusstem Grant verändert werden, während Source-Revision erhalten bleibt.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-003-C – Positivfall 3
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Ein als Diagnose deklarierter Lauf erzeugt nur private Audit-/Reportdaten.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-003-A – Negativfall 1
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Core commitet einen Fix oder pusht ihn ins Remote.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-003-B – Negativfall 2
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Checker ändert normative Contract-Tests, um bestehende Implementierung „grün“ zu machen.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-003-C – Negativfall 3
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Test-Runner überschreibt den Source-Snapshot stillschweigend.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.


## YYSCC-FND-004 – Menschen-, KI- und CI-neutrale Handoffs

### P01-AT-004-A – Positivfall 1
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Menschlicher Entwickler und zwei voneinander unabhängige Agenten können denselben Report verarbeiten.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-004-B – Positivfall 2
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Ein CI-Consumer kann durch einen eigenen neutralen Exitstatus/Reportadapter denselben Gatezustand erhalten.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-004-C – Positivfall 3
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Ein öffentlicher neutraler JSON-Contract erlaubt strukturierte Reparatur unabhängig vom Implementierer.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-004-A – Negativfall 1
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Ein bestimmter Chat-Sitzungstoken ist Pflicht im Request.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-004-B – Negativfall 2
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Nur ein Hersteller-Agent kann Repair-Handoff dekodieren.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-004-C – Negativfall 3
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Menschliche Nutzung benötigt einen KI-Account.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.


## YYSCC-FND-005 – Sprach-/Plattformneutralität und deklarierte Capability

### P01-AT-005-A – Positivfall 1
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Python- und Rust-Verifier liefern über gemeinsame abstrahierte Contract-/Evidence-Ziele auswertbare Resultate.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-005-B – Positivfall 2
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Eine nicht unterstützte proprietäre Sprache bleibt prüfbar im Sinne fehlender Coverage und erzeugt UNKNOWN.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-005-C – Positivfall 3
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Ein zusätzlicher Adapter kann bei identischem Contract-Scope die Lücke schließen, ohne die Core-Policy zu ersetzen.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-005-A – Negativfall 1
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Globale TypeScript-Pflicht im Kern.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-005-B – Negativfall 2
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Fehlender Analyzer führt zu „alle Checks PASS“.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-005-C – Negativfall 3
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Language-Adapter darf ungesichert beliebige neue Pflichtkriterien deklarieren.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.


## YYSCC-FND-006 – Lokaler und offlinefähiger Basisbetrieb

### P01-AT-006-A – Positivfall 1
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Lokale Dateien können in eine private Outputdatei überprüfbar ausgewertet werden.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-006-B – Positivfall 2
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Ausfall des Internets stoppt nicht die lokalen Core-Preflight-/Coverage-/Report-Operationen.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-006-C – Positivfall 3
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Optionaler Cloudadapter ist deaktivierbar und wird nie stillschweigend aktiviert.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-006-A – Negativfall 1
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Im Core hinterlegter Cloud-Endpunkt ist stets erforderlich.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-006-B – Negativfall 2
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Ein License-/Telemetry-Call blockiert jeden lokalen Start.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-006-C – Negativfall 3
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Der Core lädt Quelltext ohne Nutzerentscheidung hoch.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.


## YYSCC-FND-007 – Yang-Pattern-Selection bleibt projektadaptiv

### P01-AT-007-A – Positivfall 1
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Ein Yang-Contract verlangt einen konkreten überprüfbaren Layer-Boundary; Verifier bewertet genau diesen Scope.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-007-B – Positivfall 2
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Eine einfache UI ohne Patternpflicht erhält allein wegen fehlenden FC/IS keinen Fehler.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-007-C – Positivfall 3
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Unbestätigte Musterempfehlung wird klar als advisory berichtet.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-007-A – Negativfall 1
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Jede App muss Functional Core/Imperative Shell implementieren.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-007-B – Negativfall 2
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Globale Actor-Architektur wird für jede Codebasis erzwungen.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-007-C – Negativfall 3
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** KI-Review macht allein aus Architekturgeschmack eine Pflicht.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.


## YYSCC-FND-008 – Keine Contract-Theater- oder unnötigen Schichten

### P01-AT-008-A – Positivfall 1
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Ein kleiner Source-Snapshot ohne überflüssige Adapterordner ist zulässig, wenn der Contract erfüllt ist.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-008-B – Positivfall 2
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Eine robuste Evidenzbindung benötigt keine vom Projekt künstlich erzeugten Pseudo-Snapshots.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-008-C – Positivfall 3
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Prüfadapter darf logische Grenzen intern modellieren, ohne das Quellprojekt umzustrukturieren.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-008-A – Negativfall 1
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Checker verlangt immer mindestens fünf Programmarchitekturschichten.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-008-B – Negativfall 2
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Source muss einen unabhängig vom fachlichen Bedarf eingeführten Dummy-Port anlegen.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-008-C – Negativfall 3
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Ein fremdes Repository muss für einen Test in eine festgelegte Monorepo-Struktur umgebaut werden.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.


## YYSCC-FND-009 – Offene Distribution ohne kommerzielle Core-Gates

### P01-AT-009-A – Positivfall 1
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Core-Funktionsablauf startet ohne Bezahldienst.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-009-B – Positivfall 2
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Dass ein optionaler externer AI-Dienst Kosten verlangt, wird nicht zur Pflicht für den Offline-Core.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-009-C – Positivfall 3
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Repository-Veröffentlichung bleibt solange blockiert, bis der Owner Lizenz/IP/Rechte explizit freigibt.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-009-A – Negativfall 1
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Core verlangt aktives Abo für lokalen Report.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-009-B – Negativfall 2
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Open Source wird nur behauptet, obwohl die konkrete Lizenz noch als final ausgegeben wird.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-009-C – Negativfall 3
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Ein Markenaccount ist Pflicht, um den Gate-Reducer aufzurufen.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.


## YYSCC-FND-010 – Beliebige Workspace-/Repository-Strukturen

### P01-AT-010-A – Positivfall 1
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Ein entpacktes ZIP ohne `.git` kann als identifizierter Code-Snapshot verwendet werden.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-010-B – Positivfall 2
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Zwei Source-Roots lassen sich ohne globales Monorepo-Layout logisch erklären.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-010-C – Positivfall 3
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Report verweist auf portable relative Pfade statt irrelevante private Hostabsolutpfade.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-010-A – Negativfall 1
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Core sucht ausschließlich in einem fixierten Firmen-Ordner.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-010-B – Negativfall 2
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Sämtliche Prüfungen benötigen Git HEAD.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-010-C – Negativfall 3
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Pfade außerhalb des freigegebenen Roots werden stillschweigend als gültige Source behandelt.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.


## YYSCC-FND-011 – Normative Quellen von Beispielen/Empfehlungen unterscheiden

### P01-AT-011-A – Positivfall 1
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Ein Contract-Manifest kann `binding`, `advisory` und `example` unterscheiden.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-011-B – Positivfall 2
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Ein Codebeispiel erzeugt ohne expliziten Owner-Status kein verpflichtendes Prüfkriterium.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-011-C – Positivfall 3
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Widersprüchliche Klassifikation blockiert eine falsche Gate-Aussage.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-011-A – Negativfall 1
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Ein Markdown-Beispiel wird ungefragt als MUST in den Coverage-Denominator aufgenommen.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-011-B – Negativfall 2
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Ein KI-Vorschlag wird ohne Owner-Sign-off zur normativen Policy.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-011-C – Negativfall 3
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Fehlende Norm-Autorität wird stillschweigend aus Projekt-Dateinamen abgeleitet.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.


## YYSCC-FND-012 – Änderungskontrolle über Owner und Revisionen

### P01-AT-012-A – Positivfall 1
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Akzeptierte Spec-Änderung referenziert vorherige und neue Revision und löst neuen Run aus.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-012-B – Positivfall 2
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Offene Owner-Freigabe belässt die alte Norm und blockiert vorzeitige Anwendung.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-AT-012-C – Positivfall 3
**Setup:** Synthetisches Projekt mit unveränderter P00-konformer Norm/Code-Policy, ansonsten nur die für diesen Fall relevanten Ressourcen.  
**Stimulus:** Ein altes PASS bleibt historisch, wird aber nicht als Beweis für den neuen Source-Scope angesehen.  
**Oracle:** Der Checker darf nur normkonforme Rollen-/Port-/Statusgrenzen beanspruchen; eine positive Product-Boundary-Aussage setzt die genannte Eigenschaft nachvollziehbar voraus.  
**Artefakte:** Boundary-Profil, getrennte Quellen-/Policy-Provenienz und ausdrücklich dokumentierte Output-Statussemantik.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-012-A – Negativfall 1
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Coding-Agent darf Spec während des Checks umschreiben, bis PASS entsteht.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-012-B – Negativfall 2
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Ein alter Report wird auf einen neuen Commit umetikettiert.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.

### P01-NT-012-C – Negativfall 3
**Setup:** Synthetische Negativ-Fixture, die eine der P01-Grenzverletzungen absichtlich aktiviert.  
**Stimulus:** Ein stilles Rebaseline aktualisiert die Gatebasis ohne Owner-Decision.  
**Oracle:** Diese Abweichung darf im Produktvertrag **nicht als zulässig/strikt bestanden** klassifiziert werden; sie führt je nach Fall zu Contract-Rejection, sichtbarem BLOCKER oder Owner-Klärung. Bei fehlender Fehler-Evidenz kein erfundener CODE-FAIL.  
**Artefakte:** Abweichung mit eindeutiger Normreferenz, dokumentierter ablehnender Entscheidung und angemessener Zielrolle.  
**Ausführung:** `PLANNED_NOT_EXECUTED`.


## Phasenbezogene Integrationsprüfungen für den späteren P12-Gesamtaudit

| Kontrolle | Verbindliche Erwartung |
|---|---|
| P01 → P02 | Daten- und Normativitätsschemas verändern keine P01-Unabhängigkeit und Bindungssemantik |
| P01 → P03 | Eine fehlende MUST-Nachweiskette bleibt sichtbar, egal wie viele andere Tests bestanden haben |
| P01 → P04 | `strict PASS` nur bei vollständig belegter Pflichtmenge und gültiger Baseline |
| P01 → P05/P06 | Language-/Runner-Capability ist substituierbar und keine globale Pflichtsprache |
| P01 → P07 | Spec-Konflikte werden nicht als vermutete Codefehler an Implementierer geschickt |
| P01 → P08 | Code-/Spec-/Policy-Änderungen invalidieren Reuse ohne neue Prüfung |
| P01 → P09 | Repair-Handoff geht an externe Implementierer, kein Selbstpatch des Checkers |
| P01 → P10 | CLI/JSON/CI/Exports setzen kein bestimmtes Cloud-/Agentenkonto voraus |
| P01 → P11 | Ohne erlaubte Isolation keine untrusted Testausführung und keine False Assurance |
| P01 → P12 | Kein Endfreeze, bevor echte FINAL-Pakete P01–P11 vorliegen |

## Dokumentationsbezogene Kontrollen in P01 tatsächlich ausführbar
1. P00-ZIP SHA256 stimmt mit fixierter Baseline überein.
2. Requirement-/Phasenregister enthält genau die zwölf P01-IDs.
3. Jedes Requirement besitzt einen normativen Contract-Abschnitt, Detailanforderung, positive und negative Tests sowie Trace- und Next-Owner-Handoff.
4. P01-eigene Schemas und synthetische Beispiele werden validiert; absichtlich verletzte Boundary-Records werden zurückgewiesen.
5. Paketinhalte und Dateifingerprints werden vor und nach dem ZIP-Packen verglichen.
6. Ergebnis bedeutet nur `PASS_STATIC_ARCHITECTURE_P01`, niemals Produkt-Runtime-Konformität.
