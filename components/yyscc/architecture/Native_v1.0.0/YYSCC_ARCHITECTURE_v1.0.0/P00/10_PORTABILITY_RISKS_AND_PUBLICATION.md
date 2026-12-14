---
id: yy.scc.p00.portability-risk
kind: architecture-decision-support
status: P00_BASELINE_FROZEN
version: 1.0.0
---

# P00 – Portabilität, Architekturentscheidungen, harte Risiken und Veröffentlichungsgrenzen

## 1. Unabhängigkeitsnachweis – was muss funktionieren?
Der minimal lauffähige Conformance-Checker muss in einem normalen lokalen Projekt mit vorhandenen, maschinenlesbaren Yin/Yang-Contracts und einem Quellcode-Snapshot arbeiten können. Der Quellcode darf in Rust, TypeScript oder beliebigen anderen Sprachen geschrieben sein, **sofern** für die benötigten statischen/dynamischen Prüfmethoden geeignete Adapter installiert und autorisiert sind. Fehlende Adapter sind klare `UNKNOWN`-/`UNSUPPORTED_CAPABILITY`-Blocker; der Framework-Core ist trotzdem nutzbar, um Spec-Baseline, Coverage, Report und Handoff auszuwerten.

Die universelle Core-Schnittstelle benötigt **kein** Abonnement, Benutzerkonto, Cloudprovider, Chatprotokoll, zentral gehosteten Service, Framework-Autorenserver, spezifisches Repo-Layout oder SDK des Autors. GitHub als angestrebter öffentlicher Veröffentlichungsort ist **kein Laufzeit-Dependency**. Das Framework darf selbstverständlich durch opt-in Adapter für beliebige Git-, CI-, IDE-, AI-, Repository- oder Infrastructure-Produkte erweitert werden. Produktkonkrete Adapter sind stets außerhalb der normativen Framework-Kernarchitektur zu halten.

## 2. Technische Kernwahl
Die Baseline entscheidet **Schnittstellen und Safety-Semantik**, nicht die konkrete Sprache des Checker-Cores. Für die spätere Implementierung stehen verschiedene Optionen offen:

| Architekturalternative | Vorteil | Risiko | Baseline-Entscheidung |
|---|---|---|---|
| Monolithische CLI mit eingebautem Analyzer | Einfaches Deployment | harter Sprach-/Runner-Lock-in | Nicht als Core-Pflicht; zulässig nur als konkrete Distribution |
| Pure Gate-Core + austauschbare Scanner/Runner | nachvollziehbare Entscheidung, Universalität | Adapter-API muss präzise sein | **bevorzugtes Schnittstellenmodell**, konkrete Klassen frei |
| Hosted SaaS als Primärarchitektur | zentrale Bedienung | Cloudzwang/Privacy/Abhängigkeit | abgelehnt als Mandatory Core |
| KI-zentrierte „alles versteht“ Verifikation | flexible Hypothesengenerierung | unsichere PASS-Beweise, Injection | nur optional Advisory, niemals harte Standard-PASS-Autorität |
| Deterministische Graph-/Hash-/Evidence-Pipeline | klare Referenzen, Revisionsschutz | verlangt eindeutige IDs/Normen | Kernanforderung, nicht konkrete DB |
| Full-Recheck bei jeder Änderung | starke Abschlussaussage | hoher Laufzeitaufwand | finale vollständige Pflichtabdeckung erforderlich; evidence-reuse nur bei nachgewiesener Gültigkeit |

## 3. Keine aus dem Nichts erfundene „100 % Semantik“
Selbst formale Methoden besitzen Voraussetzungen: Spezifikation muss vollständig, Modell/Messumgebung muss passend, Verifier muss vertrauenswürdig und Evidenz muss gültig sein. „100 %“ wird daher ausschließlich für `mandatory_coverage` auf der freigegebenen Pflichtmenge verwendet. Ein Compiler- oder AST-Success allein beweist keinen fachlich korrekten Workflow. Test-Coverage-Pässe ohne Negativfälle oder Invarianten reichen ebenso wenig. Wo die Beweiskette nicht existiert, **muss** der Checker blockieren. Die Blockade ist erwünschtes korrektes Verhalten, kein Anlass, den Vertrag zu schwächen.

