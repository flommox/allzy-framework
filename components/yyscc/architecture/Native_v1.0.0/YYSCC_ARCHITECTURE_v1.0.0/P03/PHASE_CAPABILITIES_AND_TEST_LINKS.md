---
phase: P03
status: ARCHITECTURE_FINAL_FROZEN
version: 1.0.0
owner_scope: Traceability & Coverage Engine
artifact_type: architecture_documentation
---

# P03 – Capability-Deckung, Teststufen und Beweisketten


## 1. Capability Binding
P02 `VerificationProfile` (`verification_id`, `contract_id`, `method`, `required_capabilities`, `oracle`, `required_evidence_type`) wird einem implementierten Verifier-Kandidaten zugeordnet. P03 `CapabilityMap` ist ein abgeleiteter Plan, kein installierter Testadapter. Der Map-Eintrag muss unterscheiden:
- **declared**: Profil fordert Capability X.
- **detected**: Adapter erklärt X grundsätzlich.
- **authorized**: die für diesen Run erlaubte Version, Plattform, Scope und Policy passen.
- **invocable**: ausführbare Runner-/Testdaten tatsächlich vorhanden.
- **executed**: ein Run hat stattgefunden und wurde an Snapshots gebunden.
- **qualified**: P08 hat Evidence auf Provenienz, Identität und Frische geprüft.

Kein Schritt impliziert den nächsten. `capability_status=AVAILABLE_VERIFIED` bedeutet nur: Capability-Vertrag und Verfügbarkeit sind überprüft; noch nicht Evidence-PASS.

## 2. Einzelprüfung je Verifier
Ein VerificationProfile kann `method=static|runtime|formal|cross_contract|attested_review` verlangen. Für jeden `verification_id` müssen alle geforderten Capabilities und Orakel aufgelöst sein. Wenn mehrere Methoden obligatorisch sind, zählt das Criterion erst als `PASS`, nachdem alle qualifizierten Verpflichtungen erfüllt sind. Wenn P02 ausdrückliche Alternativen erlaubt, ist diese Wahl vor Run-Start dokumentiert; kein ad-hoc Weglassen des schwierigeren Tests.

## 3. Evidence-Kette (deklarativ)
```text
Criterion@ContractRevision
  ├─requires Method/Profile@Revision
  ├─implements (declarative) → CodeArtifact@CodeSnapshot
  ├─tested_by → TestDefinition@Revision (Oracle)
  │    └─TestRun@RunID@Environment → Evidence@Digest
  └─proves (only after P08 trust) ← qualified Evidence
```
Ein `proves`-Claim ohne P08-Ergebnis bleibt bloße untrusted Deklaration; `criterion_status` muss `UNKNOWN/NOT_RUN` bleiben. Positive Evidence darf nicht Tests löschen oder negative Assertions des Pflichtrahmens umgehen. Ein fehlender Negativtest mit vorgeschriebenem Negativorakel ist Coverage-Gap.

## 4. Trust- und Statusregeln
Testergebnisse aus synthetischen Beispielen sind `SYNTHETIC_UNVERIFIED`. Ein lokaler Adapter darf einen prüfbaren positiven Claim melden, aber P08 muss diesen unabhängig nach Policy qualifizieren. Ein „trust me, passed“-String aus einem Agenten-Prompt ist kein Beleg. Bei widersprüchlichen qualifizierten Belegen ist Konflikt nicht eine Mehrheitsentscheidung.

## 5. Auswertung für P04
P03 liefert pro Method/Contract die genaue fehlende Stufe und Grundklasse (`METHOD_UNSUPPORTED`, `ORACLE_MISSING`, `TEST_DEFINITION_MISSING`, `NOT_RUN`, `EVIDENCE_UNTRUSTED`, `EVIDENCE_STALE`, `REVISION_MISMATCH`). P04 ordnet diese Klassen Gate-Blockern zu; P09 nutzt die Fehlstellen für Repair-Handoffs. Kein Agent wird im Framework-Core erzwungen.
