---
id: ifa.p04.02_model_profile
phase: P04
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
requirement_anchors: IFA-PRO-003, IFA-PRO-002, IFA-PRO-011
language: de
---

# P04.02 — Modellprofile und reale Kontextgrenzen


## Modellprofil
Pflichtfelder für die projektgebundene P03-Projektion: `id`, `project_id`, `revision`, `provider_profile_id`, `model_identifier`, `format_profile_id`, `max_context_tokens` (Integer oder null), `limits_are_verified` (Boolean). Die globale Variante enthält zusätzlich optionale Labels und Kontextnotizen, niemals einen privaten Secret-Text. `model_identifier` ist durch Nutzer definiert; bei Labels/IDs mit gleich aussehendem Text entscheidet die interne ID, nicht der Anzeigename.

## Modell nicht mit Tool verwechseln
Die Modellkennung meint das gewünschte Zielmodell. Welche App, Website, API oder CLI es erreichbar macht, gehört in ein separates Toolprofil/P08. `runtime_host_os` der jeweiligen Agentumgebung ist von `target_platform_ids` des späteren Produkts unabhängig. Ein im Projekt ausgewähltes macOS+Web-Ziel impliziert nicht den OS-Host des Agenten.

## Kontextgrenzen und Verifikation
`max_context_tokens=null` → `SIZE_UNVERIFIED` unabhängig von gemessener Textlänge. `limits_are_verified=false` verhindert die Behauptung einer gesicherten Kontextkapazität. Bei verifiziertem Limit werden Steuerprompt, Quellen, Rückgabe-Reserve und transportbedingter Overhead vor Export kalkuliert. Der konservative Schätzer und die Schätzunsicherheit müssen explizit genannt werden. Bei Überlauf: `BLOCKED_CONTEXT_LIMIT`; keine stille Kürzung. Tokenizer-Unterschiede zwischen Modellen sind zu protokollieren, nicht als Sicherheit zu behaupten.

## Modellwechsel
Neuer Modell- oder Formatprofil-Stand → neue Handoff-Revision/neuer Handoff (gemäß P03). Ein bestehender freigegebener Yin/Yang-Stand wird davon **nicht** neu geschrieben. Die Nutzerwahl kann pro Work Unit wechseln. Rückgaben verbleiben revisionsgebunden und werden nie wegen eines bloßen Modellwechsels pauschal freigegeben.
