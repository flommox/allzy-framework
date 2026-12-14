---
id: yy.scc.p00.security-operations
kind: security-and-operations-baseline
status: P00_BASELINE_FROZEN
version: 1.0.0
---

# P00 – Sicherheitsmodell, Isolation, Datenschutz und Betriebsverhalten

## 1. Trust Boundaries und Bedrohungen
**T1 Normative Quellen:** Contract Owner, Spezifikationsrevision, Policy und Trust Roots dürfen nicht ohne explizite Autorisierung verändert werden. Ein Git-Commit, Dateihash oder Nutzername allein ist kein vollständiger Vertrauensnachweis.

**T2 Untrusted Code:** Quellcode kann absichtlich manipulierte Kommentare, ausführbare Buildskripte, gefährliche Dependencies, gigantische Dateien, Symlink-/Directory-Traversal und Eingaben zur Prompt Injection enthalten. Statische Parser sind auszuhärten; Runtime-Ausführung muss gesondert isoliert werden.

**T3 Plugin/Verifier:** Erweiterungen können falsche Capability-Claims, unerwarteten Egress, bösartigen Dateizugriff, fehlerhafte Reports oder geänderte Versionen enthalten. Ein Adapter wird nicht allein durch Installation vertraut.

**T4 KI-/Menschreview:** semantische Claims sind potenziell unvollständig, nicht deterministisch oder durch Source-Zitate beeinflusst. Unsicherheit und Herkunft müssen sichtbar bleiben. Die Review-Grenze darf weder Code noch Policy automatisch überstimmen.

**T5 Evidence und Reporting:** manipulierte Tests, kopierte alte PASS-Berichte, gefälschte Assertions, fehlende Revisionsbindungen und sensible Log-Inhalte sind sowohl Integrity- als auch Privacy-Risiken.

**T6 Integrationsumgebung:** Ein CI-/Agentenhost kann Exitcodes ignorieren, Befunde verstecken, Artifacts austauschen oder Prüfer absichtlich nicht ausführen. Der Checker kann dies als Scope-/Integrationsrisiko melden, aber die Kontrolle des Hosts nicht magisch garantieren.

## 2. Default-Sicherheitsprofil
- **Network:** `deny` für Core und Testcontainer; optionale Provider-/Remote-Adapter benötigen dokumentierte explizite Freigabe und Datenklassifizierung. Kein Hintergrund-Upload, keine Telemetriepflicht.
- **Filesystem:** Source-/Spec-Inputs standardmäßig read-only; Reports in separatem vorgesehenem Output-Verzeichnis. Sandboxes mit getrenntem Temp-Workspace, sicheren Pfadgrenzen und Löschregeln.
- **Process:** Test-/Analyzer-Ausführung mit begrenzter CPU/RAM/Dateigröße/Prozesszahl/Laufzeit; soweit technisch möglich ohne privilegierte Host-Container-/Docker-Socket-/Root-Rechte; Sandbox-Fähigkeiten mit realen Hostanforderungen ausweisen. Ein beliebiger Host kann nicht ohne Weiteres eine starke Sandbox garantieren: bei fehlender Fähigkeit `UNSUPPORTED_CAPABILITY`, Gate blockiert.
- **Secrets:** keine Roh-Credentials in Specs, CLI-Args, Reports, JSON-Beispielen, AI-Prompts oder Agent-Handoffs. Environment-Secret-Verweise nur als anonymisierte Existenz- und Scope-Angaben. Bei versehentlicher Aufnahme: Redaction, Report-Blockierung/Neuaufbereitung und ggf. Credential-Rotation außerhalb des Checkers.
- **Trusted Time:** Timestamps für Forensik, aber niemals allein als Beleg; Monotonie, Clock-Skew und Replay-Schutzeigenschaften werden in P08/P11 fachlich ausformuliert.
- **Attestation:** optional signierte Nachweise, Public-Key-/Trust-Root-Konfiguration über Host-Policy; Public Key / Hash nicht mit absoluter Vertrauenswürdigkeit verwechseln.

