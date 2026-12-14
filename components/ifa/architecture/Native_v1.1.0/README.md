# Integrated Framework Application — Architektur & Implementierungsverträge

**Version:** 1.1.0 (Architecture Documentation Freeze, 14. November 2026)  
**Status:** Abgeschlossene und dokumentarisch geprüfte Architektur. **Keine implementierte Software.**

Dieses bereinigte Paket ist für den Import in eine Wissensbasis und als Dokumentationsstand eines eigenständigen GitHub-Projekts vorgesehen. Es enthält nur die aktuellen Architektur-, Spezifikations-, Schema-, Prompt-/Handoff- und Nachweisdokumente. Es enthält **keine** verschachtelten Ausgangsarchive, historischen Templates, synthetischen Testfixtures, ausgeführten Testskripte, alten P10-Owner-Verträge oder unfertigen Entwicklungsdateien.

## Einstieg

1. `01_ARCHITECTURE/01_CONSOLIDATED_ARCHITECTURE.md` — Produkt und Systemgrenzen.
2. `01_ARCHITECTURE/02_WORKFLOW_AND_HANDOFFS.md` — komplette externe KI-Handoff-Pipeline.
3. `01_ARCHITECTURE/03_SECURITY_AND_EVIDENCE.md` — Sicherheits- und Prüfregeln.
4. `04_CANONICAL_PHASE_DOCUMENTS/P00/` bis `/P09/` — abgeschlossene Owner-Phasenverträge; weitere P10-Verträge siehe direkt darunter.
5. `03_CORRECTIONS/P10_DIRECT_OWNER_REQUIREMENTS/01_CONTRACTS/` — **ausschließlich gültige P10-Owner-Verträge v1.1.0** (P10.01–P10.12).
6. `02_REGISTERS/ALL_132_REQUIREMENTS_WITH_DIRECT_NORMATIVE_ANCHORS.json` und `ALL_40_DECISIONS.json` — vollständige Rückverfolgbarkeit.
7. `05_AUDIT/FINAL_CROSS_AUDIT.md` — Nachweislage der abgeschlossenen Dokumentationsedition.

Die vorhandenen JSON-Schemas und Phasenregister liegen in ihrer Original-Phasenstruktur. Der ZIP-Root enthält `MANIFEST.json` und `SHA256SUMS.txt`, mit denen sämtliche ausgelieferten Dateien unabhängig kontrolliert werden können.

## Verbindliche Systemgrenze

Die IFA ist eine unabhängige, lokale, providerneutrale **Projekt-/Package-/Handoff-/Conformance-Workbench**. Sie verarbeitet Pakete und Metadaten deterministisch, erstellt Prompt-Hüllen, koordiniert externe KI-Arbeiten, importiert Rückgaben und validiert Dokumente/Evidenz. Sie führt selbst weder KI-Inferenz noch Agenten, untrusted Programmcode, Builds oder Tests aus. Kanonische Fachartefakte werden extern erzeugt.

## Geltungsgrenze des Freeze

Der eingefrorene Architektur- und Dokumentationsstand ist **nicht** gleichbedeutend mit getesteter Laufzeitsoftware, einem produktiven Release oder einer automatischen Rechtefreigabe. Ursprüngliche Testfälle sind hier als **Abnahmeanforderungen** enthalten, nicht als durchgeführte Anwendungstests. Die unveränderten historischen P00–P10-ZIP-Dateien sind nicht Teil dieses reduzierten Pakets; ihre frühere Verifikation ist im Audit dokumentiert.

## GitHub / Rechte

Für die **öffentliche Open-Source-Veröffentlichung** ist die Lizenz der neuen Dokumentation und sämtlicher späterer Quelltexte vom berechtigten Rechteinhaber festzulegen. Dieses Paket enthält bewusst keine erfundene `LICENSE`-Datei und keine historischen Vorlagen mit ungeklärten Weitergaberechten. Ohne ausdrückliche Lizenz ist ein Repository zwar hochladbar, aber noch nicht rechtssicher als Open Source lizenziert. Siehe `03_CORRECTIONS/03_RIGHTS_AND_LEGACY_SOURCE_ISOLATION.md`.

## Prüfbarkeit

- SHA-256 jeder Datei im bereinigten Paket: `SHA256SUMS.txt`
- Struktur, Dateilisten und Quellzuordnung: `MANIFEST.json`
- Normativer Requirement-Lock: 132 von 132 Einträgen mit existierendem, unverändertem Anker
- Normativer Decision-Lock: 40 von 40 Dokumentationsentscheidungen

Die Originalbytes der übernommenen Dokumente und Schemas bleiben unverändert; nur dieser Einstieg und die Verteilungsmetadaten werden neu erstellt.
