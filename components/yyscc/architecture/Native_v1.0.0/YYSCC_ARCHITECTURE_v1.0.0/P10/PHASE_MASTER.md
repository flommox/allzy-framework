---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---


# P10 – Vollständiger Architektur- und Schnittstellenmaster

## 1. Auftrag / Scope
P10 ist die **öffentliche, anbieter-, sprach-, repository-, betriebssystem- und produktunabhängige Integrationsschicht** des Yin/Yang Spec-to-Code Conformance Checkers (YYSCC). P10 ermöglicht die Bedienung und den Export der bereits definierten P00–P09-Prüf- und Repair-Verträge. P10 ist keine neue Prüfinstanz; nur P04 besitzt die normativ bindende Gate-Entscheidungsautorität. P08 qualifiziert Evidence und P09 erstellt Repair-Handoffs. Exportformate und Transportadapter dürfen deren Wahrheitsgehalt niemals verändern.

## 2. Normative Rangfolge
1. P00-Frozen-Baseline und P00-Requirement-Owner-Zuordnungen; 2. P04/P08/P09 tatsächliche FINAL-Verträge in unveränderten Archiven; 3. alle transitiven P01–P07 FINAL-Verträge; 4. eigene P10 Owner-Normen; 5. unverbindliche Drittformat-Konventionen, Beispielcode und Hostkonfiguration.
Ein Widerspruch zu einer höheren Ebene blockiert P10-FINAL und muss als normativer Change-Fall adressiert werden. Konsumenten können Host-Policies verschärfen, dürfen aber keine intrinsischen `BLOCKED`-Ergebnisse in `PASS` umdeuten.

## 3. Normative Funktionsinvarianten
- **Invariant I01:** `VerificationReport` (P00) und `GateDecision` (P04) sind unveränderte semantische Quellen; jeder Export besitzt die exakte `run_id`-, `report_id`-, Baseline- und Artefakt-Digest-Bindung.
- **Invariant I02:** JSON ist der kanonische Conformance-Result-Contract. Andere Formate sind nur Projektionen, nie autoritative Gate-Nachweise.
- **Invariant I03:** Ein CI-Job darf nur freigeben, wenn ein P04-Release-`PASS` aus exakt demselben verriegelten Scope mit P08-qualifizierter Evidence und gültigem Status konsumiert wurde. Exitcode allein reicht als nicht manipulationssicherer Release-Nachweis nicht aus.
- **Invariant I04:** `UNKNOWN`, `NOT_RUN`, `ERROR`, Spec-Konflikte, unaufgelöste Trust-Probleme und partielle Läufe sind nicht erfolgreich. Diagnostic-`PASS` oder ein Parser-`VALID` ist niemals Release-`PASS`.
- **Invariant I05:** Standardnutzung funktioniert lokal mit Dateien und stdio. Netzwerk, Zugangskonto, API-Server, Datenbank, Telemetrie, Drittprodukt oder proprietäres SDK sind für Core-Funktionen keine Pflicht.
- **Invariant I06:** Adapter sind klar deklarierte Capabilities, nicht Trusted-by-Name. Unsupported/Failed Probe wird `UNKNOWN`/`BLOCKED`, nicht automatisch Fallback-`PASS`.
- **Invariant I07:** P09-Handoffs werden byte- und semantikbewusst transportiert. Zustellung, Empfang, angebliche Reparatur und geprüfter Nachlauf sind getrennte Zustände.
- **Invariant I08:** Source-/Agententext ist potenziell feindlich; jeder Renderer und jeder API/CLI-Pfad behandelt ihn als Daten. Unautorisierte Netzwerk-/Datei-/Prozessaktionen sind verboten.
- **Invariant I09:** Fremde Evidence wird nie allein aufgrund eines JSON-Feldes, einer `PASS`-Zeichenfolge oder einer Transportquittung übernommen.
- **Invariant I10:** Exportierte Bündel deklarieren Vollständigkeit, ausgelassene Inhalte, Abhängigkeiten, Digest-Algorithmus, Snapshot-/Trust-Zeit und Revalidierungsbedarf.
- **Invariant I11:** Rückwärtskompatibilität wird über Schema-Version, SemVer-Regeln und explizite Migration entschieden. Kein silently coerced Enum, kein stilles Weglassen von Pflichtfeldern.
- **Invariant I12:** Alle Ausgänge bleiben an den originalen read-only Input-Snapshot gebunden; Rendering darf weder Datenquelle noch Nachweise verändern.

