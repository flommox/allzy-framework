---
id: ifa.p00.07_yin_yang_and_gate_a
title: "P00.07 — Yin/Yang-Spezifikations-Handoffs und Gate A"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.07 — Yin/Yang-Spezifikations-Handoffs und Gate A

## Erstellung und Dokumentenfamilien

Die Application erstellt ausschließlich Prompt-Handoffs; der externe Specification-Agent erzeugt finalen Yin-/Yang-Inhalt. Wo das kanonische Verfahren zwei Agenten vorsieht, bereitet der neutrale Prompt Generator des Frameworks einen Agent-2-Erstellungsprompt vor und der zweite Agent schreibt die finale Spezifikation. Die App muss tatsächlich verfügbare `02_yin_template.md`, `02_yin_template_compact.md`, `03_yang_template.md`, `04_yin_yang_template.md`, `04_yin_yang_template_compact.md` einbetten oder referenzieren **mit garantierter Dateiverfügbarkeit**. Ein bloßer Repository-Link genügt nicht; ohne Inhalt `BLOCKED_TEMPLATE_MISSING`.

Yin: verständliche Mensch-/Domain-/UX-Absicht, Zuständigkeiten, Ziele, Flows, Domainregeln, Exclusions, Open Questions, Traceability. Ausgabe in konfigurierbarer Yin-Sprache. Yang: **englischsprachiger vollständiger technischer Vertrag** mit Domain Context, Architecture, APIs, Decision Logic, Imperative-Shell-Actions, Invariants, Idempotency, Errors, Tests, Observability, Trace Map, Open Questions, Preflight, Handoff Notes. Technische IDs stets Englisch. Kein kompaktes Yang als abweichendes Objekt. Yang darf keine neue Human-Intent-Entscheidung treffen.

## Functional Core / Imperative Shell

Die Yin/Yang-Norm trennt deterministische pure Entscheidungslogik von Seitenwirkungen. Yang beschreibt Eingaben (inklusive injizierter Zustände/Clock), erlaubte Regeln, strukturierte Ausgaben und Actions. Imperative Shell erledigt DB, Netzwerk, Dateien, E-Mails, Jobs und sonstige Side Effects; fachliche Entscheidung darf nicht in Shell ausgelagert werden. Die App prüft nur Dokument-Verträge und später Code-/Evidenzreferenzen, führt keine Shell aus.

## Gate A: Prüfgruppen

**A1 Quellintegrität:** Genesis-Snapshot, Segmentation, Modularization, erforderliche Templates, Kennungen und Hashes sind aufgelöst. Kein in der Rückgabe neu behaupteter Source-Owner.

**A2 Struktur:** erforderliche Dokumentsorten, zulässiges Full/Compact/Direct-Profil, Frontmatter, Pflichtabschnitte, Sprachregeln und formale Schemas erfüllt.

**A3 Pairing und IDs:** `paired_yin`, `paired_yang`, `module_id`, `submodule_id`, `source_block_id`, `generated_from` sind vorhanden, wenn anwendbar, und zeigen auf **bestehende, revisionsrichtige** Gegenstücke; wechselseitige Links konsistent. Keine Doppel-IDs oder aufgelösten fremden Dateipfade ohne Provenienz.

**A4 Genesis Coverage:** jeder verpflichtende Human-Intent-/Requirement-Slice ist im Yin verortet, jede implementierungsrelevante Yin-Regel im Yang technisch adressiert oder mit dokumentiertem `UNRESOLVED_CONTRACT_GAP` blockiert. Maschinenprüfbare IDs und Trace-Beziehungen sind deterministisch; inhaltliche Gleichwertigkeit benötigt Review/Evidenz.

**A5 Technische Vertragskonsistenz:** API-/Input-/Output-Signaturen, Invarianten, Idempotency, Fehlerfälle, Privacy/Security, Ownership, Action-Registry und Testanforderungen tragen keine offensichtlichen Konflikte; der Cross-Module-Graph wird mitgeprüft. Überörtliche Prüfungen dürfen nicht als bestanden markiert werden, wenn abhängige Pakete fehlen.

**A6 Menschliche/evidenzbasierte Abnahme:** fachliche Korrektheit bleibt als `NEEDS_REVIEW` offen, wenn nur parser- und relationale Prüfungen bestanden sind. Externe Review-Reports können evidence-basiert eingebunden werden, wenn Provenienz, Quelle und Zuständigkeit bekannt sind; ein frei generierter KI-Selbstbericht ist allein kein Beweis.

## Gate-A-Status

- `SPEC_STRUCTURAL_PASS` = formale/graphische Prüfungen erfolgreich; **nicht** volle Fachabnahme.
- `SPEC_NEEDS_REVIEW` = semantische oder fehlende Coverage-Nachweise offen.
- `SPEC_FAILED` = prüfbar falsche Regel/Schema/Pairing/Abdeckung.
- `SPEC_BLOCKED` = Quelle, Template, Owner, Manifest/Revision oder notwendige Evidenz fehlt.
- `SPEC_APPROVED` = strukturielle Prüfungen bestanden, menschlich/autoritative Prüfanforderungen erfüllt, Current-Version eingefroren.

## Negative Beispiele

1. Genesis erlaubt Löschen nur eigener Daten; Yang implementiert ungeprüft `delete-any`: selbst bei formal korrektem Yang bleibt Gate A wegen Domainregelverstoß `FAILED` oder `NEEDS_REVIEW`, bis fachlich nachgewiesen.
2. Yin verweist auf Yang-Version 2, Yang auf Yin-Version 1: `FAILED_PAIR_REVISION`.
3. Alle IDs vorhanden, aber 2 von 17 kritischen Genesis-Anforderungen fehlen: `FAILED_UNCOVERED_REQUIREMENT`.
4. YAML-Parser erfolgreich, doch Netzwerk-Side Effects sind als reine Core Actions nicht spezifiziert: `NEEDS_REVIEW`/`FAILED_CONTRACT_BOUNDARY` je Nachweis.
5. Pflichttemplate nur als GitHub-Link ohne content bytes: `BLOCKED_TEMPLATE_MISSING`.
6. Ein kleines risikoarmes Modul verwendet Compact Yin mit dokumentierter Scope Rule: zulässig; eine Auth-/Payment-/Security-Logik mit Direct Prompt statt Full Yang: `FAILED_RISK_SCOPE`.

## Korrektur- und Abnahmeausgabe

`gate_a_report.json` mit `project_id`, `snapshot_id`, `module_id`, `reviewed_yin_hashes`, `reviewed_yang_hashes`, `check_results[{id,status,severity,source_ref,details}]`, `coverage_map`, `open_questions`, `human_approval`, `final_gate_status`, `report_sha256` (äußerer Digest). Fehler erzeugen zielgerichteten Korrekturprompt **an externen Agenten**; Wiederimport ersetzt nicht automatisch den vorigen freigegebenen Snapshot.
