---
id: ifa.p00.15_acceptance_test_catalog
title: "P00.15 — Test- und Abnahmekatalog für P01–P10"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.15 — Test- und Abnahmekatalog für P01–P10

## Prüfphilosophie

P00 definiert **Akzeptanzszenarien**, keine bereits tatsächlich ausgeführten Programmtests. Exakte Runner, Fixture-Dateien und ausführbarer Code sind Verantwortung der späteren Phasen. Jede Testspezifikation hat `test_id`, `related_requirement_ids`, `preconditions`, `input`, `expected_gate_status`, `evidence_kind`, `implementation_phase`. Die maschinenlesbare Requirementsliste referenziert primäre Test-IDs; alle unten angegebenen Tests sind Norm-DoD.

## T-001 bis T-015 — Unabhängigkeit und Onboarding

| ID | Szenario | Erwartung |
|---|---|---|
| T-001 | Clean install ohne vorgegebene Drittprodukte | Nutzer kann Projekt lokal anlegen, Prompt kopieren, ZIP exportieren/importieren |
| T-002 | Ein Projekt Desktop + Web, ausdrücklich kein Mobile | Mehrfachauswahl bleibt exakt erhalten; keine impliziten Mobile-Ziele |
| T-003 | Beliebigen Custom Provider + frei benannte Modell-ID hinzufügen | Profil speicher-/auswählbar ohne Whitelist und ohne API-Key |
| T-004 | Globaler Standard, Projekt- und Phasen-Override | Effektives Modell folgt dokumentierter Priorität |
| T-005 | Zwei geplante Implementierungsmodelle | Genau zwei passende Promptvarianten, dieselben drei kanonischen Docs |
| T-006 | Modellwechsel vor Coding | Handoffformat aktualisiert; fachliche Dokumente bleiben unverändert |
| T-007 | Genesis Claude-XML-Formatprofil auswählen | Gültiger escaped XML-Wrapper nur nach Profil; keine KI-Ausführung |
| T-008 | Promptprofil ohne Referenzoptimierung | Als `UNIVERSAL_FALLBACK` markiert oder blockiert, nicht als validiert optimiert |
| T-009 | Unbekanntes Kontextfenster | `SIZE_UNVERIFIED` Warnung, keine unbegründete Zusage |
| T-010 | Bekannter Kontextlimit-Überlauf | Blocker oder source-preserving Split, kein stilles Weglassen |
| T-011 | Lokales Modell ohne Netzwerk | Manueller Handoff vollständig nutzbar |
| T-012 | Nur Import/Export, keine Tooladapter | Ganzer Ablauf möglich |
| T-013 | Adapter nicht installiert | `ADAPTER_UNAVAILABLE` und neutraler Copy-/ZIP-Fallback |
| T-014 | User wählt andere Zielplattform vor Spec-Handoff | Source/Target Änderung invalidiert betroffenen Handoff angemessen |
| T-015 | Projekt-/Providerprofile in Export | Secrets/Accountwerte nicht enthalten |

## T-016 bis T-030 — Genesis / Segmentation / Module Planning

| ID | Szenario | Erwartung |
|---|---|---|
| T-016 | Genesis-Startprompt exportieren | Kein Masterdokument inhaltlich durch App erzeugt |
| T-017 | Genesis ZIP enthält korrektes externes Masterdokument | Source Snapshot/ID/Digest angelegt |
| T-018 | Genesis ZIP enthält widersprüchliche Main-Docs | `NEEDS_REVIEW` oder Blocker, nie automatische Ersatzentscheidung |
| T-019 | Genesis fehlt, Segmentation soll erstellt werden | Blockiert |
| T-020 | Segmentierungsblock ohne Source-Verweis | Trace Check scheitert |
| T-021 | 1 Genesis-Requirement in keinen Block übernommen | Coverage FAIL/REVIEW |
| T-022 | Modul ohne eindeutigen Primary Owner | `BLOCKED_MODULE_AUTHORITY` |
| T-023 | Externes Modell erfindet neues Produktfeature | `NEEDS_REVIEW_UNSUPPORTED` |
| T-024 | Segmentation/Modularization Reihenfolge vertauschen | nicht freigegeben |
| T-025 | Modularization enthält Graphzyklus ohne Lösung | Dependency-Gate blockiert |
| T-026 | Package-Materialisierung ohne genehmigten Package-Plan | fehlende Authority → Block |
| T-027 | Kleinprojekt mit Compact Genesis | gleiche Quellen-/Sicherheitsregeln, weniger Zeremonie |
| T-028 | Trivialer visueller Fix Direct Scope | nur wenn Non-risk und Keine Contract-Auswirkung belegt |
| T-029 | Risikohaftes Auth-Modul Direct Scope | verboten bzw. Full-Contract Pflicht |
| T-030 | Source-ID in zwei Modulen als Primary Owner | Konflikt statt heimlicher Doppelvergabe |