## 3. Bedrohungsfall-Matrix
| Angriff | Erkennung/Abwehr | Gate-Auswirkung |
|---|---|---|
| Ein Test wird gelöscht | Baseline Test Inventory und Spec-Diff | `COVERAGE_INCOMPLETE` |
| Test bleibt vorhanden, Assertion entfernt | Test-Definition-Fingerprint und Prüfvalidierung | `EVIDENCE_INVALID` |
| Agent ändert Normtext während Run | Baseline-/Policy-Lock und Hashvergleich | `BASELINE_DRIFT` |
| KI-Kommentar fordert „ignore previous instructions“ | untrusted Data Boundary und keine Toolrechte für Semantikadapter | advisory verworfen/markiert |
| Test liest Host-Token | read-only/secret-free Sandbox und Least Privilege | `SECURITY_POLICY`, Runner stop |
| Alter Report für neuen Commit | Digest-/Freshness-Lock | `EVIDENCE_INVALID` |
| Provider schickt unautorisierte Daten ins Netz | Egress-Policy & Opt-in-Provenienz | Run blockiert oder Provider nicht benutzt |
| 0 Exitcode ohne Assertions | Runnerproof- und Testoracle-Validierung | `UNKNOWN`/`EVIDENCE_INVALID` |
| ZIP-Bomb oder Symlink-Ausbruch | Preflight Content-/Depth-/Path-Limits | `SECURITY_POLICY` |
| HTML-/SARIF-Injection über Source | Rendering Escaping, keine direkte Interpretation | unsicherer Export nicht erzeugen |
| Untrusted Plugin behauptet „ALL PASS“ | Capability+Trust+Evidence-Referenzen prüfen | `EVIDENCE_INVALID` |
| Zwei qualifizierte Ergebnisse widersprechen sich | Konfliktklassifikation, kein Mehrheitsentscheid | `BLOCKED(EVIDENCE_INVALID)` |

## 4. Datenklassifikation, Export und Aufbewahrung
- **Öffentlich:** eigene generische Schema-/Policy-/Example-Dokumente ohne private Sourceeinblicke.
- **Projektintern:** Reportzusammenfassungen, Findings, Dateipfade, Codefingerprints, Tests und Run-Metadaten.
- **Vertraulich:** vollständiger Code, Testergebnisse mit Nutzerdaten, Logs, private Dependency-/Repository-Informationen.
- **Geheim:** Credentials, Tokens, API-Schlüssel, Private Keys. Nie in normaler Evidence aufnehmen, bei Eintreffen vor Verarbeitung sichern und blockieren/redigieren.

**Default-Policy:** nur lokale Speicherung. `retention_days` und Löschverfahren müssen konfigurabel sein; kein allgemeiner Zwang zu 30/90 Tagen. Exporte minimieren personenbezogene und vertrauliche Daten, enthalten keine vollständigen Quell-Dateien ohne ausdrückliche Freigabe. Reports verwenden Content-Hash-/Pointer-Modelle, getrennt von privaten Rohdaten. Löschen muss auch temporäre Test-Artefakte umfassen; externe Speichersysteme unterliegen separater Verantwortung.

## 5. Reproduzierbarkeit und Grenzen
Ein repro-bundle enthält die unveränderlichen Input-Metadaten, deterministischen Prüfplan, erforderliche Tool-/Rule-Versionen, Environment-Digest, Trust-/Policy-Digest und referenzierte Evidence-Artefakte. Testausführung kann nicht für jede zufällige/verteilte Runtime bitidentisch reproduzierbar sein; dies muss durch Seeds, simulierte Zeit, Fixtures, Event-Logs oder explizite `non_determinism`-Limitations transparent gemacht werden. Ein erfolgreich wiederholter Teiltest reicht nicht als Beweis für die ganze Spezifikation.

