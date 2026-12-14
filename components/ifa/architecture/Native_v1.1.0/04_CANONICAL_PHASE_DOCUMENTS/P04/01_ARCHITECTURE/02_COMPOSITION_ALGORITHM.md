---
id: ifa.p04.02_composition_algorithm
phase: P04
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P03
requirement_anchors: IFA-PRO-005, IFA-PRO-007, IFA-PRO-008, IFA-PRO-009, IFA-PRO-010, IFA-PRO-011, IFA-PRO-012
language: de
---

# P04 — Deterministische Prompt-Komposition: Präziser Referenzvertrag

## Eingabevertrag und Nichtverantwortung

Die App bekommt **bereits freigegebene** Task-/Outputverträge und Quellenreferenzen vom zuständigen Stage-Owner (P05/P06/P07/P09); P04 erfindet weder Genesis-/Yin-/Yang-Inhalte noch AGENTS, CONTEXT oder ACCEPTANCE. Die Composer-Funktion ist eine **pure, isolierbare Transformation** von verifizierten Bytefolgen und Konfigurations-Snapshots in Export-Promptbytes, keine KI-Aufruf- oder Run-Funktion.

Eingaben: `project_id`, `stage`, `handoff_id`, `source_snapshot_id`, `approved_task_contract_ref`, `approved_output_contract_ref`, `source_members[]` (ID, Revision, originaler Hash, Bytequelle, Consent/Exportrecht), `target_platform_ids[]`, `target_models[]`, `prompt_template_ref` je Stage, `format_profile_ref` je Ziel, explizite Handoff-Overrides, `language`, `required_evidence_refs`, optional `tool_ref` nur als Transportziel ohne Executionrecht.

## Sequenz (Vorrang von Fehlern)

1. **Contract Gate:** Projekt-/Stage-Ref, Package/Work-Unit-Ref (falls Pflicht), freigegebene SourceSnapshot- und Acceptance-Referenzen vorhanden und `CURRENT`; sonst `BLOCKED_MISSING_CONTRACT` oder `BLOCKED_STALE_SOURCE`.
2. **Source Gate:** Alle erforderlichen Bytequellen physisch verfügbar; unveränderte Originalbytes gegen referenzierte SHA-256 prüfen. Fehlend → `SOURCE_UNAVAILABLE`, falsch → `BLOCKED_HASH_MISMATCH`.
3. **Resolve Gate:** Globale → Projekt- → Stage-/Step- → explizite Handoff-Overrides, getrennt für Modell, Provider, Prompt und Format. Ein aufgelöster Wert enthält ID, Revision, Quelle der Auswahl und den vollständigen validierten Profil-Snapshot. Unzulässiges Zielmodell → kein stilles Ersetzen.
4. **Template Gate:** Prompt-Template-Bytes/Version/Hash, required slot set, Outputvertrag, Lizenz- und Weitergaberechte prüfen. Nicht bekannte Slots oder Programmausdrücke → `BLOCKED_UNKNOWN_SLOT`.
5. **Data Gate:** Quellteile ausschließlich als nicht vertrauenswürdige Daten/Anhänge; `source_member.sha256` ist über die Originalbytes gebildet, unabhängig von optionaler Textnormalisierung. Ungeklärte Secret-/PII-Weitergabe → Bestätigung/Blocker.
6. **Render Gate:** Je Zielmodell genau eine Formatvariante erzeugen. Text im XML-Textkontext und in XML-Attributen kontextgerecht escapen; nicht erlaubte XML-Zeichen blockieren. Markdown-Inline-Quelltext nur mit kollisionssicherem Delimiter, sonst separater Anhang. Keine Template-Engine mit Codeauswertung.
7. **Budget Gate:** Render-Overhead + Quellen/Anhänge + Reserve je Zielprofil bewerten. Überschreitung verifizierter Grenzen blockiert, unbekannte Grenzen erhalten `SIZE_UNVERIFIED` und keinen unqualifizierten PASS. Keine automatische Normtext-Kürzung.
8. **Freeze Gate:** Promptdateien in UTF-8 definieren; Eintragsnamen auf erlaubte relative Pfade prüfen; Indizes/Manifest aus **tatsächlich gerenderten Dateien** bilden. Canonical Core bleibt byteunverändert.
9. **Export Gate:** Preview/Scope-Freigabe durch Nutzer, dann ausschließlich manueller Copy-/Datei-/ZIP-Transport (oder P08-eigener optionaler Adapter). Clipboard-Bestätigung beweist keine Agentenantwort.

