---
id: ifa.p00.11_validation_security_and_evidence
title: "P00.11 — Prüfsemantik, Sicherheitsmodell, Datenschutz und Evidenz"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.11 — Prüfsemantik, Sicherheitsmodell, Datenschutz und Evidenz

## 1. Was ein Validator beweisen darf

Deterministische Checks: Dateiformat, JSON/YAML-Schema, erforderliche Abschnitte, Identifier-Eindeutigkeit, Hash- und Versionsgleichheit, Referenzauflösung, Graphzyklen, Pairing, deklarierte Requirement-Coverage-IDs, akzeptierter Transport-Container, Vorhandensein unveränderter Source-Slices, Ausgabedateivollständigkeit, statische Konsistenz einfacher Contracts. Sie dürfen keinen umfassenden semantischen Inhalt aus Texteingaben „magisch“ beurteilen. Extern erstellte semantische Bewertungen können mit eindeutigem Prüfer-/Quelle-/Scope-Nachweis erfasst werden, bleiben aber ihrer Evidenzklasse entsprechend.

`PASS` nur für die explizit gelisteten Check-IDs; Gate-Grün verlangt sämtliche Mandatory-Checks plus Autoritäts-/Reviewbedingungen. Check-Ausgabe ist invariant gegenüber UI- oder Modelprofil-Darstellung. Änderungen am Validator selbst ändern seine Version, damit alte Reports richtig eingeordnet werden.

### Status und Severity

`status = PASS | FAIL | BLOCKED | NEEDS_REVIEW | NOT_RUN | NOT_APPLICABLE`; `severity = BLOCKER | ERROR | WARNING | INFO`. Ein Warning darf niemals einen ausdrücklich als Pflicht gesetzten Check neutralisieren. `NOT_APPLICABLE` benötigt Quellen-/Scope-Begründung, nie Default bei Fehlermeldung. `NOT_RUN` ist immer von `PASS` verschieden. Aggregation: irgendein Mandatory-`FAIL`→FAILED; irgendein Mandatory-`BLOCKED`/`NOT_RUN`→BLOCKED; Mandatory-`NEEDS_REVIEW`→NEEDS_REVIEW; alle mandatory tatsächlich geprüft/pass und Approvalbedingungen→APPROVED.

## 2. Verifikationsmodell

Jeder Check speichert `check_id`, `gate`, `input_refs`, `expected`, `actual`, `status`, `severity`, `algorithm_revision`, `evidence_refs`, `source_hashes`, `timestamp`, `limitations`. Eine Check-ID kann source-backed, format-backed oder external-evidence-backed sein. Keine erfundene Evidenz-ID und keine self-attested Integrationstest-Freigabe. Prüfreport hashbasiert an die exakt benutzten Inputs/Toolversionen gebunden. Überalterter Report ist `STALE`, sobald relevante Version/Scope geändert wurde.

## 3. Import-/Export-Sicherheitsgrenze

- ZIP Slip, absolute Pfade, Traversal mit Unicode-/Case-/Separatorvarianten, Symlinks, Hardlinks, Special Files/ADS/UNC und Duplicate Entrys unterbinden.
- ZIP-Bomben und gezielte Ressourcenerschöpfung: Eintragsanzahl, uncompressed bytes, ratio, nested depth, CPU-/Memory-/File-Handles-Budgets begrenzen; keine rekursive Autoentpackung unbekannter Archive.
- Korrupte/verschlüsselte/mehrdeutige Archive gesondert melden; keine vertrauenswürdige partielle Übernahme. Keine ausführbaren Makros/Skripte beim Preview.
- Markdown/XML/HTML-Ausgaben als untrusted Text mit Escape/Sanitization; keine automatischen lokalen Links öffnen, kein Pfad- oder URL-Side-Effect.
- Adapter-Capabilities strikt auf registrierte, angezeigte Export-/Importvorgänge beschränken; kein frei ausführbarer Shell-String aus Paketdaten.
- Dateiinhalte und Prompt-Injection-Texte aus Import sind Daten, nie neue Systeminstructions oder Ersatz der P00.

## 4. Threat Model

