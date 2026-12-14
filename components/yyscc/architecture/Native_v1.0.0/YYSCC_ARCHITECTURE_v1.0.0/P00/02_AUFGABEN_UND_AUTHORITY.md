---
id: yy.scc.p00.sources
kind: authority-register
status: P00_BASELINE_FROZEN
version: 1.0.0
---

# P00 – Quellenlage, Autorität, Konfliktbereinigung

## 1. Tatsächliche geprüfte Eingangsbestände
- `01_Yin_Yang_Spec_to_Code_Conformance_Check.zip`: 12 Dateien (1 Auftrag, 8 Bestandsdokumente, 3 historische Ökosystem-SSoT), aus der Unterhaltung verfügbar und im Container auf Dateiintegrität geprüft.
- `Archive(1).zip`: zuletzt identifiziertes breites Knowledge-Base-Archiv vom 30.10.2026; ZIP-Inhaltsverzeichnis programmatisch ausgewertet, Framework-Teil extrahiert und die 8 primären Quellen byteweise auf Überschneidungen verglichen. **Nicht jede fremde Produktdatei im Archiv wurde semantisch auditiert**, da sie nicht zum Framework gehört.
- `02_Context_Memory_Remote_Access_MCP_API.zip` und `03_Integrated_Framework_Application.zip`: getrennte, optionale Framework-Nachbarkontexte als Abgrenzungsprüfung; ihre Features und Adapter gehören nicht automatisch in diesen Checker.
- **Aktuelle Chatentscheidungen:** explizite Unabhängigkeit des Frameworks von ALLZY/Ownzy, Checker als nachgelagerter Code/Spec-Prüfer, striktes Default-Gate, Agentenrückmeldung, Exporte, Recheck, Cross-Contracts, Evidence-Integrität, Sandbox, Loop-Guard, Phasenplan P00–P12. Deren Zustimmung ist in dieser P00 maßgeblich.

## 2. Autoritätsskala
| Rang | Quelle | Zulässige Nutzung |
|---|---|---|
| A0 | Explizite, neuere Nutzerentscheidungen im vorliegenden Chat | Vorrang bei Projektgrenzen, Pflichtfunktionen und Gate-Philosophie |
| A1 | Diese nach Cross-Audit bestätigte P00-Baseline | Normativ für alle P01–P12-Teilaufträge |
| A2 | Generische Yin/Yang- und Framework-Prinzipien aus den Bestandsdokumenten | Übernahme nur, wenn unabhängig und nicht durch A0/A1 überholt |
| A3 | Historische Conformance-Future-Skizze | Inspirationsquelle; kein Beweis für implementierte Features oder Verpflichtung zu bestimmten Werkzeugen |
| A4 | Ökosystem-Produkt-SSoT und Commercial-Regeln | Historische Kontextreferenz; **keine normative Anwendbarkeit auf Open-Source-Checker** |
| A5 | Neue externe Annahmen, Tools und Beispiele | Nicht autoritativ ohne Nachweis/Abnahme |

## 3. Konfliktentscheidungen (verbindlich)
| Konflikt | Beschluss | Konsequenz |
|---|---|---|
| Legacy-Auftrag verlangt internes ALLZY-Tool mit fixer Repository-Domäne | Checker ist generisches selbstständiges Framework-Modul | Keine ALLZY-Namespace-, Backend-, Domain-, Asset-, Tarif- oder Harness-Voraussetzung |
| Legacy-Future spricht von Rust/TypeScript und Wire | Sprachen/Runner sind Beispiele, nicht Pflicht | Capability-Adapter statt fest eingebauter Produktintegration |
| Legacy-Auftrag verlangt spezifischen Python-Script-Pfad | Allgemeine CLI-Contract-Oberfläche; Implementierungssprache später frei | Kein `scripts/check_conformance.py` als normative Schnittstelle |
| Legacy-Auftrag fordert Fidelity-Anbindung | Kein proprietärer Quality-Service im Core | Freie CI-/Evidence-/Report-Adapter; externe Consumers können integrieren |
| Legacy-SSoT fordert 10 ALLZY-Domänen, Preise, Keys und Data Ownership | Endnutzer-Produktvertrag ist keine Framework-Regel | Diese Angaben nie in Core-Validierungen aufnehmen |
| Ältere Metadaten nennen `06_Framework` und `Current` | Historische Kennzeichnung, keine aktuelle Runtime-Wahrheit | Nicht als kanonischen Framework-Pfad oder als Implementierungsnachweis übernehmen |
| Alter „Genesis/Final Freeze“-Auftrag vermischt Prozessschritte | P00 ist **Scope-/Architecture Baseline**; P01–P12 entwickeln die endgültige Architektur; Yin/Yang-Ableitung folgt später | Prozessphasen und Dokumentationsphasen nicht vermischen |
| Frühere Texte suggerieren absolute 100 % Code-Korrektheit | Gate prüft 100 % der gefrorenen Pflichtkriterien mit zulässiger Evidenz, nicht alle denkbaren Fehler | Standard `strict`; fehlende/unsichere Evidenz blockiert |
| Allgemeine Yang-Beispiele setzen FC/IS teils voraus | Adaptive Pattern-Selection ohne künstliche Pflichtstruktur | Prüfer verifiziert nur gewählte normative Architekturentscheidung |
| Metadatengraph wird teils auf fixes Dateiziel/Produktsystem bezogen | Exportierbare relationale/graphartige Referenzen unabhängig von DB/Dateipfad | Stable IDs + typed edges; JSON/Dateien oder andere Backends frei |
| KI-Review als Teil der Prüfpipeline | KI ist optionale Review-Capability ohne alleinige Gate-Autorität | Kein LLM-Text kann einen unerfüllten Pflichtvertrag zu PASS machen |
| Legacy beschreibt automatisches Testfall-Erzeugen und Ausführen | Generierung nur als optionaler Vorschlag, Testausführung nur explizit freigegeben und isoliert | Keine automatische Einschleusung unbestätigter Tests in Evidence |
| Unspezifizierter Code als pauschaler Verstoß | Geltungsbereich & Closed-World-Regel explizit | Unreferenzierte Stelle zunächst Findings, FAIL nur bei dokumentiertem Verbot |

