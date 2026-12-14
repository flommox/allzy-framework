# P07 Governance 05 — Handoff an P08/P09 und Phasenabschluss

## P08
P07 übergibt neutrale Tool- und Handoff-Envelope-Schemas (Task, Index, Return, Repair), Zustands- und Error-Definitionen und die Pflicht zur unmanipulierten bytegleichen Rückgabe. P08 darf optional Copy/Paste, ZIP, Fragmentbatch, URI/Deep Links, CLI, IPC und andere offene Adapter konfigurieren. **Keine** Pflichtintegration. P08 darf P07-Dokumentenregeln nicht umdeuten.

## P09
Erst ein aktuelles genehmigtes Docset erlaubt die Ausgabe eines `P07_CODING_HANDOFF_INDEX` für **genau eine** ausgewählte Work Unit. P09 bindet den Code-Rücklauf, tatsächlich ausgeführte Tests und die spec-to-code Bewertung. P07 beansprucht hierfür keinerlei eigene technische Prüfung oder Runtime-Freigabe.

## P10
Security- und Cross-Phase-Negativprüfungen, konkrete ZIP-Limits, Source-Rechte und Release-Claims werden in P10 geschlossen. P07 dokumentiert Risiken, ändert P00/P01–P06 nicht und erklärt kein Software-/Produkt-Final.

## Nächster Schritt
Die unmittelbare Folgephase nach P07 ist **P08 — Externe Tools, Handoff & Batch Processing**. P09 folgt erst mit den benötigten P08-Verträgen.
