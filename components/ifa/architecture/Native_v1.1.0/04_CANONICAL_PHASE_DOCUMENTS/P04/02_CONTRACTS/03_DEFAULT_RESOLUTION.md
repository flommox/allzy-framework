---
id: ifa.p04.03_default_resolution
phase: P04
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
requirement_anchors: IFA-PRO-004, IFA-PRO-005, IFA-PRO-010
language: de
---

# P04.03 — Defaults, Overrides und deterministische Auswahl


## Entscheidungspriorität
Die gewünschte Variante wird rechts stärker: **global default → project default → stage/step default → explicit handoff override**. Präzisierung: Ein step default kann einen stage default ersetzen, nicht den expliziten Handoff-Override. Ein Wert `inherit` wählt die nächste vorhandene gültige Stufe; `null` mit expliziter Semantik `disable` darf nicht mit `inherit` verwechselt werden.

## Auflösungsalgorithmus
1. Vollen Kontext erfassen: Projekt, Stage/Step, Package-/Work-Unit-Ref, Kandidatenliste, Zielplattform-Multi-Select, gewünschte Zielmodelle.
2. Die Auflösung je angefordertem Feld typisiert durchführen (`provider_ref`, `model_ref`, `prompt_profile_ref`, `format_profile_ref`, `tool_ref` optional); nicht mehrere Modelle willkürlich zusammenführen.
3. Eindeutige IDs, Existenz, Revision, Enabled, Kompatibilität mit Stage und erforderliche Template-Bytes verifizieren.
4. Fehlender explizit gewählter Wert → `BLOCKED_SELECTION_UNRESOLVED`, **nicht** anderes Modell einsetzen. Fehlende Stage-Defaults: globale/projektspezifische Werte erben, sofern gültig.
5. Für mehrfache Implementierungsmodelle eine **geordnete Liste eindeutiger Zielprofil-IDs** ausgeben. Für jeden Prompt dieselben unveränderlichen kanonischen Quellen referenzieren.
6. Ergebnis mit `effective_source` je Feld sowie Profil-ID/Revision/Hash unveränderlich in den Handoff-Snapshot schreiben.

## Precedence-Grenzen
Globale Einstellungen können bestehende genehmigte Projektverträge oder Approval-Hashes nicht überstimmen. Private Nutzereinstellungen sind keine neue Product Authority. Modellwahl ändert weder `target_platform_ids` noch Implementation-Package-Verträge. Falls Override auf Provider A, Modell B von Provider C zeigt: `BLOCKED_PROVIDER_MODEL_MISMATCH`.

## Beispiele
Global Modell A, Projekt Modell B, Stage undefiniert, Handoff Modell C ⇒ effektiv C. Ohne Handoff-Override und Stagewert ⇒ B. Bei `disabled` oder gelöschtem C ⇒ explizit blockieren, kein stilles Zurückspringen auf B. Bei zwei Implementation-Kandidaten gilt eine Mehrfachliste, nicht ein implizites Agentenrouting.
