# Architecture Freeze Governance v1.1.0 — präzisierter Scope

## Normative Neubewertung des vorherigen Blockers

Der ursprüngliche P10.12-Vertrag trennt bereits **Dokumentations-/Architekturaudit**, **öffentliche Distribution** und **Software-/Runtime-Release**. Das alte Schlussdokument hatte die separaten Freigabegates übergreifend als ein einziges Stoppsignal behandelt. Die vorliegende Korrektur führt **keine** unterschobene Unterschrift und **keine** fingierten Softwaretests ein.

Die aktuelle Nutzeranweisung ermächtigt zur Behebung dokumentarischer Befunde und zur Erstellung eines fertigen, unabhängigen Audit- und Freeze-Dokuments. Sie ist **kein** nachträgliches, kryptografisch attestiertes Release-Signoff.

### Drei strikt verschiedene Ergebnisse

1. `ARCHITECTURE_DOCUMENTATION_FROZEN`: technisch und dokumentarisch konsolidierter Stand. Er darf durch einen unabhängig ausgeführten Audit mit korrigierten Dokumenten erteilt werden, wenn kein ungeklärter *inhaltlicher* Architekturkonflikt besteht. Gilt ausschließlich für die in diesem Archiv enthaltene, bereinigte Architekturkompilation.
2. `PUBLIC_SOURCE_REDISTRIBUTION_PENDING`: öffentliche Verteilung historischer Texte bleibt ausgeschlossen; die vorliegende neue Kompilation enthält diese Quelldateien gerade nicht. Für eine öffentliche Veröffentlichung sind die Rechte an den neuen erstellten Dokumenten und eine ausdrückliche Lizenzwahl gesondert festzulegen.
3. `SOFTWARE_NOT_IMPLEMENTED_NOT_TESTED`: keine Runtime, Build- oder Endproduktfreigabe. Echte Komponenten, Parser, CI- und Sicherheitstests werden erst in einem Implementierungsprojekt nachgewiesen.

**Kein Status darf ohne Quell- und Prüf-Evidenz in einen anderen umbenannt werden.** Das alte `P10_FREEZE_DECISION.schema.json` bleibt unverändert als historischer Vertrag und würde für `ARCHITECTURE_FINAL_FROZEN` weiterhin ein Owner-Signoff verlangen. Das neue `ARCHITECTURE_DOCUMENTATION_FROZEN` ist eine **neu und ausdrücklich abgegrenzte** technische Dokumentsperre, kein unzulässiger Ersatz für dieses alte formale Signoff-Gate.

## Source Authority und Supersession

- Die Originalarchive P00–P10 werden per SHA-256 im Source-Lock nachgewiesen. Ihre Bytes bleiben unverändert. Fremd-/Altvorlagen werden **nicht** weiterverpackt.
- Für reine Dokumentationsnachträge gelten diese korrigierten Verträge: vollständiges P02-Mitglieder-Hashregister, P10.01–P10.12 mit Requirement-IDs, die präzisierten Schnittstellenabbildungen und diese Freeze-Policy.
- Fachliche Owner-Inhalte von P00–P09 werden inhaltlich nicht geändert. Im Konfliktfall würde ein neuer normativer Architektur-Review erforderlich; kein stiller Umbau.
- Eine Änderung an einem eingefrorenen Vertrag erzeugt eine neue Revision mit Diff, Trace-Eintrag, Source-Lock und eigenem Audit; die eingefrorene Edition wird nicht rückwirkend überschrieben.

## Abnahmebedingung Dokumentations-Freeze

- Verifizierbare Original-ZIP-Byteidentität für P00–P10.
- Alle 132 Requirements direkt in einem im Freeze-Paket enthaltenen normativen Owner-Dokument verankert.
- Alle 40 Decisions mit unverändertem Owner und unverändertem Inhalt nachvollziehbar.
- Vollständiges korrigiertes Mitgliedsmanifest für P02; Original nicht verändert.
- Prüffähige Source→Gate A→Gate B→Gate C- und P07/P08→P09-Kanten ohne unzulässige Autoritätsübernahme.
- Verbindliche Negativgrenzen: keine autonome KI-/Code-Ausführung, kein falscher PASS, kein stilles Vertrauen in untrusted Imports, kein blindes Public Release.
- Unabhängiger reproduzierbarer Paket- und Quellen-Audit auf exakt diesem Stand mit Null nachgewiesenen Dokumentationsblockern.

## Signoff-Abgrenzung

Das technische Freeze wird durch den dokumentierten Auditbefund ausgestellt. Ein zukünftiges formales Owner-Signoff für `ARCHITECTURE_FINAL_FROZEN` im Sinne der ursprünglichen P10-Schemafassung darf nicht simuliert werden; es ist nicht Voraussetzung für dieses eigenständige, vollständig ausgereifte Dokumentationsartefakt. Der Endnutzer hat zu jedem Zeitpunkt die alleinige Entscheidung über die anschließende Freigabe, Veröffentlichung und Umsetzung.
