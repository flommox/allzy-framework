# P08 — Verbindliche Implementierungs- und Abnahmecheckliste

Die Umsetzung ist nicht Teil dieser Phase. Vor dem späteren P10-Release sind mindestens folgende Implementierungstests notwendig:

- [ ] Lokaler Copy-/Einzeldatei-/ZIP-Vollworkflow ohne Adapter auf allen tatsächlich unterstützten Hostplattformen
- [ ] Entpackparser mit realen Traversal-, ZIP-Bomb-, Unicode-, Symlink-/Duplicate-Angriffen unter Ressourcenlimits
- [ ] Source-/Prompt-/Manifest-Re-Render und SHA-/Root-Digest-Fidelity gegen Golden-Samples
- [ ] Paket-/Fragment-/Work-Unit-Status mit atomarem P03-Journal, Crash-Recovery und Parallelwrite-Konflikten
- [ ] Modellwechsel mit unverändertem genehmigten Kanon-Snapshot
- [ ] Direct Adapter mit nachweisbarem Nutzerconsent, Rechte-Gate, Zielidentität, Fehlerbehandlung und ohne automatische KI-/Code-Execution
- [ ] Rückgabe-Import als untrusted Bytes; attributierbare, ambige, stale, duplicate und partial Fälle
- [ ] Externe Tests/Build-/Code-Nachweise ausschließlich in P09-Gate-C und nicht per Transportstatus
- [ ] Screenreader, Tastatur, verständliche Fehlermeldungen und keine irreführenden grünen Status
- [ ] öffentliche Redistribution erst nach tatsächlicher Quellen-/Lizenzprüfung

**Dokumentationsprüfungen** und JSON-Schema-Fixtures werden in `09_VALIDATION/validate_p08.py` separat und reproduzierbar durchgeführt. Sie ersetzen keinen der oben angehakten Integrationstests.
