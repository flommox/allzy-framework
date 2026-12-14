# Alle 17 P10 Open Points: dokumentarische Abschlussentscheidung

Die folgenden 17 Punkte wurden tatsächlich als Architektur-/Runtime-/Publikationssachverhalte geprüft. Alle erhalten eine konkrete, verbindliche Architekturregel oder werden mit präziser Abnahme in den richtigen nachgelagerten Prozess eingeordnet. Kein nicht gelaufener Test wird dabei zu PASS umetikettiert.

## P10-OPEN-01 — Historical embedded templates: redistribution license not proven
**Klassifikation vorher:** `RELEASE_BLOCKER`. **Dokumentarische Bearbeitung:** `DOCUMENTED_ISOLATED_FROM_FREEZE`.
Historische Templatebytes aus neuem Freeze-ZIP ausgeschlossen; SHA-Provenienz bleibt; echte Veröffentlichung bleibt am Distribution-Gate.
**Normativer Nachweis:** `03_CORRECTIONS/03_RIGHTS_AND_LEGACY_SOURCE_ISOLATION.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.

## P10-OPEN-02 — Final architecture freeze needs explicit authorized signoff tied to SHA
**Klassifikation vorher:** `HUMAN_REVIEW_REQUIRED`. **Dokumentarische Bearbeitung:** `TECHNICAL_FREEZE_CRITERION_EXPLICIT`.
Technischer Dokumentations-Freeze als eigener Status definiert; formales P10-Owner-Signoff nicht gefälscht.
**Normativer Nachweis:** `03_CORRECTIONS/01_FREEZE_POLICY_SCOPED_v1.1.0.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.

## P10-OPEN-03 — No implemented IFA UI/API/validators are provided
**Klassifikation vorher:** `RUNTIME_BLOCKER`. **Dokumentarische Bearbeitung:** `POST_FREEZE_RUNTIME_ACCEPTANCE`.
Vollständiger Dokumentations-Scope, Runtime-Implementierung explizit eigenständiger Auftrag; keine Runtime-PASS-Behauptung.
**Normativer Nachweis:** `01_ARCHITECTURE/01_CONSOLIDATED_ARCHITECTURE.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.

## P10-OPEN-04 — Desktop/PWA/Web client runtime not technically selected
**Klassifikation vorher:** `IMPLEMENTATION_CHOICE`. **Dokumentarische Bearbeitung:** `DEFERRED_IMPLEMENTATION_PROFILE`.
Standalone-Desktop/Web/Hybrid als zulässige Implementierungen; jede Implementierung muss den neutralen Port-/Offline-Vertrag erfüllen.
**Normativer Nachweis:** `01_ARCHITECTURE/01_CONSOLIDATED_ARCHITECTURE.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.

## P10-OPEN-05 — ZIP/Import numerical quotas need OS-scale calibration on actual runtime
**Klassifikation vorher:** `RUNTIME_BLOCKER`. **Dokumentarische Bearbeitung:** `NORMATIVE_FAIL_CLOSED_RESOURCE_POLICY`.
Alle Import-Limits müssen endliche, vor Einsatz geprüfte Werte haben; bei fehlendem/zu großem Budget blockieren; spätere Lastkalibrierung.
**Normativer Nachweis:** `01_ARCHITECTURE/03_SECURITY_AND_EVIDENCE.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.

## P10-OPEN-06 — Real XML/Markdown sanitizer/parser and ZIP decoder must be threat-tested
**Klassifikation vorher:** `RUNTIME_BLOCKER`. **Dokumentarische Bearbeitung:** `RUNTIME_TEST_REQUIRED`.
Safe parse / escaping / quarantine spezifiziert; Echttest des Parsers bei Implementation verpflichtend.
**Normativer Nachweis:** `01_ARCHITECTURE/03_SECURITY_AND_EVIDENCE.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.

## P10-OPEN-07 — End-to-end CI/test attestation and supported code-language parsers unresolved
**Klassifikation vorher:** `RUNTIME_BLOCKER`. **Dokumentarische Bearbeitung:** `CONFORMANCE_SCOPE_DEFINED`.
Sprach-/CI-Adapter nur mit geprüfter Evidenz; nicht unterstützte Implementierungen bleiben UNVERIFIED.
**Normativer Nachweis:** `01_ARCHITECTURE/03_SECURITY_AND_EVIDENCE.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.

## P10-OPEN-08 — OS-native adapter registration, signing and Deep-Link privilege policy
**Klassifikation vorher:** `IMPLEMENTATION_CHOICE`. **Dokumentarische Bearbeitung:** `OPTIONAL_ADAPTER_FAIL_DISABLED`.
Manuelle Übergabe vollständig; optionale Adapter bis Capability- und Consent-Test deaktiviert.
**Normativer Nachweis:** `01_ARCHITECTURE/02_WORKFLOW_AND_HANDOFFS.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.

