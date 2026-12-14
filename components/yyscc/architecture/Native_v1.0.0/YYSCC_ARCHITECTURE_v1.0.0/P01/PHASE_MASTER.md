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

# P01 – Kanonischer Product Master

## 1. Identität, Auftrag und Aussagegrenzen
**Name:** Yin/Yang Spec-to-Code Conformance Checker (`YYSCC`). **Art:** quelloffene, vollständig unabhängige Framework-Komponente. **Funktionaler Auftrag:** Der Checker prüft nach der Erstellung von Quellcode, ob die konkrete Implementierung die zuvor autorisierte fachliche **Yin**- und technische **Yang**-Spezifikation innerhalb eines ausdrücklich festgelegten Pflichtumfangs erfüllt. Er stellt bei Bedarf strukturiertes, maschinenlesbares Feedback für einen menschlichen Entwickler oder beliebigen Coding-Agenten bereit; dieser führt Änderungen außerhalb des Checkers aus. Ein anschließender Check prüft die neue Revision erneut.

Die Benennung als Framework-Komponente beschreibt **keine** Bindung an ein Repository, einen KI-Agenten, eine Organisation, eine Programmiersprache oder ein Hostprodukt. Das Framework selbst ist der unabhängige Upstream; Harnesses, CLI-Clients, Editors, andere Entwicklerwerkzeuge und automatisierte Agents sind nachgelagerte Verbraucher. Die geplante öffentliche Veröffentlichung auf GitHub ist kein Runtime-Gate und keine Pflicht, für einen einzelnen Check einen öffentlichen Dienst zu kontaktieren.

## 2. Fachliche Problemdefinition
Ein Projekt kann zahlreiche normative Anforderungen besitzen. Die Implementierung kann lediglich einen Teil davon abdecken; ein Testlauf kann trotzdem alle vorhandenen Tests erfolgreich abschließen. Ein rein grünes Testprotokoll beweist weder vollständigen Pflichtumfang noch Authentizität, Unverändertheit oder Gültigkeit der Tests. Ebenso sind formal stimmige APIs mit falschem Fehlerverhalten möglich; zwei einzeln bestandene Module können sich an gemeinsamen Contracts widersprechen. Der Checker schließt diese fachliche Lücke, indem er **Anforderung → Vertragsbezug → Implementierungs-/Testbehauptung → gültiger Nachweis → Statusentscheidung** zu einer vollständigen Kette verbindet. Wie diese Kette im Detail modelliert wird, gehört zu P02/P03/P08.

## 3. Position im Gesamtframework
```
Vision/Idee
  → Genesis / Scope-Erhebung
  → Segmentierung und Modularisierung
  → Yin (Fachnorm) + Yang (technische Norm) → autorisierte, versionierte Norm-Baseline
  → Implementierer (Mensch / Agent / Generator) → identifizierbare Code-Revision
  → YYSCC: Baseline/Code/Policy prüfen, Prüfplan ausführen oder Evidenz konsumieren
       ├─ PASS (alle anwendbaren MUST belegt): Freigabesignal an externen Workflow
       └─ BLOCKED: nachweisbezogene Findings und zielgerichteter Handoff
                         └─ externer Fix oder autorisierte Spec-Klärung → neuer Check
```
Der Checker entscheidet nicht, welche Fachabsicht richtig ist, und er überarbeitet die normative Yin/Yang-Baseline niemals selbst. Ein Implementierungsfehler geht an den Implementierer; ein Spec-Widerspruch an den Contract Owner; ein Runner-/Trust-Problem an die dafür zuständige Umgebung. Der Checker sendet ausschließlich Ergebnissignale; Merge/Deployment/Release bleiben beim Consumer.

