---
id: ifa.p04.01_phase_interfaces
phase: P04
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
requirement_anchors: IFA-PRO-001, IFA-PRO-002, IFA-PRO-003, IFA-PRO-004, IFA-PRO-005, IFA-PRO-006, IFA-PRO-007, IFA-PRO-008, IFA-PRO-009, IFA-PRO-010, IFA-PRO-011, IFA-PRO-012
language: de
---

# P04 — Eingänge/Ausgänge und spätere Eigentümer


## konsumiert
P00.04 Provider/Prompt, P00.05 Handoff-Formate, P00.11 Security/Evidence, P00.14 Phaseplan; P01 Provider- und Toolgrenzen; P02 Auswahl/Onboarding/Copy/ZIP-UX; P03 `provider_profiles_record`, `model_profiles_record`, `prompt_profiles_record`, `handoffs_record`, `target_platforms_record`, Referenz-/Status-/Journal-Verträge. Vollständige, bytegleiche P00–P03 als eingebettete ZIPs.

## an P05
Freie Nutzerprofile, typisierte Defaults, Stage+Source-basierter Resolver, physischer Template-Hash, Universal-/XML-/Custom-Compositor, Budget-Resultat, Render-Handoff-Metadaten. **Nicht** mitgegeben: automatisch erstellte Genesis oder neue Package-Grenzen. P05 muss konkrete Genesis-Prompttemplates vollständig aus seiner fachlich maßgeblichen Quelle beziehen.

## an P06/P07
Dieselben formatierenden Werkzeuge für Yin/Yang- bzw. Implementation-Docs-Aufträge. Modellvarianten sind nur Transportformen. Der spätere Owner bestimmt fachliche Source-Slices, Agent-1/Agent-2-Aufträge und Gate A/B-Abnahme.

## an P08
`rendered_handoff`, `selected_profile_refs`, sichere Exportdateien, Toolprofile als optionales **separates** Objekt. P08 legt tatsächliche ZIP/IPC/URI/Copy-Protokolle und Rückimport fest.

## an P09/P10
Handoff-Provenienz, unveränderte Dokument-Hashes und gelabelte Kontext-/Security-Findings. Keine Semantik- oder Release-PASS-Aussage aus Prompt-Formatierung. OS-spezifische Portabilität/Harndening ist nicht P04-Owner.

## Cross-Phase-Regeln
Keine P04-Schema-Datei ersetzt den P03-Ledger. Promptprofile dürfen nicht durch Daten eines externen Agents selbständig neue Authoritäten schaffen. Bei widersprüchlichen Upstream-Anforderungen wird eine konkrete Issue/Blocker-Referenz gemeldet, kein eigenmächtiges Überschreiben.