| Angreifer/Vektor | Risiko | Pflichtabwehr |
|---|---|---|
| manipulierte Genesis-/YinYang-ZIP | verdeckter Source-Wechsel | Quarantäne, Hash/Snapshot, Review vor Approval |
| ZIP Traversal oder Zip Bomb | Datenüberschreibung/DoS | Path-Confinement, Size-/Ratio-/Count-Limits, atomarer Import |
| fremder Prompt als „System“ im Quelltext | Prompt Injection | Quellen-/Steuerkanal-Trennung, keine Autoritätsübernahme |
| geänderter Contract nach Docs Approval | falscher Code-Gate-PASS | Revisionsprüfung, gezielte Stale-Invalidierung |
| externe Agentenrückgabe ohne Testausführung | falscher Release-Nachweis | `NOT_RUN`, `EVIDENCE_MISSING`, kein Full-PASS |
| Adapter mit zu weitreichenden Rechten | Exfiltration/Remote-Code-Ausführung | capability-scoped, Consent, keine generische Execution Authority |
| sensitive Datei unbemerkt im ZIP | Geheimnis-/PII-Abfluss | Preview, Auswahl, optionale Scanner, manuelle Freigabe |
| mehrere Fenster schreiben gleichzeitig | verlorene Gateentscheidung | optimistic revision check, atomare Writes |
| Modellprofil umbenannt/geändert | falscher Audit Trail | Profil-ID/Revision + prompt digest persistieren |
| falsche Modell-Kontextlimitangabe | unvollständige extern erzeugte Docs | konservative Größenwarnungen, Teilungs-Handoffs ohne Source-Verlust |
| missbräuchlicher Fremd-Releasebericht | irreführende Annahme | Evidence-Typ und unabhängig nachprüfbare Provenienz |

## 5. Privacy/Secrets/Compliance

Default offline; keine Telemetrie, kein Cloudkonto und kein verpflichtender Login. Alle lokalen Pfade/Artefakte unter nutzerwählbarer Projektablage, Zugriff nach lokalen OS-Rechten. Vor jedem externen Senden ein expliziter Preview-/Consent-Schritt mit Ziel-Tool, Dateianzahl, sensitiven Warnungen und übertragenen Datenbereichen. API Keys gehören niemals in Prompt, ZIP, Clipboard-Payload, Chat-Logs oder Repo-Metadaten; etwaige externe Adapter verwenden OS-gesicherte Secret-Handles, soweit ihre Fähigkeiten das erfordern. Export personenbezogener Daten nur im erforderlichen Umfang; Lösch-/Retention-Semantik muss dokumentiert sein. Verschlüsselte Dateien, nicht lesbare Pfade oder E2EE-Quellen nur bei autorisierter lokaler Sicht bearbeiten; keine Hintertür durch Agenten-Handoff.

## 6. Vertrauen und externe Tools

Kernanwendung akzeptiert nur überprüfbare Artefaktbytes/Manifest; Dritttools sind separat zu vertrauen, und dessen Selbstattestierungen behalten ihre beschränkte Aussagekraft. Für Handoff-Adapter keine Pflicht-Execution-Schnittstelle. Ein „Send with“ darf Daten nach Zustimmung transportieren oder die Ziel-App öffnen, nicht unsichtbar einen Agenten anweisen und ohne Rückmeldung Ergebnisse behaupten. Externe CLI-Aufrufe, falls in einer späteren Phase erlaubt, brauchen eng begrenzte statische Adapterbeschreibung, explizite Nutzerinteraktion und keine Argumente aus untrusted Source als Kommando; Policy „keine KI/Code-Execution durch App“ hat Vorrang.

## 7. Test-/Auditverantwortung

P10 muss mit Dateien und Testfällen nachweisen: sichere Parser, Importabbruch, Quarantäne, idempotenten Import, Consent, Offline, stale-recognition, nicht autorisierte Gate-Transition, unvollständige Evidenz, Workspace Isolation und Report-Reproduzierbarkeit. **P00 selbst liefert keine bestandenen Runtime-Tests**, nur deren verbindliche Anforderungen und Auditkriterien.