## 4. Verbindliche Produktziele
1. **Anforderungsgetreue Freigabe:** Das strikte Gate ist nur bei vollständiger, gültiger Abdeckung der eingefrorenen MUST-Kriterien erfolgreich.
2. **Wahrheit vor Komfort:** `FAIL`, `UNKNOWN`, `NOT_RUN`, `ERROR`, `SPEC_CONFLICT` und unbewiesene `NOT_APPLICABLE` führen zu einem Blocker, statt zu künstlichem `PASS`.
3. **Nachvollziehbarkeit:** Ergebnis und Findings sind an Scope, Code- und Spec-Revision sowie tatsächliche Evidence gebunden.
4. **Neutralität:** Ein menschlicher Entwickler, ein lokaler Agent, beliebige KI-Anbieter, CI-Systeme und IDEs dürfen dieselben öffentlichen Verträge nutzen.
5. **Korrekturschleife:** Die Rückmeldung erlaubt präzise Korrektur und erneute Prüfung, ohne dass der Checker Code autonom verändert.
6. **Lokale Nutzbarkeit:** Kein zwingendes Internet, Cloudkonto, proprietäres SDK, Lizenzserver, Abo oder fixiertes Repository-Layout.
7. **Sicherheit:** Fremder Code, Logs und Quelltexte sind untrusted; Ausführung erfolgt nur mit Genehmigung und geeigneter Isolation.
8. **Bewusste Beschränkung:** Der Checker ist keine universelle formale Korrektheitsbeweismaschine; er muss seine Nachweisgrenzen offenlegen.

## 5. Benutzer- und Integrationsgruppen
**Contract Owner** legt die normative Quelle und die autorisierten Änderungen fest. **Implementierer** liefert Code und revidiert ihn bei Findings. **Verifier/Adapter** prüft nur die deklarierte Capability und weist Grenzen transparent aus. **Gate Controller** aggregiert bewertete Evidence und stellt ein Freigabesignal aus. **Reviewer** klärt Normkonflikte und prüft die Review- und Nachweisqualität. **CI-/CLI-/API-Consumer** legt fest, wie das Signal außerhalb des Checkers technisch durchgesetzt wird. Eine Person oder ein Prozess darf mehrere Rollen erfüllen, die Verantwortung und Prüfbefugnisse bleiben aber logisch getrennt. Die Rollen erfordern kein mandatorisches zentralisiertes Authentifizierungssystem.

### 5.1 Berechtigungsminimum
- Owner kann **vor dem Prüflauf** Baseline-Revisionen veröffentlichen/freigeben und genehmigte Änderungen nachvollziehbar versionieren.
- Implementierer darf **außerhalb des Checkers** Implementierungs- und Teständerungen beantragen; er darf nicht denselben Prüflauf heimlich rebaselinen oder den vom Checker akzeptierten Prüfbeweis selbst autoritativ fälschen.
- Verifier darf explizit genehmigte Dateien und Beweise lesen; das Schreiben seiner eigenen Berichte erfolgt in isolierte Output-Ziele, nicht in den geprüften Source-Snapshot.
- Reviewer darf Defekte klassifizieren und Neuprüfung anstoßen, aber keine fehlende Pflicht-Evidence in einen strikten PASS umdeklarieren.
- Externe Hosts dürfen Agentenaktionen/CI-Jobs auslösen, sind jedoch nicht Teil der normativen Core-Sicherheitsbehauptung.

## 6. Geschäfts- und Fähigkeitsumfang (Releaseziel 1.0.0)
### 6.1 Normative Inputs
A. autorisiertes Yin/Yang-Spec-Paket mit explizit markierten verbindlichen Contracts, B. feststellbarer zu prüfender Code-Snapshot, C. explizit angegebene Verifikationspolicy, D. Adapter-/Capability-Definitionen und E. nur tatsächlich verfügbare, gültige Evidence. Die P01-Grenze verlangt ihre Existenz bzw. blockiert dokumentiert, finalisiert aber **nicht** die Feld-/Typdetails aus P02 und P04.

