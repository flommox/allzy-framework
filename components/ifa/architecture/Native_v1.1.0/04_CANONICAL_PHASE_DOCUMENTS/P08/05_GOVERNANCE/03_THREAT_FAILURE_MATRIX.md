# P08 — Threat-, Failure- und Recovery-Matrix

| Angriffs-/Fehlerklasse | Normativer Schutz | Fail-Closed-Resultat |
|---|---|---|
| Traversal/UNC/Symlink/Device/Unicode-Dateinamen | Input-Quarantäne; relative Pfade; Dateityp-/Hashprüfung | `UNSAFE_ARCHIVE` |
| ZIP-Bomb / zu viele Entries / zu viel Speicher | begrenzte Streaming-Analyse vor Extraktion | `RESOURCE_LIMIT_EXCEEDED` |
| Double-Delivery durch Timeout | exakt protokollierte einzelne Dispatch-Aktion, kein Auto-Retry | `ACKNOWLEDGED_UNKNOWN` |
| Tool-Adapter CLI-Injection / falsche Zielidentität | keine Shell-Ausführung, deklarative Capability-Profile, Identity-Lock | `BLOCKED_ADAPTER` |
| Secret-/PII-Abfluss | Scopevorschau, Redaktionsfreigabe, Consent an Ziel+Bytes gebunden | `NEEDS_CONSENT`/`NEEDS_REVIEW` |
| Falsch zugeordnete Fragmentantwort | P03-Keytuple Handoff/Attempt/Snapshot/Hash/Unit, User Resolve | `AMBIGUOUS`/`CONFLICT` |
| Stale/Revision Drifts | Gate/SourceHash-Freshness vor Export + Rückimport | `STALE` |
| Fachlicher Agenten-Prompt im ZIP | alle eingehenden Inhalte als untrusted bytes, keine Instruktions-Priority-Erhöhung | `DATA_ONLY` |
| Falsch behaupteter PASS nach Copy/Return | orthogonale P03 Statusachsen und Gate Owner | `NOT_CHECKED` |
| Historische Vorlagen mit unbekannter Lizenz | Rechteprüfung für jede Quelle und jeden Empfänger | `EXPORT_RIGHTS_BLOCKED` |

Fehler werden atomar journaliert, ohne eine teilweise akzeptierte Rückgabe. Bei mehrdeutiger Attribution ist der sichere Default Nicht-Bindung; nach menschlicher Entscheidung folgt erst die fachliche Prüfung durch P06/P07/P09. Es gibt keine automatische Reparatur inhaltlicher Spezifikationen.
