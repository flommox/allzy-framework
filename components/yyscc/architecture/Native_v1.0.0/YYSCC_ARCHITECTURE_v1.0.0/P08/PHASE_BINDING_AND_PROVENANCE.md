# P08 – Baseline Binding, Provenance und Evidence Intake

## Eingangsquellen und Grenzen
P02 liefert revisionsgebundene Contract/Spec-Manifeste; P03 liefert autorisierte Pflichtmenge, Geltungs- und Testinventar; P04 den atomaren `BASELINE_LOCK` und den aktuellen `run_id`; P05/P06/P07 liefern unverifizierte Candidate Records. Ein Kandidat ist unvertrauenswürdiger Input. Ein Parser darf deshalb weder Pfade blind dereferenzieren noch eingebettete Agenteninstruktionen ausführen noch externen Signatur-URLs ohne erlaubte Policy folgen.

## Atomare Bindung
`binding.baseline` ist kompatibel mit P00: fünf unveränderte SHA-256-Digests mit Präfix `sha256:`. Hinzu kommen `run_id`, `scope_id`, `lock_digest`, `test_inventory_digest` und `required_contract_inventory_digest`; alle sind gegen P02/P03/P04 und beim Intake gegen den originalen Run-Lock zu prüfen. Ein Snapshotsatz aus dem Code eines Runs und den Tests eines anderen ist niemals qualifiziert. Das Vergleichsformat muss canonicalized, versionsgebunden und domänensepariert sein; geordnete JSON-Bytes allein sind nicht automatisch eine sichere kanonische Signaturrepräsentation. P02 Baseline-Ownership bleibt unverändert.

## Evidence-ID und Content-IDs
`evidence_id` identifiziert logisch einen bestimmten Test- oder Analyzer-Beleg; `artifact.digest` identifiziert Bytes, nicht den Beleg und nicht die Autorität. Collision-handling: ID-Duplikate nur bei identischer unveränderter Semantik; inkonsistente Duplikate sind `EVIDENCE_INVALID`. Artifact Refs enthalten Media Type, Klassifikation, Speicherort und Readability, ohne globale Cloud-URLs oder vertraulichen Inhalt zu erzwingen. Link-/Symlink-Auflösung, Schemas, Maximalgröße und Format-Sniffing folgen sicherem Content-Ingest.

## Source Class und methodische Zuordnung
- P05 `static`: AST/Analyzer/Schema-Kandidaten und technische Witnesses; maximal das nachweisbare statische Contract-Fragment.
- P06 `runtime`: exakter Testdefinition-Digest, Oracle, Hostbeobachtung und Umgebung; ein Exitcode ist keine Oracle-Bestätigung.
- P07 `cross_contract`/`formal`: deterministische Witnesses oder qualifizierbare Vertragsergebnisse. `attested_review` bedeutet **nicht**, dass ein KI-Review formal richtig ist; nur Review-Provenienz, kein eigenständiger MUST-PASS.
- `EXTERNAL_ADAPTER`: wird ausschließlich über deklarierte Fähigkeiten und vom Host akzeptierten Trust-Root konsumiert, nicht als neues Produkt.

## Konsum durch P04/P03
Qualifier gibt für jeden Evidence-Kandidaten eine separate ID, originalen `claim_result`, geprüftes Artefakt, Trust-/Zeit-/Policy-Refs und `qualification`. Für den P04-Kriterienstatus zählen nur nicht abgelaufene, autorisierte qualifizierte Belege. Fehlende Artefakte werden nicht aufgefüllt; `PASS`/`FAIL`-Claims aus unverified source sind `UNKNOWN`/Blocker.

## Negative Regressionen
Gleiche Test-IDs mit fremder Code-Revision; gleiche Evidence-ID mit widersprüchlichen Bytes; Analysis-Claim ohne Contract-Binding; P07-KI-Review als Beweis; verschwiegene Hash-Algorithmusversion; lockless Manifest; doppelt ausgegebene Evidence-IDs über spätere Runs werden jeweils gezielt zurückgewiesen.
