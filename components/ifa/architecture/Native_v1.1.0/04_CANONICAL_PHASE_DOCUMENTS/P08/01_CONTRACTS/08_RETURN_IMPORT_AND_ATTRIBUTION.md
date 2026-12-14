---
id: ifa.p08.08
phase: P08
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07
requirement_anchors: [IFA-HOF-008, IFA-HOF-010, IFA-EXT-008, IFA-HOF-011]
language: de
---

# P08.08 — Rückimport, Matching, Partial/Stale/Duplicates

**Geltung:** Normativer P08-Architekturvertrag, keine tatsächliche IFA-Implementation und keine KI-/Codeausführung. Vorphasen bleiben byteunverändert. Bei Konflikt hat P00 bzw. der fachliche Vorgänger-Owner Vorrang; Fehlstellen werden als `UNRESOLVED` dokumentiert, nicht kreativ ergänzt.


## Eingangsformate
ZIP, Einzeldatei, vom Benutzer bereitgestellte Markdown-Bundles, Fragmente oder per optionalem Adapter empfangene Daten. Die Importfunktion beginnt mit denselben Grenzen: unveränderte Rawbytes, neues `ingest_id`, SHA256, Quarantäne und Audit-Journal. Keine automatische Ausführung, kein Öffnen fremder Links.

## Sichere Vorprüfung
1. Limitierter, streamingfähiger Container-Parser (Entryanzahl, gesamt dekomprimierte Bytes, Compression Ratio, Nesting; konfigurierbare P10-Safe-Defaults). Kein `extractall` vor Prüfungen.
2. Pfadnormalisierung inklusive `/` und `\\`, Reject absolut/Drive/UNC, `.`/`..`, NUL, Symlinks, Devices, Duplicate NFC/Casefold. Kollidierende Pfade niemals überschreiben.
3. Tatsächliche Datenhashes statt Manifestbehauptungen; declared ContentType/Dateityp gegen erlaubtes Taskformat abgleichen. Parser-Fehler führt zu isoliertem Reject/Quarantäne, ohne Teilcommit.
4. Return-Envelope als **untrusted claim** parsen; nie allein anhand eingetragener Freigabe-Strings glauben.

## Attribution
Aus lokalen P03-Handoffs werden Kandidaten über Handoff-ID, Attempt, SourceSnapshot, Package und optional Work-Unit-/Content-Digest ermittelt. Nur genau ein versionsaktueller Match wird ohne zusätzliche Nutzerbestätigung `BOUND`. Bei keinem Match `UNKNOWN_ORIGIN`, bei mehreren `AMBIGUOUS`, bei widersprüchlichen Digest-/Source-Claims `CONFLICT`, bei veraltetem Snapshot `STALE`. Ambige oder fehlende Rückgabezuordnungen erfordern manuelle Actor-Entscheidung mit neuer, nachvollziehbarer Bindung.

## Partial, Duplicate und Stale
- `PARTIAL` bedeutet Item-/Fragmentmenge noch nicht vollständig, niemals Final-Gate-Pass.
- Identische Rawbytes + Handoff/Attempt/ItemHash erzeugen idempotenten Return-Import; Daten mit gleichen logischen IDs aber anderem Hash verlangen Konfliktbehandlung.
- `STALE`-Rückgaben bleiben als Archiv-/Auditobjekte sichtbar, dürfen jedoch Current Gate A/B/C nicht überschreiben.
- Zwei unterschiedliche Modelle liefern separate Attempts; nicht automatisch „besseren“ Code oder die „bessere“ Spezifikation wählen.
- `RETURN_RECEIVED` ist nicht `VERIFICATION_PASSED`; erst P06/P07/P09-Prüfroutinen sind Owner der inhaltlichen Entscheidung.

## Transaktion
Nach erfolgreicher Sicherheits- und Zuordnungsprüfung entsteht ein atomarer `P03`-Ledger-Commit einschließlich originalem Datei-Hash, Candidate/Attempt/Attribution und Journal. Bei Schreibfehler oder Race `CONFLICT/RETRYABLE_FAILURE`; keine halben Gate-Transitions.
