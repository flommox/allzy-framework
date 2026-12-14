# P02 — Output an P03–P10 und nächste zulässige Phase

## Invarianten über die gesamte Phase
Die P00/P01 dürfen nicht verändert werden. P02 definiert nur Benutzerinteraktion und sichtbare Zustände, keine neuen Source-Schemas oder Code-Prüfalgorithmen. Ein frei wählbarer KI-Provider/Modellname ist bloße User-Konfiguration; die Anwendung ist kein KI-Agent, keine IDE und nicht an ein Ökosystem gebunden.

## P03 — Eingänge, die aus P02 normativ werden
- User braucht Entwurfs-/Draft-State für Onboarding und definierte Eingabefelder (Name, Zielplattform-Kombination, globale/projekt-/phasenbezogene Profilpräferenzen, revisionsgebundene Vorlage).
- Alle fünf sichtbaren Statusachsen und die Handoff-/Gate-Historie müssen persistenz- und auditierbar sein.
- Jeder Import/Approval muss Quelle/Hash/Revision, Actor, Zeit, Scope und Berichtsref verbinden.
- Crash/Restore darf keinen Candidate als `approved` ausgeben; stale- und reference-conflict müssen differenzierbar bleiben.
- P02 benennt **keine** neue Datenbank, keinen JSON-Schema-Propertykatalog oder konkrete Hashing-/Locking-Implementierung; P03 besitzt diese Entscheidung.

## P04–P09 — Explizite Schnittstellen
- P04 spezifiziert tatsächlich gültige Promptprofile, Escape-Regeln, Kontextbudget und Modellverfügbarkeit; P02 fordert Preview, Fallback-Warnung und Profilrevision.
- P05 definiert die Source-/Plan-Handoffs; P02 zeigt Segmentation und Modularization getrennt und autoritätstreu.
- P06/P07/P09 liefern Gate-A/B/C-Evidence und fachliche Regeln. P02 erzwingt visuelle Trennung von Determinism, Semantik, Runtime und Approval.
- P08 definiert optionale Tooltransporte; P02 stellt Consent, Capability-Preview und immer manuellen Ersatz dar.
- P10 definiert runtime-/plattformgebundene Accessibility- und Security-Nachweise; P02 gibt dafür testbare UX-Oracles vor.

## Kein Vorgriff
Nicht beschlossen sind OS-/Browser-App-Stack, UI-Framework, konkrete Palette/Brand, Persistence Engine, Credential-Provider, Datei-Scanner-Implementierung, technische Tooladapter, tokenizers, Code Runner oder Runtime-Test-Ausführung. Die positive Beschränkung „keine Ausführung durch IFA“ bleibt verbindlich.

## Nächster Schritt
**P03 — Datenmodelle, Zustände & Revisionen**, mit `P00_ORIGINAL_BYTE_IDENTICAL.zip`, `P01_ORIGINAL_BYTE_IDENTICAL.zip`, dieser vollständigen P02 und den geprüften Anforderungs-/Screen-/Flow-Registern als Inputs. P03 darf offene P02-Designentscheidungen nicht still als Implementierungsbeweis behandeln.
