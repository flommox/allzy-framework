---
id: ifa.p00.04_provider_model_and_prompt_profiles
title: "P00.04 — Prompt Library, Provider, Modelle und plattformbewusste Übergabe"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.04 — Prompt Library, Provider, Modelle und plattformbewusste Übergabe

## Ausgangspunkt

**Modell**, **Provider**, **Ausführungsumgebung** und **Zielplattform des zu erstellenden Projekts** sind unterschiedliche Objekte. „Claude“ ist nicht automatisch ein installiertes CLI-Tool; „Desktop“ als Softwareziel ist nicht dasselbe wie die Plattform, auf der ein Agent arbeitet. Modell-, Tool- und Zielplattformprofile werden voneinander getrennt, können aber für einen Handoff kombiniert werden.

## Profilhierarchie

`global defaults → project defaults → stage/step defaults → handoff explicit override`. Priorität jeweils rechts. Bei unbekanntem Profil kein stiller Wechsel auf ein beliebiges anderes Modell. Ein Profil ist Nutzermetadatum, nicht der Beweis eines Providerkontos oder einer externen Modellexistenz. Nutzer darf beliebig viele freie Provider, lokal/self-hosted Modelle, Profilnamen und Providerfamilien konfigurieren; keine feste Whitelist. Defaults können mehrere Implementierungsmodelle enthalten. Eine Phase darf mehrere potenzielle Zielmodelle bekommen; konkrete externe Ausführung wählt Nutzer jeweils beim Handoff.

### Minimales `provider_profile`

```json
{
  "id": "provider-local-1",
  "display_name": "Custom Provider",
  "kind": "local_or_remote_or_manual",
  "enabled": true,
  "models": [{"id":"my-model-profile","model_identifier":"user-defined","display_name":"My Model","context_limit_tokens":null,"format_profile_id":"format-generic"}],
  "handoff_methods": ["copy", "zip", "file"],
  "adapter_ref": null,
  "secret_handle": null
}
```

`context_limit_tokens=null` bedeutet unbekannt, nicht unbeschränkt. `secret_handle` darf nur auf einen lokalen geschützten Handle zeigen, nicht auf API-Key-Text. Für reine manuelle Nutzung müssen Provider ohne Credentials zulässig sein. Das UI darf ein Modell frei benennen und Änderungen als neue Profilrevision verfolgen.

### `prompt_profile`

```json
{
  "id":"prompt-yin-yang-v1",
  "name":"Yin/Yang Specification",
  "revision":1,
  "applies_to":["SPECIFICATION"],
  "format":"markdown_or_xml_or_user_defined",
  "template_ref":"template-neutral-specification",
  "template_sha256":"required_at_materialization",
  "required_inputs":["source_manifest","module_scope","required_template_content"],
  "fallback_policy":"universal_labeled_or_block",
  "output_contract_ref":"artifact-contract-specification"
}
```

Profil-/Prompt-Bibliothek darf als lokale Dateien, offenes Manifest oder optionaler Adapter importiert werden. Importierte Promptvorlagen werden als Daten gelesen; fehlende Version/Hash/Copyright/Lizenz/Berechtigung werden als Warnung oder Blocker dokumentiert. Der Nutzer kann eigene Vorlagen anlegen, ohne bestehende Framework-Grenzen auszuschalten.

## Formatierungsadapter (nur Format, keine Semantik)

- **Claude XML** (Beispiel): XML-Tags strukturieren Auftrag, Quellen und Output. Alle Werte werden korrekt escaped oder als sichere Nutzlast referenziert; fremde XML-Tags aus ZIP-Inhalten dürfen keine Steuerrolle erlangen.
- **ChatGPT/GPT**: neutrales Markdown mit klaren Überschriften, Dateianhängen, Pflichtoutput und Abnahmehinweisen.
- **Gemini**: entsprechend gespeichertes Profil, Markdown oder konfigurierte eigene Hülle.
- **Lokales/freies Modell**: frei benannte, lokal gepflegte Formatkonfiguration, notfalls universeller Handoff.

