---
id: ifa.p09.05
phase: P09
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07_P08
requirement_anchors: [IFA-COD-004, IFA-COD-005, IFA-COD-007]
language: de
---

# P09.05 — Statische Code-/Contract-Checks

**Normstatus:** Dies ist ein normativer P09-Architekturvertrag. Keine IFA-Implementierung, KI-Inferenz, Build-, Test- oder Fremdcodeausführung ist nachgewiesen. P00 bleibt höchste Baseline, P01–P08 bleiben unveränderte fachliche Owner. Unbelegte semantische Aussagen sind nicht automatisch verifizierbar; fehlende Pflichtbelege blockieren einen positiven Gate-C-Befund.

## Gate-C-Kontrollen C01–C05
| ID | Klasse | PASS-Bedingung | Nichtentscheidung |
|---|---|---|---|
| C01 | Source Identity | alle lokalen Specs/Docs/P05-Plan/Code/Report-Hashes stimmen mit dem freigegebenen Quellstand überein | stale/missing → BLOCKED |
| C02 | Return Integrity | sichere Importfiles, eindeutige Attribution, vollständiger Changed-File-Diff samt Baseline | partial/ambiguous → BLOCKED |
| C03 | Scope/Ownership | jede Änderung liegt im freigegebenen Unit-Write-Scope, keine unerlaubte Nebenwirkung | out-of-scope → FAILED |
| C04 | Static Contract Mapping | Yang-Contract-IDs/Signaturen/Routing/Exports/Schemafiles statisch vorhanden, soweit vollständig entscheidbar | semantische Prüflücken → NEEDS_REVIEW |
| C05 | Traceability | jede normative Yang-Obligation und jeder Acceptance-ID hat Quelle, Implementierungsref und verpflichtende Test/Evidence-Bindung | fehlende Matrix/Unit → FAILED |

## Prüftechnik
Deterministische Datenanalyse darf Datei-Hashes, Pfade, Syntax/Datenstrukturen sicherer beschreibender Formate, Manifest-/Coverage-Kanten, Annotationen und überprüfbare Signaturen vergleichen. **Keine** untrusted Build-/Test-/Codeausführung; keine dynamischen Imports, Präprozessoren oder Compiler im App-Prozess. Konfigurierbare statische Parser sind nur zulässig, sofern sie die P10-Isolationsregeln erfüllen und keinen ausführbaren Hook laden.

## Negativer Scope
Ein Import mit mehr Dateien als erwartet ist nicht automatisch besser: zusätzliche Dateien, unerlaubte Deletes, falscher Contract Owner, neue APIs ohne Genehmigung oder Nebenwirkungen außerhalb der Unit sperren das Gate. Leere Änderung kann nur für eine normativ dokumentierte No-Op-/Dokumenten-Unit gültig sein, wenn deren Completion Signals dies zulassen. Bei Unit-Plan mit null Units findet niemals Coding-Handoff statt.

## Provenienz der Klassifikation
`STATIC_CONFORMANCE_PASS` ist ein separat berichteter Zwischenbefund für tatsächlich vollständig überprüfte statische Anforderungen. `STATIC_CONFORMANCE_PASS` allein ist niemals Runtime-PASS, Unit Acceptance oder Package Release. Ein statischer Check, der generische fachliche Äquivalenz nicht nachweisen kann, erhält `NEEDS_REVIEW` mit Test-/Reviewer-Scope, nicht einen erfundenen Score.
