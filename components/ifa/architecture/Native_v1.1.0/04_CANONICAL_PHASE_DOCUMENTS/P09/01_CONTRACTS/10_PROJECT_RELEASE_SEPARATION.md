---
id: ifa.p09.10
phase: P09
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07_P08
requirement_anchors: [IFA-COD-009, IFA-COD-010]
language: de
---

# P09.10 — Cross-Package/Platform Integration & Release Boundary

**Normstatus:** Dies ist ein normativer P09-Architekturvertrag. Keine IFA-Implementierung, KI-Inferenz, Build-, Test- oder Fremdcodeausführung ist nachgewiesen. P00 bleibt höchste Baseline, P01–P08 bleiben unveränderte fachliche Owner. Unbelegte semantische Aussagen sind nicht automatisch verifizierbar; fehlende Pflichtbelege blockieren einen positiven Gate-C-Befund.

## Zwei voneinander getrennte Nachweise
`PACKAGE_ACCEPTED` = alle Package-Pflichten vollständig und aktuell belegt. `PROJECT_INTEGRATION_VERIFIED` = alle genehmigten Package-Grenzen, gesamten Repository-/Buildpfade, projektrelevanten Zielplattformen, Security-/Privacy-Tests und Release-Anforderungen sind über die **gesamte Projektkonfiguration** geprüft. Das zweite Ergebnis folgt nicht automatisch aus einer Liste grüner Packages.

## Integration Matrix
`P09_PROJECT_INTEGRATION_REPORT` enthält `expected_package_ids[]`, `accepted_package_refs[]`, `target_platforms[]`, `integration_tests[]`, `security_evidence_refs[]`, `privacy_evidence_refs[]`, `build_evidence_refs[]`, `cross_package_handoffs[]`, `missing_requirements[]`, `review_refs[]`, `source_snapshot_id`, `repository_revision`, `status`. Jede explizit geplante Plattform muss nach ihren konkreten vertraglichen Anforderungen belegt sein, nicht nur eine zufällige Plattform. Die externen Builds/Tests dürfen nicht in IFA gestartet werden.

## P10-Finalität
P09 darf `PACKAGE_COMPLETE_PROJECT_OPEN` oder, wenn die projektweit geprüfte Integrationspflicht vollständig belegt ist, `INTEGRATION_VERIFIED_RELEASE_REVIEW_REQUIRED` berichten. Ein produktiver Release benötigt darüber hinaus die zuständige P10-Security-/QA- und Governance-Abnahme, soweit vom Framework-Plan gefordert. **P09 ist keine Deploy-, Store-, SaaS- oder Public-Release-Schaltstelle.**

## Kein verdeckter PASS
Keine `FULL_PRODUCT_RELEASED`-Behauptung durch P09 oder einen externen Agenten. Eine vollständige Plattform-Auswahl ist Pflicht für die Projektabnahme; fehlende Testergebnisse, unerreichbare Build-Artefakte, ungelöste Security-/Privacy-Befunde oder nicht freigegebene Package-Dependencies → `PROJECT_OPEN/NEEDS_REVIEW`.
