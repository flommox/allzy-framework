---
id: ifa.p10.09_requirements_source_coverage
title: "P10.09 — Vollständige Requirements-, Decision- und Quellenrückverfolgung"
version: 1.1.0
phase: P10
status: ARCHITECTURE_NORMATIVE_DOCUMENTED_NOT_IMPLEMENTED
document_type: normative_architecture

requirements:
  - IFA-AUD-001
  - IFA-AUD-002
  - IFA-AUD-003
  - IFA-AUD-004
  - IFA-AUD-005
  - IFA-AUD-007
  - IFA-AUD-008
---

# P10.09 — Vollständige Requirements-, Decision- und Quellenrückverfolgung

**Authority:** P00 v1.0.0 und die unveränderten P01–P09-Originalverträge; P10 ist ausschließlich für Querschnittssicherheit, QA, Nachweise und Freeze-Governance zuständig. **Keine Änderung** an bestehenden Owner-Verträgen. **Produktgrenze:** IFA konfiguriert, paketiert, importiert, prüft und dokumentiert; sie führt keine KI, Agenten, Build-, Test- oder Projektprogramme aus.

## Autorität
P00 enthält 132 stabile Requirements und 40 Decision-IDs, deren Owner-Phasen nicht umverteilt werden. P01–P09 haben je eigene normative Implementierungssichten. P10 besitzt genau 18 Requirements (`IFA-SEC-*`, `IFA-AUD-*`) und sechs Decision-IDs, die im `P10_OWNER_REQUIREMENTS.json` und `P10_OWNER_DECISIONS.json` gespiegelt sind. Die restlichen 114 Requirements werden im Cross-Phase-Register mit erhaltener Autorität referenziert.

## Prüfschritte
* **Source lock:** Alle zehn ursprünglichen ZIP-Bytes P00–P09 über SHA-256 nachweisen, ZIP-CRC und Entry-Liste prüfen; fehlende Archive blockieren. Eine frühere Assistant-Aussage über vorhandene Quellen ersetzt keinen aktuellen Nachweis.
* **Requirement mirror:** Exakt gleiche 132 IDs, Text und Owner aus P00 erhalten; P07/P08/P09 unterscheiden FULL OWNER MAP von phaseneigenem Trace und müssen entsprechend gelesen werden. Doppelte, neue oder verschwundene Requirement-ID ist `FAIL`.
* **Decision mirror:** Exakt gleiche 40 IDs und Phasen-Owners; P10 darf D031/D033/D034/D035/D039/D040 konkretisieren, ohne andere Entscheidungen umzuschreiben.
* **Trace:** Jeder P10-Owner-Requirement hat mindestens einen normativen P10-Anker, ein referenziertes P00-Testziel und mehrere konkrete P10-Testcases. Tests mit `NOT_EXECUTED_ON_APPLICATION` können die Dokumentationsabdeckung, aber nicht das Runtime Gate bestehen.
* **Normative vs Historical:** Historische Genesis-/Yin/Yang-Templatekopien sind Quellenbelege und keine neuen Vendorpflichten; Rechte weiterhin gesondert klären.

## Coverage-Aggregation
`COVERED_ARCHITECTURE` bedeutet eine vollständige, konkrete normative Spezifikation mit Prüfanker; `VERIFIED_SOURCE_HASH` bedeutet tatsächlicher Bytehash der eingelesenen Quelle; `REFERENCE_TEST_EXECUTED` bedeutet lokaler Test eines P10-Referenzprüfers; `RUNTIME_TEST_EXECUTED` darf nur nach realem Systemtest auftreten. Die Summe dieser Klassen darf niemals als uneingeschränktes „100 % Software fertig“ ausgegeben werden.

## Cross-Phase Interfaces
P00 Methodik/Verbot → P01 Produktmaster → P02 UI → P03 Ledger → P04 Modelle/Prompt → P05 Genesis/Plan → P06 Yin/Yang/Gate A → P07 drei Docs/Gate B → P08 Transport/Batch → P09 Code/Evidence/Gate C → P10 QA/Release Governance. P10 verifiziert jede Kante, die syntaktisch prüfbar ist, und führt unentscheidbare semantische Fragen in die Open-Points-/Reviewliste.

## Auswertung
Das unabhängige Prüfprogramm liest die Original-ZIPs ausschließlich für Hashes, JSON-Schemas, Requirement-Mirror, Contract-/Interface-Felder und gezielte Sicherheits-Fix­tures; es hat keinen Zugriff auf Implementierungsrepos oder reale CI-/Agentenläufe. Ergebnisbelege werden im `06_AUDIT/P10_AUDIT_RESULTS.json` gespeichert; dort steht bei jeder Assertion die tatsächliche Testkategorie.

**Normative Requirement-Zuordnung (P10-Korrektur v1.1.0):** `IFA-AUD-001`, `IFA-AUD-002`, `IFA-AUD-003`, `IFA-AUD-004`, `IFA-AUD-005`, `IFA-AUD-007`, `IFA-AUD-008`. Die IDs sind jetzt direkt in dieser Vertragsrevision verankert; die inhaltliche Regel bleibt unverändert.
