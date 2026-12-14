---
project: Yin/Yang Spec-to-Code Conformance Checker
phase: P01
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
language: de
machine_keys: en
P00_version: 1.0.0
P00_sha256: e4870728abd5979e7eb738ed1808da5b2ab0392a53c2b09a80f79c47542faa78
---

# P01 – Normative System- und Verantwortungsverträge

## Vertrag P01-BC-001: Independent Core
Der prüfende Kern darf für eine lokale, dokumentierte Baseline mit verfügbaren lokalen Verifier-/Evidence-Artefakten weder Internetzugang noch Anbieteraccount, kommerzielles Abonnement, proprietäres SDK, spezifische Unternehmensdomain oder einen zentralen Plattformservice erfordern. Eine optionale Distribution/Integration darf eigene Abhängigkeiten haben, muss aber die Core-Nutzung unabhängig davon belassen. **Nicht gedeckt** heißt `UNKNOWN` oder anderer ausgewiesener Blocker, niemals selbst erfundener PASS.

## Vertrag P01-BC-002: Strict Post-Implementation Boundary
Ein autoritatives Gate-Resultat erfordert eine vor dem Prüflauf festgelegte, bekannte Yin/Yang-Baseline und einen realen referenzierbaren Code-Snapshot. Spec-Authoring, Planungsreviews oder bloße vorgeschlagene Patches dürfen Preflight-Diagnosen erhalten, jedoch keine für die spätere Implementierung wirksame `strict PASS`-Freigabe. Ändert sich Code oder Spec während oder nach dem Run, darf ein früheres PASS die geänderte Revision nicht abdecken.

## Vertrag P01-BC-003: Read-only Authority Separation
Checker-Core ist bezüglich geprüfter Spec und Source **read-only**. Test-Runtime-Adapter dürfen nur in einer isolierten, ausdrücklich genehmigten Arbeitskopie Änderungen ausführen; diese werden nicht als unbemerkte Mutation des geprüften Source-Snapshots behandelt. Die kontrollierte Erstellung privater Logs/Reports ist eine andere, gesondert autorisierte Nebenwirkung. Der Checker darf niemals automatisch Code reparieren, Vertragsnormen abschwächen oder Push/Deploy/Release auslösen.

## Vertrag P01-BC-004: Human/Agent Neutrality
Alle öffentlichen Request-/Result- und Repair-Konzepte sind maschinenlesbar und ohne ChatGPT-, Claude-, GitHub- oder sonstige anbieterspezifische Ausdrücke definiert. Ob ein Mensch, ein KI-Agent oder ein CI-System einen Auftrag erstellt, verändert nicht die Bedeutung von Status, Coverage, Authority oder Evidence. Nutzbare textuelle Ausgaben werden für Menschen ergänzt; die kanonische maschinenlesbare Repräsentation ist formatstabil zu spezifizieren (P10).

## Vertrag P01-BC-005: Capability Without Language Lock
Der Core wertet Prüfmethoden nach ihren **deklarativ ausgewiesenen Fähigkeiten und Trust-Voraussetzungen** aus. Programmiersprachen und Testframeworks sind keine globalen Normvorgaben. Eine angeblich unterstützte Capability kann nur für ihren nachweislich geprüften Vertragsumfang verwendet werden; fehlende oder unzureichende Capability führt zu einem sichtbaren Coverage-/Prüfblocker. P05/P06/P10 definieren den konkreten Adaptervertrag.

## Vertrag P01-BC-006: Offline/Storage Independence
Eine lokal vorliegende autorisierte Baseline, ein lokaler Source-Snapshot und lokal vorliegende bzw. lokal erzeugbare zugelassene Evidence müssen ohne verpflichtende Cloud, Datenbank, Internet oder Lizenzprüfung verarbeitet werden können. Temporäre lokale Outputs sind zulässig, aber nicht heimlich zu einem Remote-System zu übertragen. Wird eine ausdrücklich konfigurierte Remote-Capability benötigt, ist deren Nichtverfügbarkeit transparent zu behandeln, nicht durch eine neue Gesamt-Cloudpflicht zu ersetzen.

