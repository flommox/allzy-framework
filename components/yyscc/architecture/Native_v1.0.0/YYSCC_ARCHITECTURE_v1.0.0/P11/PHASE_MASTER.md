---
phase: P11
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_kind: architecture_documentation
owner_scope: SECURITY
---

# P11 – Security, Reliability & Operational Behavior: Kanonischer Master

## 1. Architekturrolle
P11 ist die abschließende Querschnittsphase vor dem P12-Gesamtaudit. Sie beschreibt, wie der universelle, vollständig unabhängige, öffentlich quelloffene Yin/Yang Spec-to-Code Conformance Checker (YYSCC) mit untrusted Repositories, gefährlichen Tests, unzuverlässigen Hosts, nicht vertrauenswürdigen Plugins, Provider-Outputs, personenbezogenen Daten und Betriebsfehlern umgehen **muss**, ohne eigenständig Code oder Yin/Yang zu ändern. Ausgeführt wird der Checker **nach** einer autorisiert festgezurrten Spezifikation und der Erstellung von Quellcode. P11 implementiert keinen Runner, keine Sandbox, keinen Kernel-Hardening-Agenten und keinen produktiven Checker.

## 2. Normative Zielinvarianten
- `INV-11-01` Kein Release-PASS ohne vollständige positive P04/P08-Gate-/Evidence-Bedingungen; ein sicherer Runner/Export allein ist nicht hinreichend.
- `INV-11-02` Untrusted Inputs besitzen keine Control-Plane-Autorität; `deny by default` für Write, Network, Exec Privileges und Escalation.
- `INV-11-03` Inputs/Policies/Source immutable; Outputs nur in zugewiesenen Roots, atomar und revisions-/digestgebunden.
- `INV-11-04` Keine geheimen oder nicht autorisierten personenbezogenen Bytes in Logs, Exports, Handoffs oder KI-Kanälen; Redaction verändert Digests und bewahrt Provenienz.
- `INV-11-05` Fehlende/ungeprüfte Sicherheitsfähigkeit sowie jeden Timeout, Crash, Drift und unvollständigen Run als Blocker behandeln.
- `INV-11-06` Der lokale Offline-/Headless-Pfad bleibt vollständig; optionaler Remote-Adapter erfordert eng begrenzte, zeitliche Zustimmung.
- `INV-11-07` SHA-256, Signaturprüfung und Trust Policy sind getrennte Kontrollen. Attestations bleiben P08-owned.
- `INV-11-08` Kein ungeprüftes Archiv/Remote ResourceRef/XXE/Symlink kann Dateigrenzen überschreiten oder den Host unbemerkt kompromittieren.
- `INV-11-09` Security-Fehler dürfen zu keinem weicheren Fallback und keine unverifizierte alte PASS-Wiederverwendung führen.
- `INV-11-10` Retry/Recovery ist idempotent und kann höchstens eine autoritative Gate-Entscheidung je gesperrtem Run-Scope erzeugen.
- `INV-11-11` Alle Normen bleiben framework-neutral; weder Produktcode noch Account, Cloud, Containerplattform, bestimmte Sprache oder GUI sind verpflichtend.
- `INV-11-12` Alle 12 P00-MUST-Requirements besitzen Owner-Contract, Nachweismethode, Negative-Testfälle und P12-Handoff.

## 3. Akteure / Vertrauensordnung
Normativ: autorisierte Spec-/Policy-Owner > unveränderlicher P02 Baseline Lock > Host Security Policy (nur innerhalb der autorisierten Grenzen) > P04 Gate/P08 Evidence Qualification > fachliche P05/P06/P07 Claims > nachgelagerte P09/P10 Handoffs. Diese Ordnung ist keine blind transitive Credential-Delegation. In der praktischen Trust-Domain-Matrix dürfen ausschließlich explizit berechtigte Akteure die jeweils dokumentierten Übergänge erzeugen; ein LLM-Review kann eine Quelle nicht signieren.

## 4. Safety- / Liveness-Modell
**Safety:** ein blockierter oder unklarer Run darf keinen gültigen PASS veröffentlichen; keine Datenexfiltration; keine Source-Mutation; keine Impersonation; keine ungültige Evidence-Qualifizierung. **Liveness:** ein Run terminiert innerhalb endlicher operator-konfigurierter Ressourcen oder landet in einem dokumentierten `ERROR/BLOCKED`, einschließlich Child Cleanup oder einer ausdrücklich als unvollständig markierten Cleanup-Störung. Diese Garantien sind spezifiziert und erfordern später reale Tests im jeweiligen Host.

## 5. Closed/Open-World-Auslegung
Der Checker beurteilt ausschließlich den revisionsgebundenen P02/P03-Pflichtumfang. Ein unerwarteter Cloudzugriff oder gefährlicher Output ist ein Sicherheitsrisiko unabhängig davon, ob Yang die Funktion benennt. P11 darf aber keine neue produktfachliche Yin/Yang-Pflichtanforderung durch Verdacht oder KI-Gutachten erfinden. Sicherheitsverstöße gegen die autorisierte Host-Policy blockieren die Durchführung/Qualifikation, bis der Policy-/Spec-Owner das Problem behoben hat.

## 6. Vertragsschichten
`PHASE_CONTRACTS.md` enthält 12 P11-Contracts; je Contract existiert ein eigenes Eigentümerdokument und eine JSON-Schemafamilie. `PHASE_THREAT_MODEL.md` dokumentiert Angriffsketten, `PHASE_OPERATIONAL_ASSURANCE.md` den Lifecycle, `PHASE_CROSS_OWNER_AUDIT.md` die Übergänge zu anderen Phasen. `AUDIT/PLANNED_P11_TESTS.json` spezifiziert 96 Produkt-Abnahmeszenarien, aber führt **keines** davon aus. `AUDIT/validate_p11.py` prüft lediglich das Architekturartefakt und synthetische Fixture-Semantik.

## 7. Release-/Architektur-Freeze-Grenze
Nur die Phase-Dokumentation kann nach interner Referenz-, Schema-, Fixture- und ZIP-Integritätskontrolle `ARCHITECTURE_FINAL_FROZEN` beanspruchen. Ein produktiver `100% CONFORMANCE PASS`, ein realer Sandbox-Pentest, eine DSGVO-/WCAG-Zertifizierung und ein unabhängiger Auditor sind **nicht** belegt. P12 muss alle P01–P11 auf Normkonflikte, Ownership, offene P00-Auslegungen und Gesamtarchitektur überprüfen; bis dahin ist kein Gesamt-Architecture-Freeze nachgewiesen.
