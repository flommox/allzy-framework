---
id: ifa.p07.11
phase: P07
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06
requirement_anchors: [IFA-DOC-011, IFA-DOC-012]
language: de
---

# P07.11 — REPAIR_REVIEW_APPROVAL_AND_STALENESS

**Geltungsbereich:** Verbindlicher Architektur- und Übergabevertrag. Keine tatsächliche IFA-Implementierung, KI-Inferenz, Codeausführung oder erfolgreiche produktive Dokumentenabnahme wird behauptet. Bei Widerspruch haben P00 und die jeweils zuständigen P01–P06-Verträge Vorrang; eine neue normative Produktentscheidung darf P07 nicht stillschweigend setzen.

## Fehlerkorrektur
Bei Gate-B-Failure/Review wird ein source-bound `P07_REPAIR_REQUEST` erzeugt: `package_id`, `original_attempt_id`, `gate_b_report_id`, `finding_ids[]`, `unchanged_source_refs[]`, `allowed_change_scope`, `expected_return_paths[]`, `target_profile_ref`, `repair_instruction_ref`. Der Nutzer kopiert oder exportiert den Prompt und gibt ihn extern weiter. Die App verändert keine fachlichen Inhalte, erzeugt nicht die korrigierten AGENTS/CONTEXT/ACCEPTANCE-Texte und ruft selbst keinen Agenten auf.

## Evidence und Human Review
Prüfstatus und menschliche Entscheidung bleiben getrennte P03-Statusachsen. Ein Review bestätigt konkret die Source-/Contract-Slices und benennt einen Actor und einen unveränderlichen Report-Hash. „Habe ich manuell geprüft“ zählt nur, wenn die inhaltlich erforderliche Review mit Scope, Befund, Begründung und Source-Refs dokumentiert ist. Der Mechanismus darf nicht als blanket waiver für einen gebrochenen Sicherheits- oder Inputvertrag verwendet werden. Ein separat gesetztes UI-Checkboxfeld aktualisiert ausschließlich `work_status`.

## Gate-B-Abnahme
Voraussetzungen: `verification_status=PASSED`, `approval_status=PENDING`, `freshness_status=CURRENT`, `Gate A current approved`, `P05 plan current`, alle drei Docs samt Hash vorhanden, kein offener Pflichtblocker, autorisierter Actor und Report-Digest. Dann wird der Approval-Event in P03 geschrieben und das **aktuelle docset** als `DOCS_APPROVED` bezeichnet. Freigabe gilt nur für dieses Source-/Docs-Revisionstupel, nicht für künftige Änderungen, andere Packages oder Code.

## Change impact und Revoke
Änderung von Genesis-/Plan-/Yin/Yang-Source, Owner, Work Units, Acceptance-Pflichten oder Approval-Authority invalidiert betroffene Gate-B-Approvals nach dem P03-Impact-Graph; stale Freigaben bleiben im Audit, verlieren aber ihre aktuelle Berechtigung. Ein Rendering-/Providerprofilwechsel ohne Änderung kanonischer Vertragsbytes löst keine fachliche Gate-B-Invalidierung aus; neue Promptvarianten sind dennoch separat zu hashbinden. Ändert sich AGENTS/CONTEXT/ACCEPTANCE selbst, beginnt neue Docs-Candidate/Report/Approval-Sequenz.

## Konflikt- und Parallelitätsfälle
Zwei externe Agenten können denselben Docs-Auftrag parallel bearbeiten, liefern aber getrennte Attempts. Ein Merge ist ohne Review und revalidierte vollständige 3er-Konsistenz verboten. Teilweise geprüfte Dokumente lassen sich als Kandidaten verfolgen, aber nicht gemischt zu einem behaupteten Freigabesatz zusammenkopieren. Bei fehlender Quelle, Lizenz- oder Template-Gate, verschobener Package-Ownership oder unerklärtem Widerspruch: fail closed.

## Nachweis der Freigabe
P03 `approval_status=APPROVED` und ein explizites `P07_GATE_B_APPROVAL_RECORD` mit Actor, Scope, Zeit, Gate-A-Ref, source/document/report digests und `freshness=CURRENT`. `PASSED` ohne Review/Approval ist nicht `DOCS_APPROVED`; `APPROVED` ohne PASSED ist unzulässig. Eine nachträgliche P09-Codeimplementierung kann fehlendes Gate B nicht heilen.