## Vertrag P01-BC-007: Adaptive Pattern Selection
Die Bewertung von Design-Patterns erfolgt **nur dann**, wenn der konkrete freigegebene Yang-Contract entsprechende überprüfbare Invarianten oder Strukturanforderungen als verbindlich markiert. Keines der beispielhaft im Framework diskutierten Patterns (z. B. Functional Core / Imperative Shell, Ports & Adapters oder Actor/Single-Writer) wird global zur Pflicht erhoben. Bei fehlender Norm darf eine bloße Stilpräferenz keinen Code-Failure erzeugen.

## Vertrag P01-BC-008: Smallest Safe Structure
Der Checker darf zur Prüfung kein künstliches Interface, Shell-Layer, zusätzliche Datenbank, vorgeschriebenes Monorepo, einen Pseudo-Snapshot oder ein redundant modelliertes Artefakt vom geprüften Projekt verlangen, sofern die betreffende Eigenschaft nicht durch einen autorisierten Contract begründet wird. Ein konkreter Nachweis der Source-Baseline darf dagegen verlangen, dass der tatsächlich geprüfte Bytebestand verifizierbar identifizierbar ist. **Traceability** rechtfertigt keinen generellen Architekturzwang für die Zielsoftware.

## Vertrag P01-BC-009: Open-Source-Friendly Distribution
Die öffentliche Core-Funktion darf nicht durch Produktpreis, Tarifstufe, Quota, Account oder verborgenes Hosted-Entitlement begrenzt werden. Die Wahl einer konkreten OSI-kompatiblen Lizenz, der tatsächliche Copyright-Status, Third-Party-Licenses und die Veröffentlichung sind separate Repository-Governance-Aufgaben. Das Ziel „open source“ darf nicht als bereits beschlossene Lizenz ausgegeben werden.

## Vertrag P01-BC-010: Repository Layout Independence
Quelle, Spec und Nachweise werden relativ zu einem explizit festgestellten Workspace-/Snapshot-Root und logischen Ressourcen-IDs referenziert. Ein Git-Checkout ist eine mögliche, nicht obligatorische Quelle. Absolute Pfade können in einer Laufzeitumgebung entstehen, sind aber nicht als kanonische portable Identitäten zu verwenden. Arbiträr injizierte Pfade und Symlinks, die die zugelassene Root-Grenze verlassen, sind Sicherheitsfragen für P08/P11.

## Vertrag P01-BC-011: Normativity Is Explicit
Alle Eingangsartefakte werden anhand einer autorisierten Klassifikation in bindende Regeln, nicht bindende Hinweise und Beispiele eingeordnet. Freitext, Demo-Code, Konventionsbeispiele und historische Tool-Entscheidungen werden nicht automatisch zur Vertragsnorm. In Zweifelsfällen wird ein Owner-Klärungsfall erzeugt; eine stillschweigende Norm-Erhebung ist verboten. Feldmodell, Contract Anchor und Schema-Syntax gehören P02.

## Vertrag P01-BC-012: Owner-Controlled Change
Während eines aktiven autoritativen Checks sind Norm-, Policy-, Code- und relevanter Environment-Bezug fixiert. Jede autorisierte Norm-/Scope-Änderung erfordert eine neue unterscheidbare Revision mit Verweis auf vorherige Version, Initiator/Owner-Entscheid und Grund. Ein Agent darf keine eigene Reparatur als stilles Rebaseline instrumentalisieren; die neue Revision startet einen neuen Prüflauf mit neuer Baseline-Identität. P02/P08 konkretisieren Hash-/Provenienzdetails.

