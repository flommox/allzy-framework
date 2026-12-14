---
id: ifa.p00.06_genesis_segmentation_modularization
title: "P00.06 — Genesis, Segmentation, Modularization und Package-Vorplanung"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.06 — Genesis, Segmentation, Modularization und Package-Vorplanung

## Genesis: ausschließlich Prompt, niemals App-Autorenschaft

Onboarding erfasst Name, Beschreibung/Startkontext (vom Menschen), Zielplattformen als Mehrfachauswahl, gewünschte Genesis-Form (Full/Compact nach Umfang), Genesis-Agent-Modell/Formatprofil, bevorzugte später genutzte Modelle und optional vorhandene Quell-/Template-Dateien. Beim Start liefert die App den **fertigen Genesis-Handoff** (Copy oder Datei), der ein externes KI-Modell zur Ausarbeitung der Genesis anweist. Der Prompt ist quellengebunden und unterscheidet bestätigte Entscheidungen, Vorschläge, offene Fragen, ausgenommenes/verschobenes Material; Genesis darf nur Master Document erzeugen. Keine Module, Yin/Yang, Code oder endgültige Architektur aus dieser Stufe vorwegnehmen. Bei fehlendem Anforderungsinput kann der Prompt zunächst Fragen an den Menschen enthalten; die **Fragen beantwortet das externe Modell**, nicht die Application.

### Genesis-Outputcontract

`genesis_archive` enthält ein Master Document (oder Compact), stabile `source_id`-Referenzen, bekannte/abgelehnte/offene Entscheidungen, Ziele, Zielgruppen, Workflows, funktionale und nichtfunktionale Anforderungen, Plattformziele, Privacy/Security sowie klar markierte Nichtziele. Ein extern generiertes ZIP kann zusätzliche Hilfsdateien enthalten, solange das deklarierte Masterdokument eindeutig erkennbar ist. App validiert Struktur/Dateizugriff/Quelle, nicht behauptete Wahrheit des Inhalts. Reale Vorlagen dürfen nie allein aus Dateinamen rekonstruiert werden; fehlender Pflichtvorlageninhalt blockiert.

## Segmentation: extern

Die App gibt das freigegebene Masterdokument und einen Segmentierungsauftrag aus. Das externe Modell liefert `Project Tree`, Topic Blocks, Category Blocks, mögliche Modulbereiche und Boundary Notes. Jeder Block behält Bezug zur Genesis (ID/Slice/Hash) und eine explizite Statusklasse (`CONFIRMED_SOURCE`, `DERIVED_STRUCTURE`, `OPEN_QUESTION`, `UNSUPPORTED`). Kein Block darf versteckte neue Produktentscheidungen übernehmen. Auch kleine Projekte können weniger Schritte/Blöcke bekommen, dürfen aber keine sicherheitsrelevanten Regeln verlieren. Nach Rückgabe prüft die App maschinell ID-Eindeutigkeit, referenzielle Vollständigkeit, Duplikatquellen und Status; menschliche Review klärt Grenzfälle.

## Modularization: extern

Nach akzeptierter Segmentation erstellt ein Agent aus Topic Blocks Module/Submodule mit eindeutiger fachlicher Ownership. Für jedes Modul: `module_id`, `name`, `responsibility`, `owned_scope`, `excluded_scope`, `source_block_ids`, `dependencies`, `consumes_contracts`, `provides_contracts`, `submodules`, `risk_flags`, `open_questions`. Für jedes Submodul: klare Aufgabe, Source Slices, erlaubte Eingänge/Ausgänge, optional Work-Unit-Kandidaten. Regeln: jeder relevante Genesis-Requirement-Slice besitzt mindestens einen erklärbaren zugeordneten Owner oder einen ausdrücklichen Out-of-scope/Open-Decision-Eintrag; keine stillen Löschungen; geteilte Requirements erhalten einen Primary Owner und zusätzliche Konsumenten, nicht mehrere konkurrierende Besitzer. Der eigentliche Plan wird vom externen KI-Agenten erstellt. Die App überprüft Nachvollziehbarkeit, Abhängigkeiten, Zyklen und Vollständigkeit.

## Specification Planning / Yin-Yang-Umfang

Nach Modularisierung markiert der externe Plan je Einheit `FULL_YIN_YANG`, `FULL_YIN_ONLY`, `COMPACT_YIN`, `YIN_YANG_COMPACT`, `DIRECT_SCOPED_PROMPT` gemäß ursprünglicher Framework-Risikoregel. **Kein Compact Yang.** Full Yin/Yang insbesondere bei kritischer Logik, API, Permissions, Datenschutz, Persistenz, verteiltem Zustand und irreversiblen Side Effects. Triviale Copy-/Spacing-Fixes können Direct-Scope erhalten, aber die App darf diesen Status nicht blind aus Dateiendung ableiten; die Risikobeurteilung muss im manifestierten Plan nachvollziehbar sein. Yin und Yang sind Specification-Schritt 4, niemals Genesis-Schritt 1.

## Package-/Work-Unit-Planung vs. fertige Dateien

Das Wort „Package Generator“ bedeutet **Package-Definition, Scope-Bündelung und Handoff-Materialisierung**. Die App kann nach geprüfter externer Segmentierung/Modularisierung deterministisch Paket-Slices, IDs, Reihenfolge und benötigte Datei-/Prompt-Container bilden, soweit eine **verbindliche externe Package-Planung** vorhanden ist. Sie darf nicht ohne fachlichen Plan eigenmächtig neue Module, Work Units, Technologiewahl oder Tests festlegen.

Vor Implementierungsdokumenten liegt die externe Yin/Yang-Spezifikation. Für jedes Package sind die Grenzen/Frozen-Work-Units durch den genehmigten Plan fixiert: `owned_scopes`, `supporting_scopes`, `prerequisites`, `work_unit_ids`, `source_ref_ids`, `output_contract`, `acceptance_requirements`. Wenn die Package-Aufteilung fachlich noch fehlt, wird ein **eigener Planungs-Handoff** an den externen Agenten erstellt; die App übernimmt nur die bestätigte Rückgabe. Es gibt keine „KI-freie“ fachliche Paket-Zerlegung durch Algorithmus.

## Abhängigkeitsgates

- Fehlender Genesis-Input: `BLOCKED_NO_GENESIS_SOURCE`.
- Unvollständige/inkonsistente Segmentation: `BLOCKED_SEGMENTATION_COVERAGE`.
- Modul ohne Owner/Source: `BLOCKED_MODULE_AUTHORITY`.
- Abhängigkeitszyklus ohne expliziten Lösungsplan: `BLOCKED_DEPENDENCY_CYCLE`.
- Module-/Platform-Ziele im Widerspruch zu Genesis: `NEEDS_HUMAN_REVIEW`.
- Fehlende reale Specification-Template-Inhalte: `BLOCKED_TEMPLATE_MISSING`.
- Bei speziellem Source-Conversion-Modus: Originalbytes und Transformationsprovenienz erhalten; nicht pauschal Metadata Enrichment mit Yin/Yang-Conversion gleichsetzen.

## Traceability

Pflichtgraph: `genesis_requirement_id → segmentation_block_id → module_id/submodule_id → yin_id → yang_id → package_id → work_unit_id → implementation_file_ref → test_evidence_id`. Je nach zulässigem Compact/Direct-Scope dürfen einzelne Schritte anders aussehen, aber jede Abweichung ist mit Scope Decision und Prüfregel zu dokumentieren. Fehlen Provenienzkanten, `NEEDS_REVIEW` oder `BLOCKED`, nicht still eine Verbindung halluzinieren.
