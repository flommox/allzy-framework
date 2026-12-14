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

# P01 – Nutzer-, Agenten- und Fehlerjourneys

## Modellierungsregel
Die folgenden Journeys beschreiben normativ **beobachtbares Verhalten** und Zuständigkeiten, nicht im Detail die späteren Schemas, Algorithmen, Tool-Kommandos oder UI-Oberflächen. Für jeden Verlauf gilt: Norm und Code besitzen identifizierbare Snapshot-Referenzen; nicht geprüfte MUST-Kriterien werden niemals stillschweigend zu PASS; Fehlertexte sind beweisorientiert. Ein „Handoff gesendet“ ist keine erfolgreiche Reparatur.

## J01: Erster vollständiger Verifikationslauf
**Vorbedingung:** Eigentümer hat eine autorisierte Yin/Yang-Baseline samt Pflichtinventar bereitgestellt; die Implementierung liegt als identifizierbarer Snapshot vor; eine explizite Policy und erforderliche Verifier/Tests sind vorhanden.

**Normalablauf:** (1) Auftrag einlesen; (2) Quell- und Norm-Autorität feststellen; (3) Baseline und Scope fixieren; (4) vollständiges Requirement-Inventar bilden; (5) benötigte Prüffähigkeiten planen; (6) autorisierte statische/dynamische Prüfung und Evidence-Verifikation durchführen; (7) Pflichtabdeckung bestimmen; (8) Gate-Signal und Report ausgeben. Nur bei belegter Vollständigkeit darf die strict Policy PASS liefern.

**Fehlerzweige:** fehlende Spec-Revision → Normblocker; fehlender Code-Snapshot → Preflight-Blocker; fehlende Capability → UNKNOWN; beschädigte Evidence → Trust-Blocker; Normkonflikt → SPEC_CONFLICT. Keine dieser Blockaden wird als erfolgreich durchgeführter vollständiger Testlauf bezeichnet.

## J02: 480 von 500 Anforderungen implementiert, vorhandene Tests grün
Grüne Tests existieren nur für 480 Anforderungen. Der Checker muss die zusätzlichen 20 gültigen MUST-IDs im Pflichtinventar behalten, ihre fehlende Nachweiskette anzeigen und Gate `BLOCKED` ausgeben. Es ist verboten, die Abdeckung mit `passed_tests / executed_tests` zu berechnen und daraus 100 % zu behaupten. Zuständigkeit der Denominator-/Graphberechnung: P03, Gate-Beschluss: P04.

## J03: Codeabweichung mit gerichteter Reparatur
Ein zuverlässig bestätigter Fehler referenziert gültigen Contract, erwartetes Verhalten, tatsächliche Abweichung, Evidence und ggf. nachgewiesenen Source-Ort. Der Checker erstellt eine neutrale Repair-Payload an den externen Implementierer. Der Empfänger darf Code ändern und eine neue Revision einreichen, aber nicht P00/Contracts oder kritische Testnormen stillschweigend ändern. Ein diagnostischer Delta-Recheck kann den Fix schneller prüfen; nur ein vollständiger gültiger Release-Recheck entscheidet final. Ohne Beweislage darf kein erfundener Codeort oder eine sichere Root Cause ausgegeben werden.

## J04: Yin/Yang-Widerspruch
Yin fordert z. B. ein Feld zwingend, Yang widerspricht der Pflicht innerhalb derselben autorisierten Norm-Baseline. Ergebnis: Normkonflikt mit Verweis auf beide Quellen und Eskalation an den Contract Owner. Der Checker darf weder eine Norm erraten noch den Coding-Agenten auffordern, eine willkürlich bevorzugte Variante umzusetzen. Nach formaler Ownerentscheidung entsteht eine neue Spec-Revision und ein separater Check mit neuem Scope.

## J05: Nicht verfügbare Prüfmethode oder Sprache
Ein Contract verlangt eine Runtime-Sicherheitsprüfung, aber kein zugelassener Runner kann sie ausführen. Die Pflicht bleibt bestehen; Finding benennt die fehlende Capability und mögliche, noch **nicht als validiert** deklarierte Ersatzmethoden. Unsupported ist kein FAIL für den Quellcode ohne gegenteilige Evidence, aber blockiert strikt die Freigabe. Falsche Sprach-/Pattern-Zwangsvorgaben sind zu vermeiden.

