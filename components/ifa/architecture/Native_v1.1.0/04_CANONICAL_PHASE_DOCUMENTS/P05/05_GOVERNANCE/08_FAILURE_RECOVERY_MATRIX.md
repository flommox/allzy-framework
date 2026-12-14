# P05 — Fehlersignale, Zustände, Reparatur und Wiederaufnahme

| Fehlersignal | Bedingung | Prüfstatus | Sichere Aktion | Wer erzeugt Fachkorrektur? |
|---|---|---|---|---|
| `BLOCKED_NO_GENESIS_SOURCE` | Nutzereingabe/Quellreferenz fehlt | BLOCKED | Vorlagen-/Input-Review, kein Handoff | Mensch |
| `BLOCKED_TEMPLATE_MISSING` | Tatsächliche Templatebytes/Version fehlen | BLOCKED | Source Registry auffüllen, nicht improvisieren | Mensch/Template-Owner |
| `BLOCKED_PROFILE_OR_SIZE` | Modell-/Format-/Budgetkonflikt | BLOCKED | Andere Profile oder explizite Aufteilung | Mensch konfiguriert |
| `REJECT_UNSAFE_ARCHIVE` | ZIP Pfad/CRC/Symlink/Bomb/Quotenproblem | FAILED | Quarantäne, nicht extrahieren | Externer Agent/User |
| `NEEDS_MAPPING` | Kein eindeutiges Master/Handoff | NEEDS_REVIEW | Manuelles Mapping, Originalbytes erhalten | Mensch |
| `STALE_CANDIDATE` | alter SourceSnapshot/Revision | BLOCKED | Diff und erneuter Handoff/Review | Mensch/Agent |
| `BLOCKED_SEGMENTATION_COVERAGE` | bestätigte Quellen fehlen | BLOCKED | konkret fehlende Slices berichten | Externer KI-Agent |
| `BLOCKED_MODULE_AUTHORITY` | Modul ohne Source-/Ownerbasis | BLOCKED | Owner-/Trace-Reparatur | Externer KI-Agent + Review |
| `BLOCKED_DUPLICATE_OWNER` | mehrere Primary Owner | BLOCKED | explizite Rezuordnung als neue Revision | Externer KI-Agent + Mensch |
| `BLOCKED_DEPENDENCY_CYCLE` | Prerequisite-Zyklus | BLOCKED | Kreis melden, nicht automatisch Edge löschen | Externer KI-Agent + Mensch |
| `BLOCKED_PACKAGE_AUTHORITY` | Package/Work Unit ohne genehmigten Plan | BLOCKED | Plan extern reparieren | Externer KI-Agent |
| `NEEDS_REVIEW_RISK` | riskante Compact-/Direct-Scope-Abkürzung | NEEDS_REVIEW | fachliche Risikoentscheidung einholen | Mensch |
| `NEEDS_REVIEW_SCOPE_UNKNOWN` | unvollständiger Impact-Graph | NEEDS_REVIEW | Scope-Trace nacharbeiten; kein unbewiesenes PASS | Externer KI-Agent + Mensch |

## Transaktionale Wiederaufnahme
1. Jeder Rücklauf wird bytegetreu und unverändert in die Quarantäne aufgenommen; nach Hash-/Pfad-/Policyprüfung als eigenständiger Candidate referenziert.
2. Ein Fehlerbericht verweist auf konkrete SourceSlice-/Block-/Module-/Package-/Unit-IDs und die aktuelle Snapshot-Revision; keine freien „das passt nicht“-Meldungen ohne prüfbaren Bezug.
3. Korrektur-Handoff enthält exakt Report, Quellbyte-IDs und verbotene Scope-Änderungen. Er wird mit einem externen KI-Agenten **manuell** abgearbeitet; die App erzeugt keine neue Fachantwort.
4. Der neue Candidate hat neue Revision/Hash; historisch genehmigte Artefakte bleiben unverändert. P03-Commit erfolgt nur atomar und mit Revision-Vorbedingung.
5. Nach Wiederimport müssen sämtliche für den neuen Candidate betroffenen Pflichtchecks wiederholt werden. Ein historisches technisches `PASSED` eines alten SourceSnapshots gilt nicht für den neuen.

## Explizite Nicht-Äquivalenzen
- Handoff `EXPORTED` ≠ Agent hat Task verstanden.
- Manuelles `COMPLETED` ≠ fachliches oder technisches `PASSED`.
- JSON-Schema `PASSED` ≠ Genesis inhaltlich vollständig.
- `MODULE_PLAN_APPROVED` ≠ `SPEC_APPROVED`.
- `PACKAGE_PLAN_APPROVED` ≠ Implementation Package oder Code fertig.
- Validierte ZIP-Bytes ≠ öffentlicher Weitergabe-/Lizenzstatus.
