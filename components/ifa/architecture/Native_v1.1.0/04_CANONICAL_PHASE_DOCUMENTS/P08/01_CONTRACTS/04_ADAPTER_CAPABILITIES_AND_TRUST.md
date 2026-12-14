---
id: ifa.p08.04
phase: P08
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07
requirement_anchors: [IFA-EXT-001, IFA-EXT-002, IFA-EXT-003, IFA-EXT-004, IFA-EXT-005, IFA-EXT-009]
language: de
---

# P08.04 — Generische externe Tooladapter und Capability-Gates

**Geltung:** Normativer P08-Architekturvertrag, keine tatsächliche IFA-Implementation und keine KI-/Codeausführung. Vorphasen bleiben byteunverändert. Bei Konflikt hat P00 bzw. der fachliche Vorgänger-Owner Vorrang; Fehlstellen werden als `UNRESOLVED` dokumentiert, nicht kreativ ergänzt.


## Adapter-Eigenschaft
Ein registriertes `P08_TOOL_PROFILE` enthält lokale `adapter_id`, Revision, sichtbaren Namen, unterstützte Transportarten (`FILE_PICKER`, `OPEN_WITH`, `URI_HANDOFF`, `SAFE_IPC`, `DECLARED_CLI`), Capability-Liste, unterstützte MIME-/Dateitypen, maximale Größen und die überprüfbare lokale Zielidentität. `DECLARED_CLI` bedeutet **vom Benutzer gestartetes, explizit geprüftes externes Öffnen/Importieren**, niemals eine von der IFA automatisch gestartete Agenten-Ausführung oder frei parametrisierte Shell. Eine Implementation kann CLI-Handoffs ganz deaktivieren, wenn die sichere Ausführungsgrenze nicht beweisbar ist.

Ein registrierter Adapter ist **kein** vertrauenswürdiger Gate-Validator und keine Autorität für Projektanforderungen. Capability-Discovery dient nur der Transportvorauswahl: z. B. ZIP, fragmentierte Daten, Rückgabe-Manifest, lokale App-URL. Kein Adapter kann seine eigenen Capabilities durch untrusted Payload nachträglich erhöhen.

## Entscheidungslogik
- Ohne Adapter oder ohne passende Capability → normale Copy/ZIP/File-UI weiterhin verwendbar.
- Adapter verfügbar, aber keine identitätsgesicherte Zielinstanz oder Consent → `BLOCKED_ADAPTER/NEEDS_CONSENT`, keine Weitergabe.
- Nutzer bestätigt konkret Task, Ziel, Quellliste, Größen und Weitergabeumfang; dann darf ein einzelner gezielter Dispatch initiiert werden. Das Tool ist für jede nachfolgende Verarbeitung selbst zuständig.
- Reine lokale OS-Öffnung kann nur `DISPATCHED` protokollieren; sie ist kein Beweis für `RECEIVED`, `COMPLETED` oder `ACCEPTED`. Fehlende externe Bestätigung bleibt `ACKNOWLEDGED_UNKNOWN`.
- Bei Adapterfehler oder Disconnect keine stillen Wiederholungen; ein neuer, bewusst ausgelöster Dispatch erhält eigene Attempt-/Consent-Referenzen und kann den vorhandenen Prompt/ZIP wiederverwenden.

## Open-Source-/Produktneutralität
Die kanonische App referenziert keine Drittanbieter-SDKs. Externe Anwendungen können einen Adapter anbieten, der diesen generischen Vertrag implementiert. Optionale lokale Plugins sind separat versionierbar; es entstehen keine Pflichtlinks, Marken-/Tariflogik oder produktinternen Annahmen im Kern.

## Transport-Sicherheitsgrenze
Adapterausgaben sind immer `UNTRUSTED_INPUT`, selbst wenn sie auf demselben Rechner laufen. Keine erweiterte Dateisystem-/Netzwerk-/Secret-Berechtigung durch bloße Adapterregistrierung. OS-Deep-Links dürfen keine unerlaubte lokale Datei öffnen; CLI-Argumente niemals über Shell-Stringinterpolation zusammenbauen; IPC nur authentisiert, begrenzt und mit Nutzersicht.
