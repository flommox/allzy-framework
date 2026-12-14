---
id: yy.scc.p00.master
kind: architecture-baseline
status: P00_BASELINE_FROZEN
version: 1.0.0
date: 2026-11-13
language: de
---

# P00 – Kanonischer Produkt- und Architekturmaster

## 1. Identität und Problem
**Systemname:** `Yin/Yang Spec-to-Code Conformance Checker` (Kurzbezeichner `YYSCC`). **Art:** unabhängige, plattformübergreifende Framework-Komponente zur überprüfbaren Spec-to-Implementation-Konformitätsbewertung. **Verteilung:** offen und selbstständig nutzbar; eine konkrete Lizenz ist Gegenstand des separaten Repository-Governance-Beschlusses, nicht stillschweigend als genehmigt zu behaupten. **Zielrelease:** Architektur-Suite 1.0.0; P00 ist die verbindliche Baseline, nicht die implementierte Lösung.

Software aus Yin/Yang-Spezifikationen kann von Menschen, KI-Agenten oder anderen Generatoren implementiert werden. Währenddessen drohen fehlende Pflichtfelder, unvollständige Fehlerzustände, abweichende APIs, unzulässige Zugriffe, veraltete Regeln, versteckte Scope-Erweiterungen, veränderte Tests oder reine Scheinbeweise. Der Checker verbindet explizite **Intent-/Contract-Referenzen** und reale **Code-/Test-Evidenz**, statt aus plausiblen Formulierungen einen unberechtigten `PASS` abzuleiten.

## 2. Rolle im Gesamtprozess
```
Idee → Genesis → Segmentierung → Modularisierung → Yin + Yang (normative Baseline)
→ unabhängiger Implementierer/Coding-Agent → Code-Revision
→ Spec-to-Code Verification → PASS: autorisierter nächster Schritt
                             ↘ BLOCKED: strukturierter Korrektur-/Klärungshandoff
                                                ↘ externer Fix → neuer Prüflauf
```
Der Checker wird **nach** der Codeerstellung und erneut nach jeder relevanten Code-/Spec-/Policy-Änderung aktiv. Die Prüfmaschine ist **nicht** Genesis, nicht der Yin-/Yang-Generator, nicht IDE, nicht Implementierungsagent, nicht CI-Anbieter, nicht Hostingservice, nicht allgemeines Repository-Managementsystem. Sie interpretiert nur ausreichend formal definierte, versionierte und überprüfbare Verträge. Frei formulierte Dokumentabschnitte ohne explizite Normativitätsangabe können nicht stillschweigend zu verbindlichen Codepflichten befördert werden.

## 3. Drei strikt getrennte Ebenen
- **Framework-Prozess:** von der Vision zu Spezifikation, Implementierung und Acceptance; P00–P12 sind der aktuelle **Dokumentationsarbeitsplan** des Checker-Projekts und dürfen nicht mit allgemeinen Framework-Prozessphasen oder tatsächlichen Runtime-Prüfschritten verwechselt werden.
- **Yin/Yang-Spezifikation:** Yin = fachlicher Zweck, Nutzerabsicht, Workflows, Grenzen und Akzeptanzregeln; Yang = technisch prüfbarer Vertrag, Schemas, API, Zustände, Invarianten, Fehlermodi, Sicherheit, Testfälle und nachvollziehbare Architekturentscheidungen.
- **Implementierungsprojektion:** Yang darf eine adaptive technische Musterwahl (`smallest safe structure`) begründen; Beispiele: Functional Core / Imperative Shell, Ports & Adapters, local-first, einfache deklarative UI, reine Pipeline, Actor/Single-Writer oder ausdrücklich kein spezielles Pattern. Der Checker darf **nur tatsächlich normative und überprüfbare** Musterpflichten bewerten; kein Muster wird global erzwungen.