## Konsequenzen für öffentliche Schnittstellen (keine P10-Vorwegnahme)
**Eingangsfamilien:** normative Baseline, Code-Snapshot, Policy, Capability-Beschreibungen und optional Evidence; Vorhandensein, Umfang und Vertrauensstatus müssen explizit sein. **Ausgangsfamilien:** Ergebnis/Status, Contract- und Code-Verknüpfungen, Findings, Coverage, Evidence-Referenzen, Reparaturhandoff, Lauf-ID, maschinenlesbarer Export. P01 fordert diese Informationen auf Produktlevel, spezifiziert aber keine endgültigen P02-/P10-Feldnamen oder Transportenums über die von P00 bereits eingefrorenen Entwürfe hinaus.

## Zugriff und Autorität – deklarative Leitplanken
| Logische Rolle | Erlaubte Handlung | Verbotener Kurzschluss |
|---|---|---|
| Contract Owner | normativen Stand vor Beginn genehmigen, Änderung formal versionieren | laufenden Baseline-Lock ohne neuen Check ersetzen |
| Implementation Agent | eigene Implementierung korrigieren, einen neuen Check anfordern | Gate-/Evidence-Datensätze als Selbstbeweis manipulieren |
| Verifier | nur genehmigten Scope mit ausgewiesener Capability bewerten | fehlende Prüfungen in PASS umklassifizieren |
| Reviewer | Beweise und Konflikte prüfen, Owner-Klärung eskalieren | unbewiesene Pflichtnorm als strict PASS freigeben |
| Gate Controller | Ergebnisse gemäß deklarierter Policy aggregieren | Spec-/Code-/Policy-Revisionen vermischen |
| External Consumer | Ergebnis einsehen und Freigabe extern durchsetzen | eigenen Merge-Erfolg als Checker-Gate-Befund ausgeben |

**Mehrfachrollen** sind für einfache lokale Projekte erlaubt, ohne die Pflichten zur Nicht-Selbstattestierung für kritische Evidence abzuschaffen. P08/P11 definieren konkrete Trust-Profile und Durchsetzungsregeln.

## Klassifikations- und Fehlergrenzen
1. `CODE_DEFECT`: belegte Implementierungsabweichung vom gültigen Contract → externe Reparatur.
2. `SPEC_CONFLICT`: widersprüchliche Owner-Norm → Vertrag klären, keine Code-Raten.
3. `COVERAGE_GAP` / `UNSUPPORTED_CAPABILITY`: Pflichtkriterium nicht hinreichend prüfbar → fehlende geeignete Prüfung/Capability beseitigen.
4. `INFRA_OR_TRUST_ERROR`: unsichere Ausführung, invalidierte Evidence oder Tool-Fehler → Umgebung/Trust klären.
Diese Klassennamen sind **P01-Produktbegriffe**, keine neu festgelegten Runtime-Enumwerte. Spätere Phasen legen die maschinenlesbare Klassifikation mit P00-Kompatibilität fest.

## Produktweite Invarianten (verpflichtende Mindestlogik)
- `strict PASS` verlangt wenigstens eine anwendbare, tatsächlich nachgewiesene Pflicht und vollständige Abdeckung der autorisierten Pflichtmenge.
- `no evidence` ist kein `PASS`; grüner CI-Status ohne konkrete Pflichtabdeckung ist kein `PASS`.
- `stale code / changed spec / changed policy` macht vorherige PASS-Aussagen für neue Zielstände unbrauchbar.
- `no adapter` führt nicht zu einer Sprachpflicht, sondern zum erklärbaren Prüf-Blocker.
- `AI suggestion` ist keine alleinige Entscheidungsautorität.
- `repair instruction` darf nur belegt behaupten, was nachgewiesen wurde; bei Spezifikationskonflikt wird der Owner adressiert.
- `untraced code` ist nur bei expliziter Closed-World-Norm unmittelbar ein Pflichtverstoß; ansonsten zunächst Review-Finding.
- Der Checker-Durchlauf wird durch sichere Controls begrenzt; ein scheiternder Runner ist kein stillschweigender PASS.