## 4. Was aus bestehenden Framework-Dokumenten erhalten bleibt
- **Genesis → Segmentierung → Modularisierung → Yin/Yang → Implementierung → Verification:** Prozess und Quellen-Hierarchie, ohne alten Produktbranding-Zwang.
- **Yin und Yang ergänzen sich:** menschliche Absicht versus formalisierte Regeln; Englisch für maschinenlesbare Identifier und kompatible Schemafelder.
- **Yin/Yang Trace Map:** Domain rule, Workflow, Data, Permission, Security und Out-of-Scope brauchen nachvollziehbare technische Entsprechung.
- **Yang-Vollständigkeit:** Schemas (Config, State, Input, Result wo anwendbar), Decision Matrix, Idempotenz, Errors, Tests, Audit, Trace, Preflight, Handoff; kein unvollständiger Yang-Compact-Ersatz.
- **Keine erfundenen Entscheidungen:** Open Questions und Contract Gaps bleiben Blocker bis zur autorisierten Klärung.
- **Docs-first:** Bei Verhalten-/Contract-Änderung erst autorisierte Yin/Yang-Revision, dann Code und Reverification. Triviale nichtvertragliche Formatänderungen dürfen scoped bleiben.
- **Adaptive Implementation Pattern:** kleinste sichere Struktur, FC/IS nur wenn passend, keine unnötigen Schichten.
- **Deterministischer Metadata Graph:** eindeutige IDs, kontrollierte Beziehungen, klare Quelle und Stand; Vektor-/KI-Retrieval optional, aber niemals beweisende Autorität.
- **Privacy:** keine Secrets in Context, Reports, Logs oder Handoffs; explizite Redaction und kein unbeabsichtigtes Network-Egress.

## 5. Herkunftsnachweis und Fortschreibbarkeit
Das Register `SOURCES/source_manifest.json` enthält Pfade, Byte-Längen, Hashes, historische Übereinstimmungen und Nutzungsentscheidungen. Die in `Archive(1).zip` enthaltenen sonstigen Produkt- und Commercial-Dokumente wurden **nicht** als Framework-Verträge importiert. Die Quelldateien selbst sind nicht Teil des öffentlich nutzbaren P00-ZIP; stattdessen werden relevante universelle Regeln in eigenen Worten als normative generische Contracts formuliert. Bei späterer Quelländerung: Version, Diff, Authority-Wertung und betroffene Requirement-IDs protokollieren.

## 6. Source-of-Truth-Verhalten bei Unklarheit
Fehlender Quelltext, inkompatible normative Revision, widersprüchlicher Datentyp, unspezifizierte Sicherheitsgrenze oder unbestätigter Ausnahmefall ergibt `SPEC_CONFLICT` beziehungsweise `SPEC_GAP`. Solche Lücken dürfen weder von einem Agenten durch Interpretation geschlossen noch durch stumme Defaultwerte als PASS behandelt werden. Es findet ein separater **Spec Change Process** statt: Issue → zuständiger Owner → dokumentierte Entscheidung → neue Spec-Revision/Manifest-Hash → neues Gate.
