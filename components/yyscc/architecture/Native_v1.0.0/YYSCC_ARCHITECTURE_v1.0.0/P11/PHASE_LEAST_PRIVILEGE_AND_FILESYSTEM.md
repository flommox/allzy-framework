---
phase: P11
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: normative_architecture_documentation
contract_id: P11-SEC-004
requirement_id: YYSCC-SEC-004
---

# P11-SEC-004 – Minimal Privilege & Read-only Enforcement

**Owner:** P11 / `SECURITY` · **Normative Quelle:** P00 `YYSCC-SEC-004` · **Status:** Architektur spezifiziert, nicht produktiv implementiert.

## Normativer Zweck
Der Checker ist prüfend, nicht implementierend. Deshalb werden **Eingangsquellen und Normdateien nie mutiert**. Benötigte Outputs (Reports, isolierte Tests, Audits) liegen ausschließlich in getrennten, explizit autorisierten Roots. Eingehende Tool-Scopes und gespeicherte Access-Tokens dürfen nicht durch Reportinhalte erweitert werden.

## Capability-Grenzen
Jede Fähigkeit wird granular erlaubt: `SOURCE_READ`, `SPEC_READ`, `REPORT_WRITE`, `TEMP_WRITE`, `EVIDENCE_READ`, `CONTROL_POLICY_READ`, `NETWORK_CONNECT`, `RUN_CHILD`. Ein Lease enthält `subject_id`, `purpose`, Root/Handle-Bindung, Ablauf, `run_id`, `policy_digest`, `deny_symlink_escape` und `revocable`. `SOURCE_WRITE`, `POLICY_WRITE` und `GATE_OVERRIDE` existieren im Checker-Repair-Context nicht als freigebbare Capability. Codeänderungen erfolgen durch **externe** Agents außerhalb von YYSCC.

## Path-Races und atomare Writes
Dateizugriff erfolgt, soweit Plattform möglich, per Directory-Handle und no-follow-Semantik, nicht nur durch einmaliges `realpath()`; parallele Symlink-/Rename-Attacken müssen vor dem Öffnen oder vor Commit erkannt werden. Dateien mit Sondertyp (Device/Pipe/Socket), Volume-Roottreffer, UNC-Pfade, gleichnamige Dateien bei Casefold und Hardlink-Verknüpfungen in fremde Roots sind zu verweigern. Ein Report-Write nutzt Tempfile im genehmigten Zielverzeichnis, flush/fsync nach Host-Anforderungen und atomaren Rename/Replace ohne Source-Overwrite; bei Fehler bleibt die alte Datei unverändert.

## Sicherheitsbeobachtung
Der Host stellt einen prüfbaren Capability-Probe bereit: tatsächliche ACL/Mount-Probe statt allein angegebener Flags. Scheitert Readonly oder Root-Enforcement, wird die betroffene Prüfung `BLOCKED`. Unter Windows, macOS und Linux dürfen andere Mechanismen verwendet werden, aber die **Wirkungsgrenze** muss gleichwertig durch Tests belegt werden; andernfalls wird die Capability als nicht unterstützt markiert.

## Negative Tests
Source beim Report-Commit überschrieben, `../../` im Output-Pfad, Hardlink auf private Credentials, Symlink-Swap zwischen Prüfung und Öffnung, durch Parent-Verzeichnisrechte verursachter Write und ein Adapter mit implizitem Home-Zugriff sind alle unzulässig.


## Owner-/Gate-Grenze
Das Dokument normiert ausschließlich die P11-Betriebs- und Sicherheitsgrenze. P02/P03 definieren Baseline/Abdeckung, P04 entscheidet das Release-Gate, P05/P06 liefern Prüfkandidaten, P07 KI-Advisories, P08 qualifiziert Evidenz, P09 übergibt Reparaturen, P10 stellt Exporte und Integrationsports bereit. Keine P11-Kontrolle darf eine positive Release-Entscheidung allein erzeugen. Unbekannte Hostfähigkeiten bleiben blockierende Unsicherheit.
