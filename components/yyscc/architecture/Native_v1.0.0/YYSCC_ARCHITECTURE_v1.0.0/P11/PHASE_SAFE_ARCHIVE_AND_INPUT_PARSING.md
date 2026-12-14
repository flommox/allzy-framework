---
phase: P11
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: normative_architecture_documentation
contract_id: P11-SEC-005
requirement_id: YYSCC-SEC-005
---

# P11-SEC-005 – Safe Ingest & Archive Threats

**Owner:** P11 / `SECURITY` · **Normative Quelle:** P00 `YYSCC-SEC-005` · **Status:** Architektur spezifiziert, nicht produktiv implementiert.

## Bedrohungsmodell
Untrusted Inputs umfassen ZIP/TAR/Container, JSON/XML/YAML, Symlinks, Unicode-/NFC-/NFD-Pfade, Casefold-Collisions, ZIP-Bombs, Archive mit übergroßer Dateizahl, hoch komprimierte verschachtelte Archive, Spezialdateien, Remote-URI-Verweise, Parser-Fuzzing-Inputs und inkonsistente Metadaten. Gültige Archiv-CRC beweist keine sichere Entpackbarkeit.

## Zweistufiger Preflight
**Phase A – Byte-/Metadaten:** Ermittele nach Möglichkeit aus Container-Metadaten Eintragszahl, pro Eintrag deklarierte entpackte Bytes, Gesamtausmaß, Ratio, Tiefe und erlaubte Typen. Grenzwerte sind host-konfigurierbar, aber niemals unbounded; Count-, Ratio-, CPU-/Zeit- und Bytebudgets müssen vor Parsen zur Verfügung stehen. Archive mit unbekannter tatsächlicher Größe werden gestreamt und strikt limitiert.

**Phase B – Path-/I/O:** Canonicalize Unicode, Unicode-Separators, Slash/Backslash, Dotsegments, Volumepräfix, UNC und Alternative Data Streams; Reject absolute paths, `..`, symlinks, hardlinks, devices, socket, FIFO, duplicate canonical paths, überschießende Verschachtelung und Einträge mit ungültigen Namen. Ausschließlich `openat`-ähnliche Root-gebundene Handles oder eine technisch gleichwertige Sicherheitsmethode nutzen, niemals allein Stringpräfixe.

## Streaming und Ressourcen
Decompression-Increment zählt **tatsächlich** produzierte Bytes und stoppt sofort beim Limit, auch wenn Metadaten niedrigere Werte behaupten. Verschachtelte Archive verbrauchen ein Gesamtbudget statt pro Layer zurückgesetzter Limits. Kein Network-Fetch während Parsing; URI-Schemes und externe Entity-Auflösung sind deny by default. JSON-Nesting-, XML-DTD-/Entity-, Text-Encoding-/Header-Limits werden vor semantischer P02/P10-Interpretation geprüft.

## Fehler und Evidenz
`INPUT_REJECTED`/`ARCHIVE_POLICY_VIOLATION` enthalten nur sichere Metadaten: Rule-ID, Archivdigest, anonymisierte Entry-Referenz, Budget, beobachtete Größe, Parsing-Layer und Konsequenz. Bei Reject wird kein partieller Extract als vertrauenswürdiges Repo verwendet. Ein unbekanntes Archivformat ist `UNSUPPORTED_CAPABILITY` oder `INPUT_REJECTED`, nicht stilles Überspringen einer erforderlichen Datei.

## Testabnahme
Traversal, absolute Pfade, Symlink-/Hardlink-Escapes, Byte-Limit trotz falscher Metadaten, hoher Kompressionsgrad, Unicode-Kollision, Nested Bomb und XML External Entity sind Negativfälle. Ein harmloses kleines Archiv mit korrektem Root-Handle und Limitierung darf als Input-Kandidat passieren, nicht als P04-Release-PASS.


## Owner-/Gate-Grenze
Das Dokument normiert ausschließlich die P11-Betriebs- und Sicherheitsgrenze. P02/P03 definieren Baseline/Abdeckung, P04 entscheidet das Release-Gate, P05/P06 liefern Prüfkandidaten, P07 KI-Advisories, P08 qualifiziert Evidenz, P09 übergibt Reparaturen, P10 stellt Exporte und Integrationsports bereit. Keine P11-Kontrolle darf eine positive Release-Entscheidung allein erzeugen. Unbekannte Hostfähigkeiten bleiben blockierende Unsicherheit.