### 6.2 Core Capability Families
- **Preflight & freeze:** Autorität, Integrität, Status, Quellenverfügbarkeit, Normativität und Prüfbereitschaft kontrollieren.
- **Trace & coverage:** Anwendbare Pflichtanforderungen vollständig inventarisieren und zu Code/Test/Evidence zuordnen; nicht ausgeführte Pflichten bleiben sichtbar.
- **Static & contract checks:** Deklarierte Schema-, API-, Struktur-, Fehler-, Zustands- und Pattern-Contracts prüfen, soweit Adapter sie zuverlässig unterstützen.
- **Dynamic verification:** Vorgegebene Tests und negative Fälle in genehmigter Isolation ausführen oder gültige externe Testergebnisse konsumieren.
- **Cross-spec & semantic:** Yin/Yang-Widersprüche und modulübergreifende Probleme behandeln; KI-Hinweise nur optional und nicht alleiniger PASS-Beweis.
- **Evidence/replay:** Code-, Spec-, Policy- und Toolrevisionen verbinden; ungültige, veraltete, untrusted oder manipulierte Belege ablehnen.
- **Decision:** Pflichtergebnisse policykonform deterministisch zusammenführen.
- **Diagnose & repair:** Belegbare Findings, neutrale Agenten-Handoffs und Recheck; Loop-Guards und Regressionserkennung.
- **Outputs:** Kanonischer JSON-Report, optionale Projektionen (SARIF/JUnit XML/Markdown/HTML), CLI-/CI-/API-Integrationsmöglichkeiten.
- **Security & operability:** Offline, Datenschutz, begrenzte Rechte, Ressourcenbudgets, Abbruch/Recovery, keine heimlichen Netzwerkübertragungen.
Die oben genannten Familien sind **bestätigte Gesamtfeatures**, aber ihre algorithmischen oder schema-technischen Details gehören ausschließlich den in `PHASE_BOUNDARIES.md` zugeordneten Folgephasen.

### 6.3 Garantierte Mindestverfügbarkeit vs. Capability-Abhängigkeit
Ein Checker-Core ohne installierten Compiler- oder Runtime-Adapter kann weiterhin Spec- und Request-Preflight, Coverage-Planung, vorhandene Evidence-Bewertung, Blocker und Berichte bereitstellen. Er **darf nicht** behaupten, beliebige Sprachen ohne passende Prüfmethode inhaltlich verifizieren zu können. Fehlende verpflichtende Capability erzeugt einen sichtbaren Blocker und eine benannte fehlende Voraussetzung. Ein automatischer Alternativadapter ist nur dann zulässig, wenn dessen Capability und Vertrauensstatus denselben Vertragsumfang autorisiert und nachweislich abdeckt.

## 7. Exakt definierte Nichtziele
1. Codegenerierung, automatische Anwendung von Patches oder Commits, Deployment und Release-Veröffentlichung durch den Checker.
2. Genesis, allgemeine Produktplanung, Yin/Yang-Erstellung oder heimliche Spec-Fortschreibung.
3. Zentrale Nutzer-/Accountverwaltung, Billing, Entitlements, Subscription-/Quota-Server, besondere Credits.
4. Bestimmte Cloud, DB, Git-Host, Messaging-Systeme, IDE, Devcontainer, LLM oder Hosted-API als Core-Voraussetzung.
5. Vollständige mathematische Fehlerfreiheit der Implementierung versprechen oder selbst nicht belegbare Semantik als PASS deklarieren.
6. Universelle Laufzeitausführung untrusted Code auf unsicheren Hosts ohne explizite Freigabe.
7. Ein proprietärer Zielkunde oder bestehendes Produkt als stillschweigende Referenzimplementierung.
8. Externe CI-Systeme organisatorisch kontrollieren; ihre Durchsetzung lässt sich nur via klaren Contracts und Integrationsprüfungen abgrenzen.
9. Automatischer Fehlerfix innerhalb des Checkers oder ein autonomes Agenten-Orchestrierungssystem.
10. Formale Design-Pattern-Pflicht ohne freigegebenen Projektvertrag.
11. Starre Pflichtverzeichnisstruktur, Git-Only-Workflow oder zwangsläufig eine bestimmte Konfigurationssprache.
12. Import historischer proprietärer Produktunterlagen in öffentliche Runtime-/Spec-Dependencies.