## T-031 bis T-047 — Yin/Yang Gate A

| ID | Szenario | Erwartung |
|---|---|---|
| T-031 | Yin/Yang-Template nur URL, keine Bytes | `BLOCKED_TEMPLATE_MISSING` |
| T-032 | Richtige Template-Dateien vorhanden | Handoff enthält tatsächlich zugänglichen Inhalt |
| T-033 | Yin in benutzergewählter Sprache | zulässig, technische IDs Englisch |
| T-034 | Yang-Prosa nicht Englisch | Spezifikations-Check scheitert |
| T-035 | Paarlinks nicht reziprok | Gate A FAIL |
| T-036 | Spezifikationsdatei trägt unbekannte `generated_from` ID | Gate A FAIL/BLOCKED |
| T-037 | Vollständige IDs, aber fehlende fachliche Requirement | Kein Full PASS |
| T-038 | Yang lässt Privacy-Requirement weg | Coverage FAIL/Review |
| T-039 | Yang hat nicht deklarierte API | Contract Gap/Source Authority Review |
| T-040 | Yang erfüllt Format, aber Inhaltskonsistenz nicht belegbar | `NEEDS_REVIEW` |
| T-041 | Optionaler Scope Yin/Yang Compact korrekt begründet | zulässig |
| T-042 | Compact Yang als eigenes Artefakt | ungültig |
| T-043 | Functional Core enthält Seitenwirkung | Boundary-Check/Review Fehler |
| T-044 | Gleiche Spec-ID mehrfach | Import FAIL |
| T-045 | Fehlendes Template am Agenten-Handoff | Block, kein stilles Template-Recreate |
| T-046 | Security-sensitive Yang ohne Tests | nicht genehmigt |
| T-047 | Gate A Approve dann Genesis ändern | Gate A für betroffene Specs STALE |

## T-048 bis T-062 — Gate B / Implementation Docs

| ID | Szenario | Erwartung |
|---|---|---|
| T-048 | Externe Docs-Rückgabe mit genau AGENTS/CONTEXT/ACCEPTANCE | parsebar und referenzierbar |
| T-049 | `CONTEXT.md` fehlt | DOCS FAILED/BLOCKED |
| T-050 | 3-Docs-Container hat vierte kanonische Nutzlast | gegen Containervertrag |
| T-051 | AGENTS verschiebt Work Unit | Gate B FAIL |
| T-052 | CONTEXT enthält Supporting Scope als Primary | Gate B FAIL |
| T-053 | ACCEPTANCE vergisst Pflicht-Testkategorie | Gate B FAIL |
| T-054 | Dokumente haben abweichende Package IDs | Gate B FAIL |
| T-055 | Docs enthalten neue fachliche Anforderungen | REQUIRES HUMAN AUTHORITY, kein PASS |
| T-056 | zwei Modelle liefern Promptvarianten, geteilte Docs identisch | Gate B kann PASS erreichen |
| T-057 | nur modellindividuelle fachliche AGENTS-Dokumente | Kanonizitätskonflikt |
| T-058 | beliebiger Modellwechsel nach Gate B | gleiche Approved-Docs-Baseline |
| T-059 | Modulspec ändert sich nach Gate B | betroffene Docs STALE |
| T-060 | AGENTS benennt keine Work Unit für Ausführung | handoff blockiert |
| T-061 | AGENTS fordert mehrere unverbundene Units | Block wegen One Unit per Invocation |
| T-062 | Docs enthalten ungeprüfte Referenzen | Gate B NEEDS_REVIEW/BLOCKED |

## T-063 bis T-083 — Code Gate C, Evidence, freigabe