## P10-OPEN-09 — Real offline sync/backup/migration/replay and storage/CAS tests not executed
**Klassifikation vorher:** `RUNTIME_BLOCKER`. **Dokumentarische Bearbeitung:** `RUNTIME_RECOVERY_ACCEPTANCE`.
Atomare Ledger-/Restore-/CAS-Invarianten festgeschrieben, nur Referenztests erledigt.
**Normativer Nachweis:** `01_ARCHITECTURE/03_SECURITY_AND_EVIDENCE.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.

## P10-OPEN-10 — Accessibility, localization and platform compatibility not run on app
**Klassifikation vorher:** `RUNTIME_BLOCKER`. **Dokumentarische Bearbeitung:** `RUNTIME_ACCESSIBILITY_ACCEPTANCE`.
Tastatur-/Screenreader-/WCAG-Abnahme an echter App erforderlich; kein Architektur-Freeze-Hindernis.
**Normativer Nachweis:** `01_ARCHITECTURE/03_SECURITY_AND_EVIDENCE.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.

## P10-OPEN-11 — Full Genesis/Yin/Yang/Docs semantic correctness cannot be proven by parser
**Klassifikation vorher:** `HUMAN_REVIEW_REQUIRED`. **Dokumentarische Bearbeitung:** `GATE_REVIEW_REQUIRED`.
Semantische Lücken führen stets zu NEEDS_REVIEW; Parser-Green ist kein fachlicher PASS.
**Normativer Nachweis:** `01_ARCHITECTURE/02_WORKFLOW_AND_HANDOFFS.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.

## P10-OPEN-12 — User-defined maximum batch/fragment size and tokenizers
**Klassifikation vorher:** `IMPLEMENTATION_CHOICE`. **Dokumentarische Bearbeitung:** `FINITE_MODEL_BUDGET_POLICY`.
Kontextlimitprofile vollständig konfigurierbar; unbekanntes Limit führt zu SIZE_UNVERIFIED, niemals stillem Truncation.
**Normativer Nachweis:** `01_ARCHITECTURE/02_WORKFLOW_AND_HANDOFFS.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.

## P10-OPEN-13 — Local storage adapter and encryption at rest implementation
**Klassifikation vorher:** `IMPLEMENTATION_CHOICE`. **Dokumentarische Bearbeitung:** `ABSTRACT_STORAGE_PORT_FROZEN`.
Lokale atomare Persistenz mit OS-Schutz und optionaler Verschlüsselung; konkreter Treiber später.
**Normativer Nachweis:** `01_ARCHITECTURE/01_CONSOLIDATED_ARCHITECTURE.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.

## P10-OPEN-14 — Project-specific acceptable risk, platform target and release actor
**Klassifikation vorher:** `HUMAN_REVIEW_REQUIRED`. **Dokumentarische Bearbeitung:** `EXTERNAL_PROJECT_OWNER_GATE`.
IFA-Kontrollsystem gibt keinen projektspezifischen Produktionsrelease ohne externen Owner.
**Normativer Nachweis:** `01_ARCHITECTURE/02_WORKFLOW_AND_HANDOFFS.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.

## P10-OPEN-15 — Privacy/secret detection heuristic recall not measured
**Klassifikation vorher:** `RUNTIME_BLOCKER`. **Dokumentarische Bearbeitung:** `SAFE_EXPORT_BOUNDARY`.
Secret-/PII-Prüfung plus Vorschau/Consent; unbekannte Trefferquote kein falscher Sicherheitspass.
**Normativer Nachweis:** `01_ARCHITECTURE/03_SECURITY_AND_EVIDENCE.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.

## P10-OPEN-16 — Installer, updater, package signing and CI distribution pipeline
**Klassifikation vorher:** `IMPLEMENTATION_CHOICE`. **Dokumentarische Bearbeitung:** `POST_FREEZE_DISTRIBUTION`.
Installer, Signierung und Update-Kanal bleiben Implementierungs-/Release-Gates, kein unbeschriebener Architekturvertrag.
**Normativer Nachweis:** `03_CORRECTIONS/03_RIGHTS_AND_LEGACY_SOURCE_ISOLATION.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.

## P10-OPEN-17 — Exact source-to-result mapping of hostile/unknown third-party agents not validated on actual installations
**Klassifikation vorher:** `RUNTIME_BLOCKER`. **Dokumentarische Bearbeitung:** `CLAIMED_IDS_UNTRUSTED`.
P08 claim-IDs nicht zu Ledger-IDs promoten, bevor Hash-Bindung und Attribution nachvollzogen sind.
**Normativer Nachweis:** `03_CORRECTIONS/02_INTERFACE_MAPPINGS_NORMATIVE.md`.
**Getrennter Nachweis:** Spätere externe Runtime-/Rechtsabnahme ist nur dann erforderlich, wenn genau diese Aktivität ausgeführt oder veröffentlicht wird.
