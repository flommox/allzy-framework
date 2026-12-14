# Environment Reproducibility


## Reproduktionsuniversum
Eine Testaussage bezieht sich auf die tatsächlich geprüfte Versionen- und Umgebungsdomäne. P06 bindet fünf P05/P04-kompatible Hash-Achsen (`spec`, `code`, `policy`, `tool`, `environment`) an `test_digest`, `runner_version`, Dependency-Graph/-Lock, `os`, `arch`, Runtime-/Compiler-Version, Fixture-Hashes, Service-Doubles und deklarierte Variation. Snapshot und Testresultate referenzieren dieselben Digests und `run_id`.

### Zeit, Zufall, Netzwerk
`timezone`, `locale`, `clock_mode` (real/frozen/controlled), UTC-Event-Zeitbasis, random seed (falls stochastisch), Datenbank-/Cache-Mock, Netzwerk-Record/Replay nur falls autorisiert, erlaubte DNS-/Egress-Merkmale und Testdatensätze werden dokumentiert. Keine Fixierung einer globalen Zeitzone oder Testframework-Technik.

### Reproduktion ≠ vollständiger Determinismus
Hardware-Zeit, Race-Conditions, verteilter Konsens, I/O und Fuzzing können nicht bitgenau wiederholbar sein. In diesen Fällen gehören **kontrollierte Variationsparameter** und Teststichproben/Confidence-Begrenzungen zur Evidence; ein einzelner grüner Versuch kann keinen universellen Beweis abgeben. Fehlen deterministisch erforderliche Seeds, Fixture-/Tool-Digests oder Abhängigkeitsversionen, ist Candidate PASS nicht zulässig.

### Freshness und Drift
Code-/Spec-/Policy-/Test-/Environment-Änderung → neue Baseline oder neuer Versuch; alte Results sind nur historische, keine aktive 100-%-Freigabe. P08 definiert genaue Expiry-/Trust-Replay-Regeln, P04 den Recheck-Entscheid.

### Datenschutz
Testdaten enthalten möglichst synthetische und minimierte Inhalte. Personenbezogene oder vertrauliche Daten dürfen nur mit ausdrücklicher Autorisierung und Schutzprofil verwendet werden; für Fremdcode gilt standardmäßig kein Zugriff. Export-Kanäle mit begrenzter Retention und Redaction; keine Host- oder Cloud-Pflicht.
