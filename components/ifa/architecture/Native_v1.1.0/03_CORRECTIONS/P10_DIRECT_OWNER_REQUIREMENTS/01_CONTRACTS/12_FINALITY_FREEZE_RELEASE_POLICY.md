---
id: ifa.p10.12_finality_freeze_release_policy
title: "P10.12 — Abschluss-, Freeze-, Publikations- und Runtime-Gates"
version: 1.1.0
phase: P10
status: ARCHITECTURE_NORMATIVE_DOCUMENTED_NOT_IMPLEMENTED
document_type: normative_architecture

requirements:
  - IFA-AUD-001
  - IFA-AUD-002
  - IFA-AUD-005
  - IFA-AUD-006
  - IFA-AUD-007
  - IFA-AUD-008
---

# P10.12 — Abschluss-, Freeze-, Publikations- und Runtime-Gates

**Authority:** P00 v1.0.0 und die unveränderten P01–P09-Originalverträge; P10 ist ausschließlich für Querschnittssicherheit, QA, Nachweise und Freeze-Governance zuständig. **Keine Änderung** an bestehenden Owner-Verträgen. **Produktgrenze:** IFA konfiguriert, paketiert, importiert, prüft und dokumentiert; sie führt keine KI, Agenten, Build-, Test- oder Projektprogramme aus.

## Eigenständige Freigabeklassen
| Klasse | Erforderliche Beweise | Keine Ableitung aus |
|---|---|---|
| Dokumentationsaudit | P00–P09 Source-Locks, 132/40 Mirror, P10-18 Owner-Coverage, schema-/Fixture-Checks, genaue Auditstatistik | Aussagen vorheriger Assistenten |
| Architektur-Freeze | Dokumentationsaudit bestanden, keine offenen Architektur-BLOCKER, Owner-/Reviewfreigabe gebunden an genauen SHA-Stand | nur vorhandene ZIP, automatisch grüne Checkboxes |
| Öffentliche Distribution | zusätzliche geprüft zulässige Lizenz für enthaltene Fremd-/Altquellen oder auditierter lizenzreiner Repack, Rechte-/Privacy-Audit | Hash oder Besitz einer lokalen Kopie |
| Code-/Runtime-Freigabe | echte App-Implementierung, Tests, Security-, UX-, Offline- und Recovery-Nachweise, signierte/prüfbare externe Evidenz | synthetische Schema-Fixtures |
| Produkt-/Release-Freigabe | vom Projektinhaber genehmigte Plattform-Builds, Integrations-/Security- und Produktionsanforderungen plus Runtime-Report | individueller Package-Abschluss |

## Entscheidung bei P10-Abschluss
P10 soll die gesamte Architektur liefern und die Dokumentationsprüfung tatsächlich durchführen. Solange weder die öffentliche Weitergabelizenz historischer Templatebytes noch ein expliziter finaler Owner-Freeze-Approval vorliegt, ist eine ungeprüfte `ARCHITECTURE_FINAL_FROZEN_AND_PUBLIC_RELEASE_READY`-Behauptung unzulässig. Empfohlener Status ist `ARCHITECTURE_FINAL_CANDIDATE` mit `DOCUMENTATION_AUDIT_PASS` (nur wenn reproduzierbar) und separaten `PUBLIC_DISTRIBUTION_BLOCKED`, `APPLICATION_RUNTIME_NOT_TESTED`. Ein Benutzer kann den endgültigen Architektur-Freeze nach Sichtung der Finding-/Open-Point-Liste separat genehmigen; Quelle und Hash werden an die Entscheidung gebunden.

## Kategorie offener Punkte
* **ARCH_BLOCKER**: widersprüchliche verbindliche Source-of-Truth-Regel oder fehlender Vertrag, der zur konsistenten Architektur benötigt wird. Kein Freeze.
* **RELEASE_BLOCKER**: Lizenz-/Privacy-/Security-/Repository-Auslieferungs-Nachweis fehlt. Keine öffentliche Distribution, auch wenn Architektur kohärent ist.
* **RUNTIME_BLOCKER**: tatsächliche Implementation, Plattform-/OS-Limits, Integrations-/Test-Attestation fehlen. Kein Produktpass.
* **IMPLEMENTATION_CHOICE**: erlaubte konkrete Runtime-/DB-/Parser-/UX-Option, kein versteckter Owner-Konflikt; per späterer Implementation zu entscheiden.
* **HUMAN_REVIEW_REQUIRED**: nicht deterministisch beurteilbare Fachentscheidung oder formaler Final-Approval durch berechtigten Owner.

## Phase-P10-Definition of Done
1. Alle zehn Originalarchive mit unverändertem SHA-256 anliegend und auditierbar.
2. Alle zwölf P10-Vertragsdokumente und P10-Owner Requirements/Decisions versioniert.
3. Jede der 132 P00-Requirement-IDs exakt einem unveränderten Owner zugeordnet; P10-eigene 18 Anforderungen explizit in Contract-/Testmatrix.
4. Ausgeführte syntaktische, hash-/schema- und Referenz-Negativprüfungen getrennt von späteren Runtime-Tests.
5. Reale Querschnittsfindings und offenen Entscheidungen mit Auswirkungen auf Architektur-Freeze, Runtime und öffentliche Weitergabe klassifiziert.
6. Finales ZIP und extrahierte eigene Dateien bitgenau manifestgebunden.
7. Kein falscher Agent-/Code-/Runtime-/Lizenz-PASS; keine Produktscope-Erweiterung.

## Nach P10
Eine Implementierung würde erst durch einen neuen, expliziten Auftrag beginnen. Sie muss reale Benutzerdaten, echte Parser- und Renderingimplementierungen, Laufzeit-Security-Suites, Wiederherstellung, A11y und sichere externe Tools testen. Bis dahin ist `NOT_IMPLEMENTED` bindend.

**Normative Requirement-Zuordnung (P10-Korrektur v1.1.0):** `IFA-AUD-001`, `IFA-AUD-002`, `IFA-AUD-005`, `IFA-AUD-006`, `IFA-AUD-007`, `IFA-AUD-008`. Die IDs sind jetzt direkt in dieser Vertragsrevision verankert; die inhaltliche Regel bleibt unverändert.
