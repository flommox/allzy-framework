# P05 – Handoff And Dependencies


## Normative Inputs
- P00: `adapter-descriptor`, `finding`, `evidence-manifest`, `verification-request`, Contract-Anker und Gate-Enum.
- P01: öffentliches unabhängiges Framework und Contributor-/Consumer-Grenzen.
- P02: `spec-manifest`, `yang-obligation`, `verification-profile`, `baseline-lock`, Pattern-Geltung.
- P03: `coverage-plan`, `capability-map`, `trace-graph`, vollständiger Pflichtnenner.
- P04: `stage-plan`, `preflight-assessment`, `criterion-verdict`, Error-Taxonomie und Gate-Endentscheidung.

## Exakter Handoff pro Nachfolgephase
**P06 Runtime:** Welche statisch nicht prüfbaren Aspekte als dynamische Tests nachgewiesen werden müssen; unaufgelöste Runtime-Middleware, Timing, I/O, Race und tatsächliche Serializer-Verhalten dürfen nicht statisch grün werden. P06 darf keine neue P05-Proof-Klasse ohne versionsgesteuerte Contract-Änderung erfinden.

**P07 Semantic/Cross:** Normative Spec-Gaps, sprach-/toolübergreifende Bedeutung, symbolische Review-Hinweise und Cross-Modul-Verträge; P05 darf keinen LLM-Review als Source-Proof verkaufen.

**P08 Evidence:** Artifact Digest, Issuer-Trust, Freshness, Attestation, Manipulationsschutz, Cross-Run Konflikte, Provenienz der Analyzer-Plugins und Lock-Konsistenz. P05 darf keinen selbst-signierten Bericht als glaubwürdigen Beweis akzeptieren.

**P09 Repair:** Exakte an P00 Finding angepasste statische Fehlermeldungen, belegte Source-Locations, notwendiger Recheck, keine eigenen Code-/Spec-Mutationen.

**P10 CLI/Exports:** Portables P05 Batch-/Report-Schema, optionale SARIF-Standorte, CLI-/CI-Ausgabe mit P04-Gate als einziger Release-Autorität.

**P11 Security:** sichere Parser-/Compiler-/Plugin-Ausführung, Schutz vor malicious Code, Zip-Slip, Symlink-Traversal, exfiltrierenden Build-Plugins, untrusted Comments; Offline-Modus und Ressourcenbudgets.

**P12 Overall Audit:** Prüfung, dass keine statische Heuristik unbemerkt zu einem vollständigen 100-%-Gate-Proof geworden ist, und dass alle P05-bezogenen Grenzen mit P04/P08 und nachgelagerten Paketen konsistent sind.

## Zulässiger nächster Schritt
P06 benötigt P00–P04 direkt und P05 aus Architekturperspektive als sinnvoller bereits abgeschlossener Quellvertrag; P00 nennt harte P06-Abhängigkeiten P02, P03, P04 (P05 ist nicht als hard dependency zu erfinden). Nach erfolgreichem P05-Audit `P06 – Runtime Verification & Isolated Testing` empfehlen, P06 bei seinen echten P00-Gates prüfen und bei fehlenden Abhängigkeiten stoppen. P08 kann erst nach P05, P06 und P07 starten.
