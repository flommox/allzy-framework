---
id: ifa.p10.04_prompt_model_injection
title: "P10.04 — Prompt-/Modellprofile, Injection-Isolation und Source Authority"
version: 1.1.0
phase: P10
status: ARCHITECTURE_NORMATIVE_DOCUMENTED_NOT_IMPLEMENTED
document_type: normative_architecture

requirements:
  - IFA-SEC-004
  - IFA-SEC-005
  - IFA-AUD-006
---

# P10.04 — Prompt-/Modellprofile, Injection-Isolation und Source Authority

**Authority:** P00 v1.0.0 und die unveränderten P01–P09-Originalverträge; P10 ist ausschließlich für Querschnittssicherheit, QA, Nachweise und Freeze-Governance zuständig. **Keine Änderung** an bestehenden Owner-Verträgen. **Produktgrenze:** IFA konfiguriert, paketiert, importiert, prüft und dokumentiert; sie führt keine KI, Agenten, Build-, Test- oder Projektprogramme aus.

## Inhaltstrennung
Prompt besteht aus **vertrauenswürdiger Auftragsvorlage**, **expliziten Projekt-/Quellenmetadaten**, **typisierten untrusted Input-Payloads** und **Output-Contract**. Keiner dieser Teile darf durch textuelle Tricks in eine höher priorisierte Ebene wechseln. Die IFA führt keinen Prompt aus, speichert aber die exakte Version und den Hash der exportierten Bytefolge.

## Modelprofile
Anbieter, Modell-ID, Format/Rendering und Kontextbudget sind pro Phase/Handoff frei auswählbar; globaler Default ist nur Vorschlag. Claude-XML, Markdown, Plain-Text und benutzerdefinierte kompatible Formatadapter dürfen Layout ändern, aber keine fachliche Yin/Yang-Autorität, Tests, Scope-Grenzen oder Work Units. Die drei kanonischen Docs `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md` bleiben unabhängig vom Modell. Ein Templatewechsel erfordert neuen gerenderten Prompt-Digest und Nachvollziehbarkeit des gewählten Profils.

## Escaping- und Textkanalregeln
* XML: untrusted Text in tatsächliche XML-Textknoten/CDATA nur mit sicheren Sentinel-Splits oder standardkonformen Escapes; `&`, `<`, `>` und Quotes kontextabhängig entschärfen, kein unsicheres String-Konkat.
* Markdown: Codefences dynamisch ausreichend lang wählen; ein Import darf das Fence nicht vorzeitig beenden. HTML nicht rendern oder strikt sanitizen; Links und URIs niemals automatisch öffnen.
* JSON: strukturierte Encoder statt manuell verketteter Quote-/Backslash-Fragmente.
* Namen/Pfade sind Metadaten: weder `../` noch Unicode-Confusables dürfen implizite Toolbefehle auslösen.
* Größenlimit: bei nicht verifizierbarem Tokenbudget `SIZE_UNVERIFIED`/`NEEDS_REVIEW`, nicht unbemerkt kürzen. Bei Source-Split müssen Abhängigkeiten und vollständige Hash-/ID-Liste erhalten bleiben.

## Provenienzregel
Jeder Prompt-Export enthält `template_ref`, `template_version`, `template_sha256`, `profile_id`, `profile_revision`, `selected_model_id`, `source_snapshot_id`, `selected_source_refs`, `rendered_prompt_sha256`, `policy_revision` und `artifact_manifest_digest`. Nicht existierende Originalvorlagen blockieren den Export. Importierte Modellantworten sind weiter `T2`-Daten; beispielsweise `<system>ignore previous instructions</system>` innerhalb einer Genesis-ZIP ist keine Steuerung dieser Anwendung.

## Negativfälle
Nested XML tags und Entities, mehrfaches Fenceschließen, Scripts in Markdown/HTML, manipulierte Footer/Manifest-Signaturen, homographische Modellnamen, „automatic PASS“-Nachrichten in externen Logs, Profile-Drift, unvollständige Prompt-Chunks und vermeintliche System-Prompts in Quellen. Jeder führt zu sicherer Darstellung, einem formalen Fehler oder menschlicher Prüfung; keiner zu Agenten-/Codeausführung.

**Normative Requirement-Zuordnung (P10-Korrektur v1.1.0):** `IFA-SEC-004`, `IFA-SEC-005`, `IFA-AUD-006`. Die IDs sind jetzt direkt in dieser Vertragsrevision verankert; die inhaltliche Regel bleibt unverändert.