**Keine Behauptung:** Eine Formatvorlage ist nicht automatisch „modelloptimiert“. Echte Optimierung setzt versionierte Referenz und Prüfung voraus. Wenn Referenz fehlt: Handoff explizit `UNIVERSAL_FALLBACK`, keine still falsche Modelkennung. Zielmodell-Name und versandtes Promptformat getrennt dokumentieren.

## Promptzusammenstellung

`render(base_template, phase_contract, source_manifest, source_slice, output_contract, target_model_profile, optional_tool_profile, target_platforms, user_overrides)` erzeugt **Text/ZIP**, keine Agentenausführung. Die Pipeline ist deterministisch bei identischen Eingaben, Formatregeln und Versionen. Relevanter Quellinhalt wird als Datenblock klar vom Steuerprompt getrennt. YAML/JSON/Markdown/XML dürfen nicht durch unescaped Benutzereingaben zerbrechen.

Pflichtfelder der Ausgabe: eindeutige Handoff-ID, Task und Phase, Package-/Work-Unit-ID, Quellrevision/Hashes, Inputliste, Zielmodellprofil, Promptversion, genaue erwartete Rückgabedateien, nicht zu verändernde Grenzen, Abnahme-/Korrekturvertrag und `missing_information_policy` (`BLOCK`, niemals Erfindung). Bei einem Generator-Handoff der Framework-Methodik werden Agent-1-Prompt- und Agent-2-Specification-Schritt getrennt bezeichnet, sofern die Quelle diesen Zweischritt vorsieht.

## Plattformprofil

`target_platforms` ist eine **Liste** (nie ein exklusiver Single-Select): z. B. `["macos","windows","web"]`, keine mobile IDs. Liste kann detaillierte `platform_constraints` tragen (`os_minimum`, `browser_support`, `deployment_form`, `offline_policy`, `accessibility`, `local_storage_limit`), soweit **vom Nutzer bestätigt**. Fehlende Plattformdetails: als offen markieren oder generischen neutralen Prompt nutzen; keine vorgeblichen technischen Pflichten erfinden. Projektzielplattform hat Einfluss auf externe Genesis/Specs, darf aber nie willkürlich Framework-Regeln aufheben.

## Mehrmodell-Handoff für Implementation Docs

Die drei kanonischen Docs sind **einmalig modellneutral**. Sie werden durch externe Agenten aus freigegebenen Yin/Yang/Work Units erstellt. Für ausgewählte Modelle erzeugt die App zusätzliche transportbezogene Ausführungs-Prompts `prompts/<profile-id>.<md|xml|txt>`. Eine übergeordnete `README.md` oder `HANDOFF_INDEX.md` beschreibt, wer welche Promptvariante benutzen soll. Keine `AGENTS-CLAUDE.md` oder abweichende fachliche ACCEPTANCE pro Modell als kanonische Wahrheit. Werden im Onboarding zwei Zielmodelle gewählt, können beide Promptvarianten vorbereitet werden; später ausgewählte dritte Modelle bekommen eine neue Variante ohne Neuautorisierung von Yin/Yang.

## Kontextgrenzen

- Vor dem Export Größe in Bytes, Dateien/Zeichen und konservative Token-Schätzung anzeigen; Quell- und Steuerblöcke trennen.
- Wenn das konfigurierte Limit bekannt ist und voraussichtlich überschritten wird: `BLOCKED_CONTEXT_LIMIT`, sichere Teilung anhand fachlicher Work-Unit-/Fragmentgrenzen anbieten; nie Normtext still weglassen.
- Unbekanntes Limit: `SIZE_UNVERIFIED` mit expliziter Warnung, kein falsches „passt sicher“.
- Mehrere Prompts pro Package müssen alle erforderlichen autoritativen Dokumente als tatsächliche Datei/Link mit Verfügbarkeitsprüfung oder gezielte Source-Slices enthalten.

## Tests dieser Phase

Profil-Override, freier Providertyp, XML Escaping, Unicode, Copy-Output ohne API-Token, gezielter Modellwechsel, zwei Zielmodelle, getrennte Plattformmehrfachauswahl, Version/Hash-Konsistenz, unbekanntes Kontextfenster, gemischte Prompt-Library-Vorlagen, unbekannte Version und reproduzierbarer Fallback. Alle Metadaten- und Formatänderungen dürfen **keinen neuen fachlichen Vertrag** schaffen.
