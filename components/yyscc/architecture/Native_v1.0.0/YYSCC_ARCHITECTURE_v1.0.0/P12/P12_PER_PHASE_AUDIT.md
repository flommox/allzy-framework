# P12 – Vollständige Auditmatrix P00–P11

Jeder Phasendatensatz verweist auf ein exaktes archiviertes Original und die Prüfzahlen im `AUDIT/INDEPENDENT_STATIC_RESULT.json`. Die Zahlen beziehen sich auf Dokumentationstests; keine Produktphase ist implementiert.

| Phase | Verbindlicher Scope | Explizite Sperre | Querschnittsentscheidung | MUSTs | Tests geplant | Schemas | ZIP-Dateien |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P00 | Baseline, 122 Anforderungen, 12 Folgephasen, Autoritätsregister | Keine Produktlaufzeit, keine eigene Gate-Implementierung | Quelle/Scope/Authority-Debt und historische Legacy-Trennung | Baseline | Baseline | 8 | 44 |
| P01 | Produkt- und Consumergrenzen; Rollen und Prozessketten | Keine proprietäre Servicebindung, keine Codeänderung | Open-Source-/Portabilitätsanker | 12 | 72 | 2 | 22 |
| P02 | Yin/Yang-Spezifikationsidentitäten, Revisionen und Normative Locks | Owner kann nicht durch Agent ersetzt werden | gültiger Contract-Denominator | 11 | 88 | 8 | 51 |
| P03 | Requirement-/Code-/Test-/Evidence-Tracegraph und Nenner | Code-Link oder Testbestand allein nicht PASS | Closed Inventory inklusive N/A | 11 | 88 | 8 | 61 |
| P04 | Preflight, Task-Plan, Zustandsautomat und exklusives Release-Gate | Diagnostik/CI/Adapter kein autonomes PASS | einzige Normative Gate-Authority | 13 | 104 | 9 | 86 |
| P05 | Statische AST-/Schema-/API-/Invariantenprüfungen | Heuristik, unsupported grammar nicht PROVEN | Belegkandidat nur unter P08-Trust | 8 | 64 | 10 | 98 |
| P06 | Isolierte Runtime-Tests, Oracle, Timeouts und Lifecycle | Process exit=0 nicht Oracle-Evidenz | Host-Isolation von P11 und Trust P08 | 8 | 64 | 10 | 118 |
| P07 | Spec-Konflikte, modulübergreifende Konsistenz, optionale KI-Review | KI-Konfidenz erzeugt keinen PASS | nur kontextgebundene Beratung | 8 | 64 | 9 | 96 |
| P08 | Evidenzintegrität, Ausstellertrust, Reproduzierbarkeit und Widerruf | Hash oder Signatur allein bedeutet nicht vertrauenswürdig | QUALIFIED kann FAIL belegen | 10 | 80 | 11 | 129 |
| P09 | Maschinenlesbarer RepairHandoff, Rollenrouting, Regression und Recheck | Keine autonome Source-Reparatur, kein Teilcheck-Freigabestatus | voller Release-Recheck nach Fix | 12 | 96 | 12 | 114 |
| P10 | Öffentliche CLI/JSON/SARIF/JUnit/HTML/API/CI/Adapter | Exit0 oder Export allein kein Freigabebeleg | P12-DEC-CLI-001 harmonisiert P00 vs P10 | 11 | 88 | 12 | 123 |
| P11 | Bedrohungsmodell, Sandbox-/Egress-/Datei-/Secret-/Resource-Kontrollen | Kein selbstbezeugter Hostschutz | Security-Policy und P08-/P04-Bindung | 12 | 96 | 12 | 128 |

### Methodisches Ergebnis
Alle elf Ownerphasen haben ihre P00-Anforderungen in den normativen phaseneigenen Quellen und im eigenen Testplan. Jede Pflicht hat mindestens eine positive und eine negative Szenarioklasse. Die 12 Originalarchive sind bytegleich zur Fingerprintliste, enthalten kein fehlendes Dependency-Paket und ihre normativen Sourcebytes wurden nicht korrigiert. Die Anzahl statischer Prüfoperationen ist keine Anzahl produktiver Tests.

### Historische Restunregelmäßigkeiten
P02–P07 enthalten je eine `AUDIT/Pxx_VALIDATION_RESULT.json`, die im ursprünglichen Paketinhalt enthalten, aber nicht im historischen `PACKAGE_MANIFEST.json` aufgelistet ist. Das volle ZIP ist SHA-256-fixiert, das jeweilige JSON parsebar und der Abweichungsumfang exakt sechs Dateien. Die Ausnahme ist für die eingefrorenen Originalbytes akzeptiert, **aber keine Vorlage für neue Phasenpakete**. P10 enthält einen manifestierten Python-`__pycache__`-Eintrag; er ist kein normativer Quellcode und darf weder ausgeführt noch als Proof importiert werden.
