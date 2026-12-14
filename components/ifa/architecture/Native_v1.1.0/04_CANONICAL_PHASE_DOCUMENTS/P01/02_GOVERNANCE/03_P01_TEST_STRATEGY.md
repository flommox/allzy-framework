---
id: ifa.p01.15
document_type: product_architecture
phase: P01
status: P01_DOCUMENTED_ARCHITECTURE
version: 1.0.0
p00_baseline_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
source_authority: P00_ARCHITECTURE_BASELINE_FROZEN
language: de
---

# P01.15 — Dokumentations- und künftige Runtime-Tests für P01

## Prüfgegenstand

P01 testet **Produktvertrags-Kohärenz**, nicht eine bereits implementierte App. Die Datei `03_REGISTERS/P01_ACCEPTANCE_SCENARIOS.json` enthält präzise Szenarien mit Input, erwartetem Verhalten, Negativfall, Requirement/Ownerphase und Testart. Diese Szenarien sind aktuell **Definitionen**. Ihr Vorhandensein und die Verknüpfungen werden maschinell geprüft; künftige Produkt-/Runtime-Tests bleiben `NOT_IMPLEMENTED_OR_NOT_RUN`.

## Testklassifikation

- **DOC_CHECK:** Aktuelle P01-Docs besitzen definierte Abschnitte/Owner/Szenarien; durch Audit skriptbasiert prüfbar.
- **STATIC_CONTRACT:** Künftige implementierte IFA prüft ID-/Schema-/Hash-/Manifestregeln ohne Codeausführung; heute nur spezifiziert.
- **HUMAN_REVIEW:** Fachliche Deckung/Gegenprobe gegen Genesis/Konflikte; kein rein statischer PASS.
- **EXTERNAL_EVIDENCE:** Späterer Agent/Nutzer führt Code/Build/Test außerhalb der IFA aus und liefert nachprüfbare Nachweise.
- **NEGATIVE_SECURITY:** Künftige Runtime muss bösartige Archive, Prompt Injection, Adapterprivilegien etc. sicher abweisen; heute keine bestätigte Laufzeitprüfung.

## Typische Prüfketten

1. **Keine Agenten-Ausführung:** Produktvertrag verbietet eigene Agenten-Runtime/Code-Exec; P02 darf keinen in-App-Run-Button, P08 keinen Transportadapter mit Exec-Eskalation und P09 keine Code-Job-Schnittstelle ergänzen. Strukturprüfung des Produktvertrags ist jetzt möglich; Runtime-Test erst nach Implementierung.
2. **Manueller 100%-Pfad:** Alle geforderten Stufen besitzen Copy/Export/Import-Variante. Künftiger End-to-End-Test deaktiviert sämtliche externen Adapter und verifiziert keine verlorene Fachfunktion.
3. **Quellintegrität:** Änderungen an Genesis-/Yang-Bytes invalidieren nur tatsächlich abhängige Freigaben; ungelöste Abhängigkeit blockiert aktuelle Freigabe. P03 State/Graph ist hierfür die technische Norm.
4. **Modellneutralität:** Zwei Promptprofile für dasselbe Docs-Package führen zu denselben dreiteiligen kanonischen Docs, während Promptdarstellung unterschiedlich sein darf. P04/P07 definieren technische Checks.
5. **Review-Limit:** Vollständig valides XML/Markdown mit fachlich falscher Yang-Aktion bekommt keinen automatischen Full PASS. P06/P09 definieren Nachweisgegenstände.
6. **Sicherheitsgrenzen:** Untrusted ZIP-/Markdown-Quellen dürfen keine lokale ausführbare Aktion auslösen, keine fremden Pfade schreiben und keine Export-Consent-Policy überschreiben.

## Teststatus-Trennung

Das auditierte P01 kann `DOC_CHECK PASS` für die Existenz des Testkatalogs ausgeben. Es darf nicht `STATIC_CONTRACT PASS` für eine noch nicht implementierte IFA, `HUMAN_REVIEW PASS` für unbekannte Genesis-Inhalte oder `EXTERNAL_EVIDENCE PASS` für fremde Runtime-Tests behaupten. Das machine-readable Audit muss diese Grenzen explizit aufführen.