## 8. 100-%-Akzeptanz: präziser Produktbegriff
**Definition des strikten Freigabeziels:** alle verpflichtenden, im freigegebenen Requirement-Inventar enthaltenen und **nach autorisierter Applicability** anwendbaren Kriterien müssen durch gültige, aktuelle und ausreichend vertrauenswürdige Evidence verifiziert sein; es dürfen keine offenen Normkonflikte, Pflichtfehler oder fehlenden erforderlichen Prüfungen bestehen. Eine reduzierte Denominator-Zahl ist nur durch eine dokumentierte, autorisierte, revisionierte Scope-/Applicability-Entscheidung legitim. Der Checker muss beweisen, **was** er abgedeckt hat; unbekannte Pflichtfälle blockieren. Ein leeres Pflichtinventar ist nicht automatisch hundertprozentig erfüllt.

**Andere Policies** dürfen andere Risikoentscheidungen abbilden, dürfen aber keinen `strict 100% PASS` vortäuschen. P04 definiert Gate-Algebra, P03 Denominator und P08 Evidence-Trust im Detail. P01 legt ausschließlich das nicht aufweichbare Produktversprechen fest.

## 9. Drei Arten von Ungewissheit
**Norm-Ungewissheit:** Anforderung ist widersprüchlich, nicht autorisiert oder nicht hinreichend überprüfbar → Owner-Klärung. **Implementierungs-Ungewissheit:** Capability/Prüfplan/Beleg fehlt → transparentes `UNKNOWN`/`NOT_RUN`, kein PASS. **Umgebungs-/Trust-Ungewissheit:** Runner kann nicht sicher prüfen, Evidence ist nicht vertrauenswürdig oder Snapshot-Integrität ist unklar → `ERROR`/`UNKNOWN`, keine Freigabe. Die spätere Statusdetailspezifikation aus P04/P08 bleibt davon unberührt.

## 10. Abhängigkeiten und Portabilität
Das Produkt muss in lokalen Arbeitsverzeichnissen, archivierten Quellcode-Snapshots und per Adapter angebundenen Repo-/VCS-Quellen nutzbar sein. Unix/Windows/macOS sind **Zielumgebungen**, keine bereits getesteten Plattformen. Keine Programmiersprache ist grundsätzlich ausgeschlossen; ein Prüfumfang ist erst nach deklarierter Unterstützung tatsächlich verifizierbar. Daten können lokal gespeichert und exportiert werden, ohne Remote-Backend. Ein optionaler Hosted Consumer darf eigene Auth, Persistenz und Kostenmodelle besitzen, aber diese bleiben außerhalb des Checker-Cores und dürfen sein neutrales Daten-/Policy-Modell nicht verbiegen.

## 11. Fehler- und UX-Philosophie
Jedes Gate-Blocking-Ergebnis muss mindestens unterscheiden: **(a)** Codefehler, **(b)** Normkonflikt, **(c)** fehlende Prüfabdeckung/Capability, **(d)** Infrastruktur-/Sicherheitsfehler. Consumer erhalten valide maschinenlesbare Ergebnisse auch beim frühen Abbruch, soweit der Report selbst sicher erstellt werden kann. Fehlertexte müssen ohne Chat- oder Anbieterterminologie verständlich sein. Reports zeigen Fehlerursache und Beweislage, nicht nur eine rote Ampel. Sie enthalten keine erfundenen Dateipfade, Testausführungen oder Attestierungen.

