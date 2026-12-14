---
id: ifa.p06.05
phase: P06
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05
requirement_anchors: [IFA-YYA-005, IFA-YYA-006, IFA-YYA-010]
language: de
---

# P06.05 — YANG_CONTRACT

**Normstatus:** Verbindlicher P06-Architekturvertrag. Keine Softwareimplementierung und kein erfolgreicher Laufzeit- oder KI-Test wird behauptet. Normative Vorphasen bleiben byteunverändert; diese Phase besitzt ausschließlich die Yin/Yang-Auftragserstellung, Eingangsprüfung, Gate-A-Abnahme, Reparatur und Übergabe an P07.

## Yang als technischer Vollvertrag
Yang ist ein **vollständiger englischsprachiger technischer Vertrag**, nicht ein lockerer Code-Chatprompt. Seine Aufgaben umfassen: Scope/Purpose und Domain Context, Interfaces/APIs/Inputs/Outputs, deterministische Decisions, Pure Functional Core, erlaubte `actions` für den Imperative Shell, Data/State, Invariants, Idempotency/Concurrency, Auth/Privacy/Security, Errors/Recovery, Configuration, Observability, Testmatrix, Acceptance-Hooks, Source/Trace-Map, offene Unklarheiten, Preflight/Handoff Notes und geschützte technische Implementierungsfreiheit. Es ist kein Implementierungscode, keine Agentenlaufzeit und kein eigenständig autorisierter Produktentscheid.

## Herkunft
Jede normative Yang-Regel verweist auf einen gültigen Yin-Slice oder eine bereits bestehende Framework-Norm. Ein Yang-Codepath darf kein neues Human Intent erfinden. Bei Widerspruch zwischen dokumentierter Genesis und Yin darf Yang nicht durch selbst erfundene Interpretation entscheiden; `UNRESOLVED_CONTRACT_GAP`, Review anfordern. Proprietäre Anbieter werden nicht zu Pflichtabhängigkeiten.

## Full/Compact-Regeln
Ein eigener Artefakttyp `COMPACT_YANG` existiert **nicht**. Das kombinierte `YIN_YANG_COMPACT` ist nur in der P05/P06 genehmigten begrenzten Scope-Klasse zulässig. Auth, Security, Payment, Privacy, irreversiblen Mutationen, verteilten Reconciliation-Regeln, APIs und kritischer Persistenz dürfen nicht durch `DIRECT_SCOPED_PROMPT` umgangen werden; bei erkennbar unvollständigem Scope erfordert Gate A volle technische Verträge.

## Sprachregel
Englisch gilt für Yang-Vertragsprosa, technische Keys ohnehin. Beispiele/Strings in lokalisierten Endprodukten bleiben Inhalte und müssen nicht unnötig in Englisch umgewandelt werden. Ein als Englisch deklariertes, überwiegend deutschsprachig erstelltes Yang benötigt `LANGUAGE_REVIEW_FAILED`/Korrektur. Bei uneindeutigem Language Detector: `NEEDS_REVIEW` statt false PASS.

## Tests und Side Effects
Jede sicherheits-/autorisierungsrelevante Regel braucht positive und negative Akzeptanzfälle, einschließlich negativen Rechten, manipulierten Inputs, Idempotency und Fehlerpfaden, sofern anwendbar. Unspezifizierte irreversible Actions, unbekannte Nebenwirkungen oder Implementierungsfreiheit, die erforderliche Invarianten bricht, verhindern Approval.