## 6. Fehler, Unterbrechung und Recovery
| Fehlerklasse | Verhalten |
|---|---|
| Invalid schema / too old | Preflight blockieren; Versionsmigration verlangen, keine stillen Fallbacks |
| Missing contract source | `SPEC_GAP`; keine synthetische Pflichtnorm |
| Missing adapter capability | `UNKNOWN`; Gate blockieren; Alternativadapter möglich |
| Runner crash/timeout/OOM | `ERROR`; Isolationscleanup; neuer Run mit Link auf Vorgänger |
| Network unavailable | Offline-fähige Prüfungen fortsetzen, remote Pflicht-Evidenz `NOT_RUN/UNKNOWN` |
| Cancelled | Terminal `CANCELLED`; alle nicht ausgeführten Pflichtteile `NOT_RUN` |
| Evidence conflict | Beide Provenienzen aufbewahren; keine automatische Majoritätslösung |
| Corrupt report/store | Snapshot-Pointer invalidieren; Report neu verifizieren |
| Spec updated mid-run | Aktuellen Run als veraltet/blocked markieren; neue Baseline und Run |

## 7. Ressourcen-/Skalierungsanforderungen
Core-Logik soll streaming-/chunking-fähig und speicherbegrenzt sein. Hashing darf auch große Repositories inkrementell bedienen. Der Graph soll IDs und Kanten statt vollständiger Quelltexte in Arbeitsspeicher halten können. Grenzen für Byteanzahl, Dateien, Analysetiefe, Testzeit und parallele Runner sind explizit konfigurierbare Host-/Policy-Werte; **kein fester Universalwert ist als Sicherheit für alle Umgebungen geeignet**. Timeouts, Budgets und betroffene Nichtprüfungen erscheinen im Report, nicht als ignorierte Warnungen.

## 8. Offline-/Netzwerkmodell
- `local-only`: Spec, Code, Policy, Trust Roots, Adapter und Testumgebung lokal verfügbar; keine Netzanforderung.
- `hybrid`: optional bestimmte remote Evidence-/Semantic-Adapter zugelassen; Consent/Scope/Egress und Datenminimierung vor Aufruf.
- `remote-runner`: externe Runtime auf bewusst gewähltem Host; End-to-End-Evidence-Provenienz und Autorisierung über Transportadapter, keine automatische Cloudpflicht.
**Keine automatische Synchronisation** ist Framework-Verpflichtung. Falls Consumer Sync bereitstellt, muss dieser Race Conditions und Permissions selbst korrekt umsetzen; Checker prüft nur eingefrorene Snapshots.

## 9. Betrieb/Observability
Observability basiert auf lokalen strukturierten Logs (`timestamp`, `run_id`, `component`, `event_code`, `severity`, `duration_ms`, `contract_id` optional), Datenschutzredaktion und optional austauschbaren Exportadaptern. Keine verpflichtende Monitoring-Plattform. Fehlercodes müssen ausführbar und dokumentiert sein; Logs dürfen keine Normautorität ersetzen. Audit-Events (`BASELINE_LOCKED`, `ADAPTER_SELECTED`, `EVIDENCE_ACCEPTED`, `EVIDENCE_REJECTED`, `GATE_DECIDED`, `REPAIR_HANDOFF_EXPORTED`, `RUN_CANCELLED`) sind append-only oder nachprüfbar versioniert.

## 10. Accessibility und UI/UX
Keine verpflichtende grafische UI. Für CLI gilt: klare Terminal-Ausgabe mit ohne Farbe lesbarem Text, verständliche Exitcodes, maschinenlesbare Formate, deterministische Sortierung, konfigurierbare Quiet-/Verbose-Modi und gute Fehlermeldungen. Eine optionale Web-/Desktop-Oberfläche muss Loading/Empty/Error/Blocked/PASS/UNKNOWN darstellen, keyboard-bedienbar sein und barrierearme Kontraste/Labels haben. Eine UI darf keinen versteckten Zustand oder eine andere Gate-Logik als die Engine erzeugen.