## 12. Produktionsqualität, ohne Architekturtheater
Ein kleiner Codebase-Check benötigt keine erzwungene Vielzahl von Layers, separate Datenbank oder Eventbus. Je nach Projekt kann eine reine lokale CLI mit wenigen Ports genügen; bei großen Multi-Repository-Projekten können zusätzliche Verifier-/Runner-Adapter sinnvoll sein. Entscheidend ist die **logisch unabhängige Entscheidungssemantik** und die saubere Trennung zwischen read-only Prüfquellen, bewusst genehmigter Testausführung und der externen Korrekturinstanz. Yang darf für ein Projekt passende Designmuster vorschreiben; der Checker validiert lediglich explizit autorisierte Invarianten, nie einen globalen Pattern-Katalog.

## 13. Nutzerorientierte Journeys (verbindliche Zielzustände)
J01 Neues Projekt mit vollständig vorhandenem Test-/Prüfprofil: Code- und Spec-Revision erkennen, vollständig prüfen, PASS oder belegtes BLOCKED liefern.
J02 Inkomplette Implementierung: Grün laufende Teiltests bei fehlenden MUST-Anforderungen → Coverage-Blocker.
J03 Falsches Verhalten: Konkrete Abweichung → nachweisbezogene Repair-Payload → externer Fix → neuer Recheck → finales Voll-Gate.
J04 Widersprüchliche Norm: Nicht den Code spekulativ zurechtbiegen; Contract Owner muss revidieren.
J05 Nicht unterstützte Sprache/Capability: Transparente Blockade, alternative Adapter optional, kein vorgetäuschter PASS.
J06 Offline-Einzelentwickler: Lokaler, selbstständig gespeicherter Report ohne verpflichtendes Konto.
J07 Projekt mit mehreren Sprachen/Modulen: Keine künstliche Gesamtfreigabe durch bestandene Einzelkomponenten bei verletztem Cross-Vertrag.
J08 Untrusted Code: Kein ungefragtes Ausführen; unsichere Runner-Situation führt zu Blocker.
J09 Spec- oder Codeänderung nach PASS: alten Beweis nicht auf neue Revision übertragen.
J10 Menschlicher Reviewer statt KI: Gleiche Inhalte, gleiche Status- und Autoritätsregeln.
J11 Hosted/CI-Einbettung: Externe Plattform konsumiert Signal; keine Core-Abhängigkeit.
J12 Nicht-Git-Quelle: Manifestierter Workspace-Snapshot reicht als Provenienzquelle ohne VCS-Pflicht.
`PHASE_JOURNEYS.md` enthält die Abfolge, Fehlerzweige, negative Behauptungen und Freigabegrenzen zu allen zwölf Fällen.

## 14. Abnahmekriterien dieser Architekturphase
P01 ist abgeschlossen, wenn die zwölf P00-FND-Requirements jeweils einen normativen Abschnitt, positive und negative Architekturtests, Abhängigkeits- und Folgephasen-Grenzen besitzen; Systemstatus und Product Promise dürfen sich nicht widersprechen. Die Schemas müssen P01-eigene Metadaten valide beschreiben und keine P02-Datenmodelle vorzeitig normieren. Der Cross-Audit muss P00-Hash und den realen Dateiinhalt prüfen, nicht nur einen Namen. Dieses Kriterium ist unabhängig von einer tatsächlichen Implementierung.

## 15. Trace- und Änderungsregel
Ergibt eine spätere Phase eine notwendige Änderung der Produktversprechen oder Scope-Grenzen, darf sie P01 nicht stillschweigend überschreiben. Sie erstellt stattdessen einen versionierten Change Request an den P01-/P00-Owner; bis zur Freigabe bleiben inkompatible Arbeiten blockiert. Ein geänderter Spec-Contract in einem späteren Runtime-Check ist ein anderer Vorgang: er benötigt einen eigenen Owner-genehmigten Spec-Release und invalidiert die alte Normbindung, statt Altbeweise weiterzuverwenden.