## 4. Widerstand gegen Test-Gaming
Ein Coding-Agent könnte ein vorhandenes Testskript vereinfachen, Assertions entfernen, Testnamen fälschen, Negative Cases überspringen, unbekannte Pflichtfälle als N/A markieren, Sollwerte im generierten Test an den Code anpassen oder HTML-/JSON-Reports selbst „grün“ schreiben. Deshalb: Vertragsinventar und akzeptierte Testdefinitionen werden unabhängig vom zu testenden Code fixiert; Test-Laufreport und Runner-Trust werden geprüft; alle Pflichttests bleiben im Denominator; ein unverifizierter Nachweis ist `UNKNOWN`, nicht PASS.

## 5. Keine unnötige Architekturverschränkung
Die folgenden Abgrenzungen sind normativ:
- Yin/Yang-Autor/Generator erzeugt und autorisiert Vertragsstand, der Checker konsumiert ihn. **Keine** Rückmutation.
- Coding-Agent darf Quellen ändern und nimmt Handoff entgegen, aber er attestiert nicht allein seinen eigenen Erfolg.
- Test-/CI-Runner darf Testbeobachtungen produzieren, aber er trifft keine normative Gate-Entscheidung ohne vollständige Requirement-/Policy-Sicht.
- Optionaler KI-Reviewer darf Interpretationskonflikte vorschlagen, aber er überschreibt keine autorisierte Quelle.
- Der Gate-Kern prüft Evidenz und entscheidet, aber er führt nicht selbst den fremden Deployment-Prozess aus.

## 6. Self-Hosting, Deployment und Lizenz
**Distribuierbarkeit:** CLI/Library/Service sind mögliche Veröffentlichungsvarianten desselben neutralen Kerns. Die konkrete Open-Source-Lizenz, Copyright-Header, Contributor-Regeln, Third-Party-Licenses, SBOM und Security-Disclosure müssen **vor GitHub-Veröffentlichung** explizit vom Repository-Eigentümer bestimmt und geprüft werden. Diese Entscheidungen sind nicht stillschweigend aus einem alten Produkt-Archiv abzuleiten. Ein fehlender Lizenzentscheid ist ein **Publikations-Gate**, aber kein Beleg für eine unvollständige P00-Funktionsspezifikation.

**Privatmaterial:** historische Ökosystem-Archive dürfen als Quellen zur Planung dienen, sollen jedoch nicht blind ins Open-Source-Repository kopiert werden. Das vorliegende P00-ZIP enthält daher nur neue generische Spezifikation, synthetische Beispiele und eine Provenienz-/Audit-Metadatenliste.

## 7. Offene Risiken mit expliziter Zuständigkeit (keine P00-Funktionslücken)
| Risiko | Folgephase | Vorgeschriebene Behandlung |
|---|---|---|
| Sprache-/Runner-Capability fehlt für wichtige Vertragsklasse | P05/P06/P10 | unsupported bleibt UNKNOWN; Referenzadapter und Capability-Deckung nachweisen |
| Semantisch nicht formalisierbare Anforderungen | P02/P07 | Contract Owner klärt/fomalisiert, kein erratener AI-PASS |
| Extern bereitgestellter Testbeleg nur schwach vertrauenswürdig | P08/P11 | Trust-Level, Attestation oder verbotener Reuse explizit |
| Symlink/Race/TOCTOU bei Snapshot | P08/P11 | immutable snapshot + read-only execution + digest recheck |
| Sandbox auf Host nicht stark genug | P06/P11 | Capabilities blockieren oder Remote-Isolation bewusst auswählen |
| Externe CI ignoriert Checker-Ausgang | P10/P11 | Integrationsvertrag + Negative Test; keine unmögliche Totalgarantie |
| Public Open-Source-Release ohne gewählte Lizenz | Repo-Governance vor Veröffentlichung | Owner wählt und auditiert Lizenz; nicht als Feature-Scope inventarisieren |
| Verteilte/multi-environment Evidenz kann driften | P04/P08/P11 | Environment-Digest + Freshness-/Replay-Regeln und negative Testcases |

## 8. Warum P00 hier eingefroren werden kann
Die bestätigten Produktanforderungen, übergeordneten Sicherheits-/Schnittstellenentscheidungen, nicht erlaubten Kopplungen und Owner-Phasen sind vollständig konkretisiert. P01–P12 müssen diese normativ vertiefen und ausformulieren; das ist **geplanter Architekturfortschritt**, kein in P00 verschwiegenes Feature. Dokumentations- und Schema-Audit dürfen nicht als bereits vorhandene Laufzeit-Software ausgegeben werden.
