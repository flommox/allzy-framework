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

# P01 – Portabilität, Open-Source-Release, Authority und Change Control

## 1. Universalität als nachweisbare Qualitätsdimension
Die Core-Fähigkeiten müssen unabhängig von einem bestimmten Softwareentwicklungsökosystem bleiben. Das schließt generische Nutzung durch CLI, Library, Embedded, CI, Editor oder Service-Consumer ein. **Kein bestimmter Transportmodus** ist global verpflichtend; die Core-Daten-/Statussemantik muss zwischen ihnen konsistent bleiben. Selbstständige lokale Nutzung ist das Baseline-Minimum; optional gehostete Varianten verändern nicht die Lizenz-/Abhängigkeitsregeln des Core.

## 2. Portabilitätsmatrix
| Umgebung | Erwartung | Fehlfall |
|---|---|---|
| Lokales Projekt ohne Git | Nutzung logischer Workspace-/Snapshot-IDs möglich | `git required` im Core → Vertragsbruch |
| Offline-/Air-gapped-Rechner | Vorliegende Spec/Code/Evidence ohne Netzwerk bewertbar | versteckter License Ping → Vertragsbruch |
| CI eines beliebigen Anbieters | standardisierte Report-/Exit-Signal-Nutzung | Bindung an einen einzigen CI-Anbieter → Vertragsbruch |
| KI-Agent A oder B | gleiches maschinenlesbares Handoff und kein Agentenaccount nötig | Handoff nur in einem proprietären Chatprotokoll → Vertragsbruch |
| Manuelle Entwickler | JSON/lesbarer Bericht und dokumentierte Korrektur | Anmeldung bei einem KI-Dienst nötig → Vertragsbruch |
| Rust/Go/TS/Python/andere Sprachen | Schema-/Status-/Core-Logik nicht sprachgebunden; Adapter deklarieren Support | fehlender Analyzer erzeugt künstliches PASS → Vertragsbruch |
| Einfache UI ohne Pattern | nur projektspezifische Yang-Pflichten | globale FC/IS- oder Actor-Pflicht → Vertragsbruch |
| Großes Multi-Modul-Repo | Cross-Verträge prüfen, wenn normativ | Einzelmodule grün ergeben ungeprüften Gesamt-PASS → Vertragsbruch |
| Lesbarer ZIP-Snapshot | keine unbedingte VCS-/Hostingpflicht | `.git` zwingend → Vertragsbruch |
| Cloud-Embedding | Consumer-spezifische Rechte und Storage außerhalb des Core | Cloud-Login wird verpflichtend für CLI → Vertragsbruch |

## 3. Verantwortlichkeit und Sicherheitsgrenzen
Das Framework **ist Upstream**, optionale Plattformen **sind Downstream**. Die Core-Spezifikation darf keinerlei unternehmensinterne Servernamen, Domain-Endpunkte, unbeabsichtigte Kontotypen, Produktpreise, private Provider-Keys oder interne Produktmetadaten als Runtime-Verpflichtung kodieren. Quell- und Reportdaten gelten als untrusted; externe Uploads benötigen ausdrücklichen Benutzerentscheid und die spätere P11-Sicherheitsnorm.

## 4. Governance der Normrevisionen
- **Spec-Release vor Verify:** Ein Contract Owner veröffentlicht eine unveränderlich referenzierte Normrevision, einschließlich Scope und Normativität. Der Checker konsumiert diese Revision, ersetzt sie nicht.
- **Change Request:** erfasst mindestens `previous_revision_ref`, `proposed_revision_ref`, `reason`, `contract_owner_ref`, `disposition` und bei Akzeptanz `owner_authorization_ref`.
- **Bei Annahme:** eine neue Referenz wird erstellt; bestehende aktive Checks werden nicht heimlich umgehängt. P02/P08 definieren konkrete Revision-/Hash-Verfahren.
- **Bei Ablehnung/Pending:** alte Norm bleibt unverändert, neue Forderung darf nicht wirksam werden.
- **Explizite Scope-Ausnahme:** in der `strict`-Policy kein stiller Waiver-PASS. Eine andere dokumentierte Policy ist separat zu benennen und kann niemals als identischer 100-%-PASS etikettiert werden.
- **Architektur-Änderung:** P00- oder P01-Freeze wird nur über formale Versions-/Ownerkontrolle verändert, nicht durch beiläufige Verweise in späteren Phasen.

## 5. Normativität und Quellenhierarchie
**Binding:** unmittelbar autorisierte Pflicht, deren Identität, Revision und Geltungsbereich feststellbar sind. **Advisory:** Empfehlung, Designbegründung, Review oder nichtbindende Projektrichtlinie. **Example:** Illustration ohne originäre normative Wirkung. Keine Beispielsyntax und kein KI-generierter Vorschlag können automatisch Binding werden. Erfordert ein Projekt „alles in Yang ist MUST“, muss dies durch eine freigegebene Normativitätsdefinition und parsbare Scope-Angabe belegbar sein. Freitext ohne klare Vertragsklassifizierung bleibt erst aufklärungsbedürftig.

## 6. Open-Source-Publikation ist ein separates Governance-Gate
Ziel ist ein eigenständig öffentlich nutzbares Open-Source-Framework-Modul. **Noch nicht beschlossen** sind konkrete Lizenz, Contributor- und Copyright-Regeln, Third-Party-Lizenz-Audit, Export/Privacy-Disclosure, veröffentlichungsfähige Sicherheitskontakte und Veröffentlichungstermin. Diese Punkte betreffen die spätere Repository-Veröffentlichung. Sie sind keine Ausrede für Lücken in der bereits bestätigten Produktfunktion und dürfen nicht als umgesetzt deklariert werden. Das P01-Paket kopiert keine historischen privaten Projektunterlagen in das finale veröffentlichungsfähige Produkt.

## 7. Minimale Paket-/Quellen-Freigabe
Jede P01-Lieferung enthält den vollen P00-Referenzsatz unverändert oder eine genau byte-identische P00-ZIP-Kopie. Der endgültige P01-Dateiname wird ausschließlich aus dem P00-Phasenregister übernommen. Das Paket enthält ein SHA-256-Dateimanifest, die Requirement-Traceability und reproduzierbare statische Checks. Ein Archiv kann nur mit tatsächlich materiell vorhandenen Dateien als vollständig gelten. Keine Chat-Nachricht ersetzt die realen Archivbytes.

## 8. Architekturentscheidung gegen Overengineering
Der Checker muss nicht sämtliche Adapter und Runtime-Verifikationsmethoden in einem monolithischen Prozess bündeln. Die Kernverantwortung kann in einer einfachen Runtime liegen; logische Ports, Norm-/Code-Readonly-Boundary und belegt deterministische Gate-Entscheidung müssen jedoch erkennbar bleiben. Ein zusätzliches Service- oder Datenbankcluster ist nur eine optionale Consumer-/Deploymententscheidung und kein Produkt-Feature.

## 9. Behauptungsgrenzen und Audit
Ein Architektur-Cross-Audit darf `PASS_STATIC_ARCHITECTURE` behaupten, sobald Dokumentstruktur, P00-Coverage, Schemas und Beispiele bestanden sind. Er darf **nicht** behaupten, dass der Checker tatsächlich auf mehreren OS, Sprachen, KI-Agenten oder CI-Providern getestet wurde. Jedes solche Ziel wird als spätere Implementierungs-Acceptance in der zuständigen Ownerphase geführt.
