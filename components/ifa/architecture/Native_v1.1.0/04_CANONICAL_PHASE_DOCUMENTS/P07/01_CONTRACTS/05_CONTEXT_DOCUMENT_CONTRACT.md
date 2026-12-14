---
id: ifa.p07.05
phase: P07
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06
requirement_anchors: [IFA-DOC-002, IFA-DOC-006]
language: de
---

# P07.05 — CONTEXT_DOCUMENT_CONTRACT

**Geltungsbereich:** Verbindlicher Architektur- und Übergabevertrag. Keine tatsächliche IFA-Implementierung, KI-Inferenz, Codeausführung oder erfolgreiche produktive Dokumentenabnahme wird behauptet. Bei Widerspruch haben P00 und die jeweils zuständigen P01–P06-Verträge Vorrang; eine neue normative Produktentscheidung darf P07 nicht stillschweigend setzen.

## Bedeutung und Scope
`CONTEXT.md` enthält den **minimal vollständigen** vertragsrelevanten Kontext, der einem externen Implementierungsagenten erlaubt, seine genau eine Work Unit korrekt zu verstehen. Weder vollständiger unfiltrierter Projektdump noch gekürzte Freitext-Zusammenfassung. Alle referenzierten Primary-/Guard-Slices müssen inhaltlich nachweisbar sein; Supporting-Slices nur soweit benötigt, klar als `CONSUMED / CONTEXT ONLY` markiert. Das Dokument darf keine neue fachliche Produktentscheidung schaffen.

## Pflichtgliederung
- `Authority and Phase Boundary`: Prioritäten, eingefrorene Quelle/Plan-Revision, zulässige Umsetzungsfreiheit, Umgang mit Widersprüchen.
- `Package Context`: Rolle, Primary Ownership, Guard-Verantwortung, benötigte Supporting Contracts, Upstream/Downstream Schnittstellen.
- `Canonical Invariants`: genutzte Yin- und Yang-Invarianten, Fehler- und Recovery-Grenzen, Security- und Privacy-Anforderungen, plattformspezifische Vertragsregeln, soweit relevant.
- `Primary Contracts`: `source_slice_id`, Yin Human Intent, Yang Technical Obligation, Verhalten/Zustände/Validierung/Failure/Security/Offline/Sync, Inputs/Outputs, unveränderlicher Inhalt und freier technischer Spielraum.
- `Supporting Contracts`: Slice-ID, konkreter konsumierter Vertragsanteil, verwendende Unit-IDs und klarer Non-Ownership-Hinweis.
- `Work Unit Context Map`: Für jede Unit alle benötigten Primary/Supporting/Guard-Slices, Handoffs, Test-/Completion-Verweise.
- `Source Manifest`: Dateipfad/Ref, Autoritätsklasse, Revision, SHA-256, Herkunft, unresolved Quellen, Versionen und Snapshot-Identität.

## Vollständigkeitsalgorithmus
Auf Basis der P05 Work-Unit-Liste und P06 Coverage wird eine verpflichtende Menge `REQUIRED_CONTEXT_SLICES(package_id)` gebildet. Je Slice muss entweder ein zugänglicher, hashgeprüfter tatsächlicher Vertragsinhalt enthalten sein oder ein unveränderliches, zur Implementierungszeit tatsächlich auflösbares Inputartefakt mit rechtsgültigem Transportverweis. `SourceSlice -> WorkUnit` ist vollständig; fehlende Referenzen blockieren. Duplikate dürfen neutral referenziert, nicht widersprüchlich kopiert werden. Ein Hash ohne Inhalt und ohne auflösbaren Ort gilt nicht als erfüllter Kontext.

## Quellen-Konflikte
Die IFA normalisiert keine gegensätzlichen Produktentscheidungen eigenmächtig. `CONTEXT.md` enthält klare `UNRESOLVED`-Markierung, wodurch betroffene Pflicht-Work-Units nicht freigegeben werden. Wenn Supporting-Contract und Primary-Contract konkurrieren, muss der tatsächliche Owner klären; P07 wählt keine neue Priorität. Semantische Abweichungen können eine manuelle Review erfordern, selbst wenn IDs und Hashes formal passen.

## Konsistenz mit anderen Dateien
Jede Work Unit in `AGENTS.md` muss in der Context Map existieren und in `ACCEPTANCE.md` nachweisbar abgedeckt werden. Acceptance darf nur Testpflichten enthalten, deren Source/Context vorhanden ist. Änderungen an `CONTEXT.md` nach Gate-B-Approval ergeben eine neue Docs-Revision; die bisherige Freigabe gilt ausschließlich für die zuvor geprüften Bytes.