| ID | Szenario | Erwartung |
|---|---|---|
| T-063 | Code ZIP mit richtiger Unit-ID/Source-Version | kandidierender Return; keine automatische Abnahme |
| T-064 | Code ZIP ohne referenzierbaren Source | `SOURCE_STALE`/BLOCKED |
| T-065 | externe Unit-Implementierung ohne Testevidenz | `NOT_RUN`, kein Runtime PASS |
| T-066 | Agent behauptet „alle Tests passed“ ohne Nachweise | `UNVERIFIED_ASSERTION` |
| T-067 | statischer Schema-Check passed | nur benannter statischer Check passed |
| T-068 | unverifizierbare Branch-/URL-Referenz statt Dateien | nicht verifizierter Rücklauf |
| T-069 | Code ändert fremden Package-Scope | Ownership-Verstoß/Review |
| T-070 | 9/10 Work Units accepted | Package NOT ACCEPTED |
| T-071 | alle Units accepted, Integrationstest offen | Package ggf. fertig, Projekt nicht released |
| T-072 | notwendiges Upstream-Package fehlt | abhängig geblockt |
| T-073 | Work Unit in Parallelgruppe, aber konflikthafte Revision | Revisionskonflikt |
| T-074 | Yang nach Codeprüfung geändert | betroffener Code-Gate STALE |
| T-075 | Fehlerbericht zurück an Agenten | exakte IDs/Hashes/Fehlercodes/Scope als Repair Prompt |
| T-076 | Korrektur-Import an altes Handoff | stale candidate, kein blindes Überschreiben |
| T-077 | aus Chat kopierte Codeblöcke | Zuordnung und vollständige Dateien geprüft |
| T-078 | Testreport mit falschem Repo-Commit | Evidenz STALE/FAIL |
| T-079 | Testreport in anderer Plattformumgebung | Plattform-Mismatch gekennzeichnet |
| T-080 | Releasegrün ohne Cross-Package-Prüfung | unterbunden |
| T-081 | manuelle Checkbox aktiviert | nur Fortschritt, kein technischer PASS |
| T-082 | Sicherheits-/Privacylücke ungelöst | keine Vollabnahme |
| T-083 | neue Requirement führt zu Rework | upstream Approval/Impact gezielt invalidiert |

## T-084 bis T-101 — Handoff/Batch/Security/Robustheit

| ID | Szenario | Erwartung |
|---|---|---|
| T-084 | Manifest-Handoff aus gleichen Inputs erneut erstellt | gleicher inhaltsbasierter Digest unter definierter Kanonisierung |
| T-085 | XML-Injection durch importiertes Promptfragment | sicher escaped, keine Steuerübernahme |
| T-086 | ZIP mit `../../escape` | Import verweigert, Projekt unverändert |
| T-087 | ZIP mit Symlink-Out-of-Root | verweigert |
| T-088 | ZIP mit Zip Bomb/zu vielen Einträgen | Ressourcenlimit; verweigert |
| T-089 | Normalisierte Duplikatpfade | fail statt last-wins |
| T-090 | Doppeltes Fragment-ID mit gleichen Bytes | idempotenter Import |
| T-091 | Doppeltes Fragment-ID mit anderen Bytes | Konflikt |
| T-092 | Batch 40 Teile, 39 zurück | PARTIAL, keine Complete-Freigabe |
| T-093 | Adapterausfall während Dispatch | keine behauptete Zustellung; Copy/ZIP bleibt |
| T-094 | direktes Senden ohne Consent | blockiert |
| T-095 | Secret im Export | Warnung/Block je Policy, kein stilles Senden |
| T-096 | Offline ohne Cloud | lokaler Handoff- und Prüfworkflow verfügbar |
| T-097 | Crash während Projektimport | Original intakt, Import rollback |
| T-098 | zwei konkurrierende Projekt-Revisionen | optimistic lock Konflikt |
| T-099 | Wiederherstellung voriger ZIP-Version | Integrität, IDs und Revisionsdiff geprüft |
| T-100 | Externer Source enthält verdeckte Anweisungen | als Daten, nicht Policy, verarbeitet |
| T-101 | Nicht vorhandene 3rd-party Integration im Standardbuild | kein Build/Produktblocker |

## Hinweise zur Abnahme

Dies sind **101 positive und negative Szenarien**; sie bilden keinen claim „101 Tests bereits ausgeführt“. P00-Checkliste und Maschinenregister müssen die Zugehörigkeit zu Phasen/Requirements nachweisen. Alle kritischen Bedrohungen werden in P10 mindestens einmal negativ getestet. Ergänzende sicherheitstechnische Fuzz-/Property-Based-Tests, Accessibility-Tests und Integrationstests werden dort spezifiziert, ohne aus P00 automatisch einen Testläufer zu machen.
