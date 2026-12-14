---
id: ifa.p00.12_external_adapters_batch_and_offline
title: "P00.12 — Optionale Tooladapter, Fragment-Batching, lokale App-Übergaben und Offline"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.12 — Optionale Tooladapter, Fragment-Batching, lokale App-Übergaben und Offline

## Adaptermodell (neutral)

Ein Nutzer darf eigene lokale/externe Anwendungen als Handoff-Empfänger und Ergebnislieferanten registrieren. Integration über allgemein definierte Capabilities, keine Produktnamen im Framework-Kern. Unterstützbare Mechanismen: `COPY`, `FILE_EXPORT`, `ZIP_EXPORT`, `OS_SHARE`, `DEEPLINK`, `FILE_WATCH_IMPORT` (nur mit ausdrücklich bestätigtem Ordner), `SAFE_IPC`, `DECLARATIVE_CLI_HANDOFF`, `CUSTOM_ADAPTER`. Kein Mechanismus wird verpflichtend und keiner ermächtigt die App, KI- oder Projektcode auszuführen. `DECLARATIVE_CLI_HANDOFF` bedeutet kontrolliertes Öffnen/Übergeben an ein externes Werkzeug, nicht Ausführung von dessen untrusted Build-/Agententasks.

### Capability-Anzeige

Ein Adapter deklariert `adapter_id`, `display_name`, `version`, `supported_transports`, `accepted_types`, `max_payload_bytes`, `supports_batch`, `supports_fragment_ids`, `supports_result_import`, `requires_consent`, `permissions`, `local_only`, `trusted_status`, optional `provider_format_profiles`. Keine deklarierte Capability darf vom UI als automatisch verfügbar ausgegeben werden, wenn Adapter nicht installiert, nicht erreichbar oder nicht berechtigt ist. Fehlgeschlagene externe Übergabe fällt auf Copy/ZIP zurück, ohne Job-Erfolg zu behaupten.

## Zielauswahl

„Mit ... öffnen/senden“ führt zur nutzergewählten App/CLI-Integration, nicht zu einer vorgegebenen Framework-Unterkomponente. Externe Tools dürfen intern eigene Dokumentenverarbeitung, Agenten und lokale Hilfsmodule verwenden; diese Komposition liegt **vollständig außerhalb der Verantwortung** der Framework Application. Die App übergibt neutralen manifestierten Inhalt, hat keine Kenntnis und keine Pflichtreferenz auf interne Funktionen einzelner Dritttools. Der Nutzer kann denselben Handoff alternativ komplett manuell ausführen.

## Batch-Verträge

Wenn 50 Fragmente eines großen Docpakets vorliegen, soll die App sie nicht blind zu einem riesigen Prompt konkatenieren. Sie erstellt einen Batch mit `batch_id`, `source_snapshot`, `items[]` (jedes mit `fragment_id`, `task_id`, `parent_package_id`, `sequence`, `part_count`, `input_hashes`, `output_contract`, `routing_profile`) und optionalen `groups[]` nach Modell/Tool/Größenlimit. Reihenfolge und Parallelisierungsgrenzen aus genehmigtem Dependency-Graph. Gruppierung ist reine Transportentscheidung; darf Ownership oder Contract-Authority nicht neu verteilen. Bei gemischten Zielen A/B werden jeweils eigenständige, eindeutige Promptvarianten gerendert.

### Rücklauf und Teilergebnisse

`BatchReturn` kann `COMPLETE`, `PARTIAL`, `DUPLICATE`, `STALE`, `UNKNOWN_ORIGIN` oder `CORRUPT` sein. Jede Teilantwort wird ihrem `fragment_id`/`source_hash` zugeordnet; fehlende Teile blockieren nur die betroffene Vollständigkeitsabnahme und ggf. ihre abhängigen Gesamtpakete. Doppelte identische Rückgabe idempotent; unterschiedliche Bytes für gleiche ID sind Konflikt, nicht automatischer „neuester gewinnt“. Ein Agent, der nur eine Teilmenge bearbeitet, darf den Batch nicht als vollständig kennzeichnen. Revisionswechsel während paralleler Bearbeitung erzeugt stale-record und differenzierten Rebase-/Repair-Handoff.

## Fragment-Security

Grenzen müssen verhindern, dass eine Fragmentgruppe Kontext anderer Packages, Secrets oder nicht freigegebene Quellteile mitschleppt. Quelle bleibt rekonstruierbar: `source_ref + byte/slice locator + hash`; ohne robuste Slice-Grenze erhaltene Datei vollständig weitergeben oder korrekten Blocker melden. Inhaltliche „semantische Fragmentzerlegung“ wird durch externe Tools/Agenten übernommen; die Framework-App organisiert IDs/Transport/Gates, nicht einen neuen semantischen Splitter.

## Offline- und Availability-Modell

Manuelle vollständige Pipeline im Offlinebetrieb: Projekt bearbeiten, ZIP/Prompt erzeugen, Dateien vergleichen, importieren und strukturielle Prüfgates auswerten. **Natürlich** kann ein externer Cloud-Agent ohne Internet außerhalb der App nicht antworten; das blockiert nicht die App. Lokale Modelle können mit manueller Übergabe genutzt werden. Nicht vorhandene externe Tools ändern Status auf `ADAPTER_UNAVAILABLE`, bieten Copy/Download an. Keine automatische Hintergrundaktion oder stilles Netzwerk-Retry mit Datenübertragung. Keine fremden Tasks über die App überwachen, wenn die Ziel-API nicht ausdrücklich Rückmeldung liefert.

## Sicherheits- und Interoperabilitätsprüfungen

Pflicht in P08/P10: lokale OS-Share-Handoff-ID bleibt gleich wie ZIP-Handoff; Adapterausfall ändert keinen Gate-Status; Batch mit doppelt vorkommendem `fragment_id` blockiert; unterschiedliche Modellformate verändern keine kanonischen Docs; Rückgabe zu alter Source-Revision wird nicht genehmigt; Transport-Consent je Ziel; `manual only` erreicht alle fachlichen Workflowphasen; keine Abhängigkeit von konkreter Dritt-App in Build/Tests.