## 4. Beteiligte und Rechte
| Rolle | Darf | Darf nicht |
|---|---|---|
| Contract Owner | Yin/Yang-Version und Scope nach dokumentiertem Verfahren freigeben | Einen fixierten Check nachträglich heimlich umschreiben |
| Implementation Agent | Code liefern, Repair-Handoff empfangen, verifizierbaren Recheck anfordern | Contract-IDs/Test-Evidenz als stille Selbst-Freigabe verändern |
| Verifier/Adapter | deklarierte Capability auf definierten Snapshot prüfen und Evidenz erzeugen | Unbekannte Teile als PASS ausgeben, auf fremde Rechte zugreifen |
| Gate Controller | aggregierte Prüfresultate policygebunden entscheiden | Fehlende Pflichtresultate in PASS transformieren |
| Reviewer/Human | Konflikte entscheiden, Scope/Policy ausdrücklich signieren | Unter dem Namen `strict 100% PASS` nicht verifizierte Ausnahmen verstecken |
| CI/CLI-Consumer | Gate-Status entgegennehmen und weiteres Vorgehen steuern | Durch bloßes Ignorieren des Exit-Codes die Checker-Integrität behaupten |

Die Rollen sind **logische Berechtigungsrollen**. Es ist keine verpflichtende Identity-Plattform, Nutzerverwaltung, Cloud oder kommerzielle Rolle vorgesehen. Lokale CLI-Nutzung kann über OS-Dateirechte und explizite Freigaben erfolgen; externe Integrationen bringen ihre eigene Authentisierung außerhalb des Cores mit.

## 5. Core-Capabilities / Produktgrenzen
1. Baselines/Preflight validieren und revisionsgebunden fixieren.
2. Anforderungen und Traceability als gerichtete Beziehungen zwischen Yin → Yang → Tests/Evidence → Code erfassen; Pflichtabdeckung prüfen.
3. In der Policy konfigurierte statische Analyse, Schema-/API-/AST-Verträge, Fehler-/Zustands-/Pattern- und Grenzprüfungen durchführen.
4. Vertrauenswürdige Runtime-/Test-Evidenz akzeptieren oder in sandboxed Testläufen erzeugen; negative Fälle prüfen.
5. Optionale AI-/semantische Review-Hinweise strukturiert, markiert und ohne eigenmächtige Autorität berücksichtigen.
6. Cross-Module-/Cross-Contract-Invarianten und Spec-Konflikte als eigene Klassen erkennen.
7. Deterministisch evaluierbaren Gate-Beschluss mit vollständiger Evidenzdeckung erzeugen.
8. Machine-readable Report, menschenlesbare Reports, externe Agenten-Feedback-Payload und nachprüfbare Fix-Zyklen anbieten.
9. Nachweis-Integrität, Reproduzierbarkeit, Datenschutz und sichere Testausführung absichern.
10. Programmiersprachen, Runner und Git-/Nicht-Git-Quellen über öffentliche Capability-Adapter unterstützen.

## 6. Fünf konkrete Journeys
**J1 Erstprüfung:** Owner wählt fixierte Yin/Yang-Version, Code-Snapshot, Policy und Adapter → Preflight validiert alle Pflichtverträge → passende Verifier laufen → Findings + Evidenz → Coverage/Gate → Export `PASS` nur bei vollständiger Beleglage.

**J2 Fix-Handoff:** Verifier meldet Abweichung mit präziser Contract-ID, reproduzierbarem Nachweis, Codeort, Erwartung/Ist, Korrekturrichtung und Replay-Kommandos ohne Geheimnisse → neutraler Agenten-Handoff → externer Agent ändert Code → neue Revision → inkrementeller diagnostischer Recheck → final vollständige Pflichtverifikation.

**J3 Spezifikationskonflikt:** Yin und Yang widersprechen sich oder referenzieren unaufgelösten Contract Gap → `SPEC_CONFLICT` → **keine** Reparaturanweisung, die den Code auf eine erratene Norm zwingt → Owner löst Vertrag docs-first → neue autorisierte Spec-Revision → neue Prüfung.

**J4 Fehlendes Tool:** Language-Adapter nicht verfügbar oder Test-Sandbox kann erforderlichen Fall nicht ausführen → `UNKNOWN`/`ERROR`/`NOT_RUN` mit fehlender Capability im Bericht → Gate blockiert; alternative kompatible Adapter dürfen neuen Check auf derselben Baseline ermöglichen.

**J5 Mehrere Module:** Alle Einzelmodule sind lokal bestanden, aber ein gemeinsamer Auth-/API-/State-Vertrag kollidiert → Cross-Contract-Prüfung scheitert → Gesamtergebnis blockiert, auch wenn alle isolierten Modulchecks PASS waren.