## 4. Ports / Interaktionen
`PublicCLI` (P10) → `VerificationRequest` (P00) / `GateDecision` (P04); `ReportReader` (P10) → `VerificationReport` + `EvidenceManifest` (P00/P08); `Renderer` (P10) → `ProjectionRecord` + `RenderedArtifact`; `HandoffExporter` (P10) → `RepairEnvelope` (P09); `CapabilityBroker` (P10) → `AdapterDescriptor` (P00), `Probe` (P10), `TrustPolicy` (P08); `CIAdapter` (P10) → `GateDecision` + lokale Host-Freigabe; `ForeignEvidenceImporter` (P10) → P08-Qualifikationspfad. Implementierung in einer oder mehreren Prozessen ist optional; Portnamen sind keine Bindung an Framework oder Programmiersprache.

## 5. CLI / CI Regel zum Exitcode-Ambiguitätspunkt
Die P00 formuliert `0 ausschließlich gate_status=PASS`, nennt gleichzeitig Utility-Verben (`validate`, `report`, `handoff`, `inspect`), die gar keinen Release-Gate-Status berechnen. P10 präzisiert **ohne Neuinterpretation eines blockierten Verifikationslaufs** zwei unabhängige Dimensionen: `command_status` (Utility-Operation ausgeführt oder nicht) und `gate_status` (allein P04). Für `verify --mode release` gelten unverändert die P00-Exitcodes 0/1/2/3/4. Für reine Utility-Verben kann Exitcode 0 ausschließlich erfolgreiche *Bedienung* bedeuten, niemals Codekonformität; sie müssen `command_kind=UTILITY` und `gate_status=NOT_EVALUATED` ausgeben. CI darf nur das `verify`-Release-Ergebnis verarbeiten. Eine Umgebung, die jeden Exitcode 0 bedingungslos als Release-Freigabe interpretiert, ist nicht konform. Die Lesart der P00-Aussage wird im Cross-Audit als explizit dokumentierte Normauslegung geführt; sollte der P00-Owner eine universelle, verbübergreifende 0-Sperre beabsichtigen, ist der Einwand zur P12-Konsolidierung zu eskalieren – niemals per verdeckter Änderung der P00 zu lösen.

## 6. Ergebnisabbildung
Quelle: P00 `VerificationReport`, P04 `GateDecision`, P08 `EvidenceBatch`, P09 `RepairEnvelope`. P10 darf weder `PASS`, Counts, Findings, Contract-IDs, Klassifikation, Trust-Level, Baseline-Digests, Proof-Refs noch die Support-Capability-Matrix eigenmächtig verändern. Eine Projektion enthält ihren `source_sha256`, `source_schema_version`, `projection_version`, `losses[]`, `redaction_state` und `companion_manifest_ref`.

## 7. Bedrohungs- und Failure-Modell
Untrusted Source in HTML/XML; stdout/stderr-Secret-Leaks; SARIF-URI-Traversal; JUnit XML Entity-Angriffe; externe Evidence mit gefälschter Attestation; fehlender Adapter-Support; CI-Bypass; optional API-Replay; Supply-Chain-Drift; stale local bundle; unvollständiges Offline-Paket; Dateien außerhalb Root; Dateinamens-Kollisionen; paralleler Export auf gleiche Zielpfade; Report-Schema-Drift. P10 spezifiziert präventive Schnittstellenanforderungen; P11 übernimmt die zentrale Sicherheits- und Betriebsdurchprüfung und ändert P10 dabei nicht still.

## 8. Nichtziele
Keine Compiler-Implementierung, Parser- oder Semantikengine; keine ausgeführten Runtime-Tests; keine Auto-Fixes, Deployments, Merge- oder Release-Aktionen; kein eigener Identity-/Storage-/Cloud-Service; keine normative AI-Provider-Bindung; keine verpflichtende zentrale API; keine eigene Gate-Policy oder neue Pflichtprüfung außerhalb P00-Owner-Verträgen; keine Behauptung eines produktiven CLI-Binaries.

## 9. Definition of Done
Alle elf P10-Pflichtanforderungen aus P00 sind einer eindeutigen Owner-Norm, einem Validierungspfad und acht Positiv-/Negativszenarien zugeordnet. Die Schemas/Beispiele werden syntaktisch und objektübergreifend geprüft, die zehn Originalarchive sind byteidentisch integriert, Manifest und Re-Extract validiert, keine offenen P0/P1-Architekturfehler. Der Status ist nur `ARCHITECTURE_FINAL_FROZEN`; realer Produktbetrieb und unabhängige Third-Party-Audits stehen aus.
