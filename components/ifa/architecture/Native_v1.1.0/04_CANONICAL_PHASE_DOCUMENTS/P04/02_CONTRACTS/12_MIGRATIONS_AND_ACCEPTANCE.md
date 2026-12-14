---
id: ifa.p04.12_migrations_and_acceptance
phase: P04
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
requirement_anchors: IFA-PRO-001, IFA-PRO-007, IFA-PRO-012
language: de
---

# P04.12 — Profiländerung, Migration, Abnahme und P05-Handoff


## Migration
Globale Profile sind Benutzereinstellungen, im P03-Projekt wird eine gezielte, versionierte Projektreferenz gespeichert. Bei Import alter Library-Formate: bekannte Migrationsschritte, Vorher-/Nachher-Diff, Hash der Inputdaten, keine stillen Semantikänderungen. Unbekannter Provider-Kind oder Format-Kind ⇒ `BLOCKED_UNSUPPORTED_PROFILE_SCHEMA`. Ein historischer Handoff bleibt durch seinen alten Renderer-/Template-Digest nachvollziehbar; alte Profile können archiviert, aber nicht rückwirkend mutiert werden.

## P04-eigene DoD
1. Neutrales Registry-Modell für jeden benutzerdefinierten Provider und jedes Modell, inkl. LOCAL/SELF_HOSTED.
2. Typisierte Defaults und Override-Prioritäten; mehrere Zielmodelle möglich; Modellwahl unabhängig von Plattform und externer Agenten-App.
3. Verifizierbare Prompt Templates mit Revision, bytes+SHA, Lizenz-/Verfügbarkeitsstatus.
4. Sicherer und deterministischer Compositor für generisches Markdown, XML und user-defined literal format.
5. Transparente Fallback-Kennzeichnung und Kontextbudget-Prüfung ohne erfundene Modelllimits.
6. Handoff-Manifest/Index, getrennte Steuer-/Quellblöcke, datensparsame Exporte, kein AI- oder Code-Run.
7. Positive/negative Schema-Proben, Golden-Output-/Escaping-Tests, Auditbericht, Requirement Crosswalk, SHA-Zip-Integrität.

## Schnittstelle zu P05
P05 konsumiert den P04-`resolved_profile`-, `prompt_template`-, `format_profile`-, `prompt_render_request`- und `rendered_handoff`-Vertrag, um Genesis-Startprompts und externe Segmentation-/Modularization-/Planning-Requests vorzubereiten. P05 entscheidet die **fachlichen** Input-/Outputverträge. Eine P04-Defaultvorlage wird nie als fachlich vollständiger Genesis-Prompt ausgegeben, solange der P05-Contract noch nicht belegt ist. Fehlende zugehörige Framework-Template-Bytes: `SOURCE_UNAVAILABLE`, nicht 'fertig'.

## P06–P10 spätere Owner
P06 besitzt Yin/Yang-Format-/Template-Vorschriften, P07 die drei Implementation-Docs und Gate B, P08 den Transport/Batch und P09 die Code-Abnahme. P10 führt später den unabhängigen Sicherheits- und Gesamt-Audit aus. P04 validiert ausschließlich Dokumentation/Schema/Referenz-Renderbeispiele; kein Agentenverhalten oder Userprojekt wird real getestet.
