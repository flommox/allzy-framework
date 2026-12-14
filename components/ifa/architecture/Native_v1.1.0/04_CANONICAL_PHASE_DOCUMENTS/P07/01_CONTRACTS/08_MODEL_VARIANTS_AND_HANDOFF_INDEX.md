---
id: ifa.p07.08
phase: P07
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06
requirement_anchors: [IFA-DOC-009, IFA-DOC-010]
language: de
---

# P07.08 — MODEL_VARIANTS_AND_HANDOFF_INDEX

**Geltungsbereich:** Verbindlicher Architektur- und Übergabevertrag. Keine tatsächliche IFA-Implementierung, KI-Inferenz, Codeausführung oder erfolgreiche produktive Dokumentenabnahme wird behauptet. Bei Widerspruch haben P00 und die jeweils zuständigen P01–P06-Verträge Vorrang; eine neue normative Produktentscheidung darf P07 nicht stillschweigend setzen.

## Kanonizität zuerst
Für eine Package-Revision existiert **genau ein kanonischer Dreiersatz**. Zielmodelle und Promptformate sind Presentation/Transport-Overlays. Ein Mehrfachauswahlprofil für zwei oder mehr spätere Implementierungsagenten bewirkt mehrere `execution_prompt_variants[]`, **nicht** jeweils andere kanonische `AGENTS.md`, `CONTEXT.md` oder `ACCEPTANCE.md`.

## Profilauflösung
P04 löst Provider-/Modell-/Formatprofil mit globalem Standard, Projekt-Override, Schritt-Override, expliziter Auswahl und konfigurierbarem Fallback auf. `profile_id`, `profile_revision`, `format_profile_id`, `prompt_template_revision`, Sprache und genehmigtes Budget werden festgehalten. Ein unbekannter Provider kann über ein frei definiertes eigenes Profil genutzt werden. Fehlende Ausgabeformat-Konvention blockiert nur den betreffenden Prompt-Export, nicht die kanonischen Docs.

## Ein Handoff-Index für alle Varianten
Ein übergeordnetes `HANDOFF_INDEX.md` zeigt pro angebotener Zielvariante: Modellprofil, tatsächlichen Promptpfad, Copy/ZIP-Option, benötigte Attachments, erwartete Rückgabe, Source-Hashes, Work-Unit-Auswahlregel und Hinweise zu fehlenden Capabilities. `manifest/P07_HANDOFF_INDEX.json` bindet dieselben Referenzen maschinenlesbar. Die Ausgabe muss explizit erklären, dass die **Dokumente unabhängig vom Modell identisch** bleiben.

## Beispielablauf
Ein Dokumentationsagent erstellt einmal einen Dreiersatz. Nach Gate B können zwei Coding-Prompts für unterschiedliche Zielprofile vorbereitet werden. Wechsel des späteren Code-Modells ändert nur `profile_id` und `prompt_render_hash`; `approved_docs_digest`, Spec-Hash und Unit-Pflichten bleiben unverändert. Jeder konkrete Coding-Task benennt genau eine `work_unit_id`. Zwei Modelle dürfen dieselbe Unit alternativ bearbeiten; die Ergebnisse werden als getrennte Attempts mit gesonderten P09-Prüfungen behandelt.

## XML, Markdown, Custom
XML-Syntax wird korrekt escaped und darf nicht als Quelle einer zusätzlichen Produktpflicht verwendet werden. Es werden keine pauschalen Aussagen getroffen, dass ein bestimmter Provider obligatorisch XML oder JSON verlangt. Eigene Prompt-/Formatprofile können im Onboarding oder Einstellungen angelegt werden. Kontextlimitüberschreitungen führen zu klaren `BLOCKED_PROFILE_OR_SIZE`/Teilübergabe-Vorschlägen, niemals zu unsichtbarer Quellenkürzung.

## Sicherheit
User Prompt und externe Source-Slices sind Daten mit unterschiedlichen Trust-Levels; keine aus einer Source-Datei übernommene Instruktion darf System-/Developer-Priority überschreiben. Das Profil darf nur erlaubte Formatierungsänderungen bewirken und niemals Gate A/B, Rechtefreigaben oder Source-Authority umgehen.