## J06: Komplett lokale Nutzung ohne SaaS
Der Nutzer kann eine Basisprüfung mit lokal vorliegenden Daten und freigegebenen Verifiern durchführen, Report lokal exportieren, Findings einsehen und Rechecks anstoßen. Es gibt keine impliziten externen Auth-, Billing-, Telemetrie- oder Netzwerkzugriffe. Die tatsächlich erforderlichen Capability-Dateien müssen vorher vorhanden sein; offline bedeutet nicht, dass der Checker fehlende Compiler auf magische Weise ersetzt.

## J07: Mehrsprachiges Multi-Modul-Projekt
Ein Backend besteht alle API-Tests, ein Frontend alle UI-Checks; der gemeinsame authentisierte Zustandsübergang widerspricht aber einem normativen Cross-Module-Contract. Der Checker meldet trotz grüner Einzelmodule einen blockierenden Cross-Vertragsfehler. Er darf keinen universellen Build-Stack verlangen; Module und Sprachadapter dürfen unterschiedlich sein. P07/P08 regeln das Detail-Evidence-Modell.

## J08: Sicherheitsgrenze bei untrusted Code
Ein eingereichter Test möchte lokale Schlüsseldateien öffnen oder Netzwerkzugriff erlangen. Ohne explizite Ausführungsfreigabe und ausreichende Isolation wird nicht ausgeführt. Der Checker hält einen sicheren Fehler-/UNKNOWN-Status fest; die betroffene Pflicht bleibt offen. Es gilt kein „best effort PASS“ bei fehlender Sandbox. P06/P11 konkretisieren die Sandbox-Policy.

## J09: Änderungsbedingter Invalidierungsfall
Nach einem PASS ändert sich Code, Policy, Spec oder ein relevanter Prüfumgebungsfaktor. Ein Consumer reicht die neue Revision ein. Der alte PASS bleibt historisch archiviert, deckt aber den neuen Scope nicht ab. Ein neuer Prüflauf referenziert seine eigene Baseline und Evidence. Bei autorisierter Spec-Änderung wird der vorherige Contract-Stand nicht rückwirkend umgeschrieben.

## J10: Manueller Entwickler ohne KI-Agent
Der Checker liefert denselben normativen JSON-Report, nachvollziehbare Findings und einen menschlich lesbaren Reparaturhinweis. Der Nutzer korrigiert eigenständig und startet eine neue Prüfung. Keine Agent-ID, AI-Anmeldung oder Chat-Protokollreferenz wird benötigt.

## J11: Fremde CI und optionaler Cloud-Consumer
Ein fremdes CI-System startet den lokal oder auf dessen eigener Infrastruktur ausgeführten Checker, konsumiert Report und Exitstatus und setzt eigene Branch-/Merge-Regeln um. Der Checker kann keine Behauptung abgeben, dass das CI das Gate tatsächlich nicht umgehen lässt, ohne diese Integration gesondert zu prüfen. Ein optionaler Cloud-Consumer darf eigene Authentifizierung besitzen; diese ist kein Checker-Core-Requirement.

## J12: Nicht-Git, Archiv oder mehrere Quellverzeichnisse
Der Benutzer stellt ein lokal versioniertes Source-Archiv bereit oder mehrere logisch deklarierte Snapshots. Der Checker bezieht sich auf eine eindeutige Workspace-/Revision-Identität, nicht auf einen verpflichtenden `.git`-Pfad. Unklare Provenienz, symlink-based Escape oder fehlende konsistente Snapshot-Erfassung führen zu einem transparenten Preflight-/Trust-Blocker.

## Abnahme jeder Journey
Für J01–J12 sind die relevanten Rollen, Voraussetzungen, Ausgaben, Fehlerzweige und Zuständigkeiten explizit beschrieben. Bei einer späteren Implementierung muss jedes konkrete Testfixture den Nachweis von `expected`, `actual`, `authority`, `snapshot`, `coverage`, `status` und `consumer_action` erlauben. Solange nur diese Architekturphase vorliegt, gelten alle Journey-Tests als **geplant, nicht ausgeführt**.
