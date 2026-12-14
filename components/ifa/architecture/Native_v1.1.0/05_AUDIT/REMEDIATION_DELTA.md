# Unabhängige Befunde: tatsächliche Korrekturen

| Befund | Ursprüngliche Abweichung | Technische Korrektur im fertigen Paket | Neuer Dokumentationsstatus |
|---|---|---|---|
| IA-F01 | Historische restriktive Template-Lizenz | Alte Templates/Altarchive aus der neuen Kompilation physisch ausgeschlossen; Source-Lock und eigenständiger Rights-/Distribution-Vertrag | **Architecture-scope behoben**, Public-Rechte nicht behauptet |
| IA-F02 | P02-Hashliste ließ Metadatendateien aus | Alle 114 originalen P02-Entries mit tatsächlichem SHA-256 als neues vollständiges Ledger erfasst | **Behoben** |
| IA-F03 | 18 P10-Requirements nur indirekt | Zwölf vollständige P10-Vertragsnachträge mit direkten IDs und neuen Hashes | **Behoben** |
| IA-F04 | Kein vollständiger signierter Chat-Export | 30 sichtbare Discovery-Entscheidungen strukturiert und auf Owner-Phasen gemappt; normativ gilt die hashgebundene P00-Baseline | **Richtig begrenzt**, kein gefälschtes Transcript |
| IA-F05 | P10 formales Signoff nicht vorhanden | Eigener objektiv auditierbarer Dokumentations-Freeze-Status; alte Signoff-Regel nicht rückwirkend umdefiniert | **Dokumentations-Edition freigegeben**, formales Signoff nicht erfunden |
| IA-F06 | Keine reale Anwendung/Runtime-Tests | Runtime-/Security-/UI-/Codeprüfungen ausdrücklich als eigener Implementierungs-/Release-Gate vertraglich getrennt | **Architekturvertrag vollständig**, kein Runtime-PASS |

Ein „behoben“ in dieser Tabelle darf nicht als Freigabe eines anderen Gates ausgelegt werden. Die unveränderten Original-ZIPs werden über ihre Hashes referenziert, nicht überschrieben.