## 7. Definition of Done: System versus P00
**P00 DoD:** Themen und Normen sind vollständig registriert, Quellenklassifizierung dokumentiert, keine ALLZY-Core-Kopplung, Phasen-Ownership und testbare Abnahmepläne festgelegt, Schemas/Beispiele syntaktisch konsistent. Das ist ein **Dokumentations-/Governance-Audit**.

**Späteres Produkt-DoD (nicht durch P00 erbracht):** Implementierung ist auf realen Test-Fixtures, negativen Sicherheitsfällen, verschiedenen Sprachadaptern, CI-Integrationen und Recovery-Szenarien nachgewiesen. Eine Freigabe der Checker-Software selbst braucht ebenso überprüfbare Evidenz; P00 darf sie nicht simulieren.

## 8. Architekturprinzipien
**Deterministischer Kern, austauschbare Shell:** reine Normalisierung, Trace-Validierung und Gate-Aggregation möglichst deterministisch und side-effect-free; externe Analyse/Run/Dateien/Netzwerke durch begrenzte Ports. Kein Zwang, jede technische Teilfunktion in ein identisches Entwurfsmuster zu pressen.

**Offline-first ohne Cloudpflicht:** rein lokale Spezifikationen, Code-Snapshots und vorliegende Evidenz müssen ohne Netzservice verarbeitbar sein; internetabhängige optionale Adapter sind nicht Grundvoraussetzung. Keine implizite Remote-Übertragung. Berichte und Nachweise standardmäßig lokal und minimiert.

**Explainability:** Jede Gate-Entscheidung enthält vollständige Begründung, Vertragsscope, aktuelle Evidenz und explizite Grenzen; `UNKNOWN` ist eine echte Information, kein unsichtbarer Warnhinweis.

**Failure isolation:** Ein ausgefallener Adapter liefert für seine zugewiesenen Kriterien nicht `PASS`, sondern `ERROR` oder `NOT_RUN`. Andere Verifier dürfen unabhängig abschließen; Pflicht-Gate bleibt gesperrt.

**Privacy & security by design:** untrusted Source Code, Tests, Prompts und Reportfelder sind potenziell adversarial. Schemaparser, Runner und Agenten-Handoffs bilden unterschiedliche Trust Boundaries.

## 9. Ein- und Ausgaben auf Systemebene
**Inputs:** `VerificationRequest`, spec-baseline manifest (Yin/Yang & Requirement-Liste), prüfbarer Code-Snapshot, `VerificationPolicy`, vertrauenswürdige Adaptermanifestationen und ggf. extern erzeugte Testevidenz.

**Outputs:** `VerificationReport`, maschinenlesbare Findings, Trace-/Coverage-Matrix, Evidence-Referenzen, `RepairHandoff` nur für validierte Fehler, Audit/Run-ID und Exit-Code mit `gate_status`.

**Nebenwirkungen:** Lesen fixierter Quellen, optional sichere Ausführung freigegebener Tests, Schreiben privater Reports, optional durch Client angestoßene Veröffentlichung. Kein selbstständiges Committen, Pushen, Deployen, Rekonfigurieren von Tests oder automatisches Anwenden von Fixes.

## 10. Schutz vor falscher Vollständigkeit
- **Vollständigkeit** wird gegen ein explizites, eingefrorenes, maschinenlesbares Requirement-Inventar nachgewiesen; „alle laufenden Tests grün“ reicht nicht.
- Test-Existenz ist nicht gleich Test-Ausführung, und Test-Ausführung ist nicht gleich Test-Gültigkeit; alle drei Ebenen werden getrennt belegt.
- Positive Evidenz muss für die geprüfte Spec- und Code-Revision sowie das definierte Ziel-Environment gültig sein.
- Ein absichtlich unbewiesener Sachverhalt darf als Risiko gekennzeichnet werden, zählt aber nie als `PASS` im strikten Gate.
- Nicht spezifizierter Code ist nur dann ein Vertragsverstoß, wenn der betroffene Bereich ausdrücklich geschlossen oder das Verhalten ausdrücklich verboten ist. Sonst lautet das Finding `UNTRACED`/`REVIEW_REQUIRED`, nicht automatisch `FAIL`.
- Eine übergreifende „100-%-Fehlerfreiheit“ ist nicht nachweisbar; rechtfertigbar ist 100-%-Abdeckung **verifizierbarer Pflichtkriterien**.
