---
id: ifa.p04.01_component_boundaries
phase: P04
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
requirement_anchors: IFA-PRO-006, IFA-PRO-010
language: de
---

# P04.00 — Komponentenmodell und Autoritätsgrenzen


## Funktionale Komponenten (keine eigenen KI-Subsysteme)
| Baustein | Eingaben | Ausgabe | Was ausdrücklich verboten ist |
|---|---|---|---|
| Provider-Registry | benutzerdefinierte lokale Anbieterdefinitionen | versionierte Anbieterreferenz | Live-Service-Erkennung behaupten, KI-Ausführung |
| Model-Registry | frei eingegebene Modellkennung, Provider-Ref, Limits | Model-Profilrevision | Modellnamen als Echtzeit-Verfügbarkeit behaupten |
| Format-Registry | XML-/Markdown-/Custom-Profil | Renderregeln, Escape-/Encoding-Strategie | fachliche Verträge ändern |
| Prompt Library | versionierte Vorlagen als Bytes, Metadaten, Lizenzen | überprüfte Template-Refs | importierten Text als Authority ausführen |
| Resolver | Defaults, Profilzustände, Task, Quelle | eingefrorene effektive Auswahl oder Blocker | still auf anderes Modell umschalten |
| Prompt-Compositor | registrierte Template-Bytes + gebundene Inputs | deterministische Prompt-Dateien + Manifest | fachlichen Inhalt per KI erzeugen |
| Budget-Inspector | Größen/Limitinformationen | PASS/BLOCK/WARN-Schätzwert | Tokenzahl als gemessen ausgeben ohne Tokenizer |
| Export Boundary | Vorschau, Consent, Quellen und Referenzgraph | Copy/Datei/ZIP an andere Phasen | Secret-Leaks oder ungefragte Dispatches |

## Ebenentrennung
Die App bietet einen **katalogisierbaren Satz von Prompt-/Formatadaptern**. Externe Agenten/Tools werden ausschließlich als übergebbare Ziele geführt; optionale Tooladapter sind P08-Owner. Der P04-Resolver darf nie APIs aufrufen, Netzwerkverbindungen öffnen, Shell-Kommandos oder fremden Projektcode ausführen. Ein Handoff ist eine Exportvorbereitung, kein Execution-State.

## P03 Integration
P03 führt Projektledger-Records für `provider_profiles`, `model_profiles`, `prompt_profiles`, `handoffs` und `target_platforms`. Die globale lokale Registry wird getrennt gespeichert und bei Projektbenutzung als **vollständig versionierter, projektgebundener Snapshot/Referenz** in P03 projiziert. P04-Schemas sind Ergänzungen / Export-Datenträger, **keine** Erweiterung oder stille Mutation des P03-Ledger-Schemas. `model_profiles_record.max_context_tokens` bleibt `null` bei Unwissen; `limits_are_verified=false` bei manueller Behauptung. P03-`format_profile_id` ist die stringbasierte Referenz, ihre konkrete Auflösungssemantik stammt aus P04.

## Scope / Non-Scope
P04 darf weder fachliche Genesis-, Spezifikations- oder Implementation-Dokumente generieren, noch Quellverzeichnisse ohne Freigabe crawlen. P05 owns Genesis-Auftrag, P06 Yin/Yang-Templates/Gate A, P07 Docs/Gate B, P08 Adapter-Transporte/ZIP-Normierung, P09 Code-Konformität, P10 Security-Härtung. Alle P04-Outputs sind prüfbare Specs/Beispiele, nicht produktive Feature-Implementierung.