## Normative Ausgabedatei- und ID-Regeln

- `prompts/<safe-model-profile-id>.<md|xml|txt>`; bei Namens-/Case-/NFC-Kollision blockieren oder ein konfliktfreies, revisionsgebundenes, eindeutig dokumentiertes Ziel verwenden – nicht überschreiben.
- Der `HANDOFF_INDEX.md` enthält jede ausgewählte `model_profile_id`, seine `revision`, den relativen Promptpfad, den Prompt-SHA, den SourceSnapshot und den unveränderten Stage-Outputvertrag. Er darf keine nicht ausgewählte Modellvariante als bereitgestellt ausgeben.
- `source_manifest.json` bindet alle referenzierten Originalbytes an `source_id`, Revision, sha256 und überprüfbaren relativen Paketpfad. Keine Source-Datei darf nur über ungeprüften entfernten URL-Bezug vorgeblich verfügbar sein.
- Ein bei zwei Zielen gleicher Prompt-Hash ist zulässig. Dennoch bleiben beide Zielprofile separat ausgewiesen, weil der Nutzer die Ausführung frei wählen darf. Eine Work-Unit-Implementierungsausführung bleibt Work-Unit-scharf.
- Der Prompt ist eine Textdatei, keine Fachspezifikation und kein Freigabenachweis. Versehentliche Änderungen der Original-Kanonik sind ein hartes Audit-Fail.

## Content-Digest (präzise, unabhängig von ZIP-Zeitstempeln)

Das Beispielformat für `P04_RENDERED_HANDOFF.content_digest` verwendet den P04-spezifischen deterministischen **Exportinhalts-Digest**, nicht einen Ersatz für P03-Ledger-/Commit-Digests:

```text
preimage = UTF8("IFA-P04-PROMPT-CONTENT-v1\n") + UTF8(canonical_json(content_manifest))
content_digest = "sha256:" + lowercase_hex(SHA256(preimage))
```

`content_manifest` besitzt ausschließlich Strings, positive Integers, Booleans, Null und sortierte Arrays, keine Floats oder Zeitstempel. Pflichtfelder: `schema_version`, `handoff_id`, `source_snapshot_id`, `stage`, `renderer_version`, `source_manifest_sha256`, `selected_profile_refs[]` (modell-/revisions-/format-/promptbezogene IDs und Byte-Hashes), `expected_outputs[]`, `export_files[]` (Pfad und tatsächlich erzeugter Byte-Hash). Alle listenartigen `selected_profile_refs[]` und `export_files[]` für den Digest nach stabiler Modell-ID/Pfad sortieren. `expected_outputs[]` gemäß freigegebener Stage-Contract-Reihenfolge beibehalten. Jeder Byteunterschied im gerenderten Prompt, im Quellmanifest oder in den tatsächlich ausgewählten Profilrevisionen verändert den Digest. Physische ZIP-Bytes/Archivzeitstempel sind nicht Bestandteil des Preimages; deren Definition liegt bei P08.

Die fiktive `04_EXAMPLES/content_digest_preimage.json` ist ein testbares Beispiel des `content_manifest`. Für die konkrete Transportdatei `P04_RENDERED_HANDOFF` bleibt die dortige `content_digest`-Property dieser Preimage-Konstruktion verpflichtet.

## Unveränderlichkeits- und Idempotenzbedingungen

Ein Re-render mit byteidentischen Inputdokumenten, Template-Bytes, Revisionen, Formatspezifikation und Rendererversion muss identische Promptbytes, Dateiliste und `content_digest` liefern. Der Renderer darf keinen Zeitstempel in die zu hashende Nutzlast einmischen; Exportzeit steht separat in P03-Journal/Transportmetadaten. Eine spätere Änderung verlangt neue Revision oder neuen Handoff; ein vorhandener Review darf nicht durch neues Formatlayout rückwirkend modifiziert werden. Kein automatisch erzeugter Task kann einem freigegebenen Vertrag zusätzliche Anforderungen hinzufügen.

## Grenzen der Referenzimplementierbarkeit

Der tatsächlich spätere Composer muss alle oben genannten Regeln in Laufzeittests nachweisen. Die P04-Python-Auditdatei prüft **Dokumentationsbeispiele und ihre Hashes**, sie ist keine ausführbare Anwendung oder KI-Inferenz. Ein Escaping-Test beweist XML-Syntaxsicherheit, nicht dass ein externer Agent sämtliche eingebetteten Anweisungen ignoriert. Sicherheits-Härtung und externe Transport-Adapter verbleiben bei P08/P10.
