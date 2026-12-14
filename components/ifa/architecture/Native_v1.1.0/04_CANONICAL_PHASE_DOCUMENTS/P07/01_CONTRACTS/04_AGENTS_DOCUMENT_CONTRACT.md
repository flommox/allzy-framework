---
id: ifa.p07.04
phase: P07
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06
requirement_anchors: [IFA-DOC-001, IFA-DOC-005, IFA-DOC-008]
language: de
---

# P07.04 — AGENTS_DOCUMENT_CONTRACT

**Geltungsbereich:** Verbindlicher Architektur- und Übergabevertrag. Keine tatsächliche IFA-Implementierung, KI-Inferenz, Codeausführung oder erfolgreiche produktive Dokumentenabnahme wird behauptet. Bei Widerspruch haben P00 und die jeweils zuständigen P01–P06-Verträge Vorrang; eine neue normative Produktentscheidung darf P07 nicht stillschweigend setzen.

## Bedeutung
`AGENTS.md` ist das agentenneutrale **stable execution manifest** eines bestehenden Packages. Keine Modell-spezifischen Prompttricks, keine neue Architektur, kein autonomer Agent, kein Request zur Erstellung von Code während der Dokumentationsphase. Alle fachlichen Aussagen lassen sich bis zum approved Plan oder zu Yin/Yang verfolgen. Ein Agent darf technische Implementierungsentscheidungen, die Yang ausdrücklich offenhält, später frei treffen.

## Pflichtabschnitte
1. **Package Identity:** `package_id`, `name`, `wave`/Reihenfolge sofern kanonisch vorhanden, Ziel, Ursprung, `project_id`, `source_snapshot_ref` und Version.
2. **Execution Boundary:** Primary Scope / Guard Scope / Supporting Scope (consumption-only), Ownership, Must-Not-Change, relevante Invarianten und unveränderliche Vertragsgrenzen.
3. **Prerequisites:** benannte Upstream Packages/Work Units, consumed handoffs und tatsächliche Versionsreferenzen; keine erfundenen Abhängigkeiten.
4. **Work Unit Manifest:** Für **jede** zugehörige Work Unit: ID, Name, Reihenfolge oder Parallelgruppe soweit definiert, Ziel, Scope, Obligation Slices, Prereqs, `Consumes`, `Provides`, Must-Not-Change, Testkategorien, Completion Signals, Nachweise, Risikoeinschätzung soweit durch Quellen belegt.
5. **Work Unit Selection Rule:** **Genau eine** explizit benannte Unit pro tatsächlichem Code-Agenten-Aufruf. Ungenannte oder nicht freigegebene Units sind nicht implizit ausführbar.
6. **Authority/Boundaries:** `CONTEXT.md` und angehängte freigegebene Verträge liefern Authority; Supporting-Slices sind nur Konsumkontext. Kein Package-Bundle darf Source-of-Truth an Stelle von Genesis/Yin/Yang werden.
7. **Package Completion:** Alle erforderlichen Units, Handoffs, Tests und Invarianten nachweislich erfüllt; ein Teilabschluss ist kein Packageabschluss.

## Maschinenlesbare Referenzanker
Im Transportmanifest werden `package_id`, `work_unit_ids[]`, `primary_scope_ids[]`, `guard_scope_ids[]`, `supporting_scope_ids[]`, `prerequisite_package_ids[]`, `source_sha256[]` separat indexiert. Im Markdown sollen diese IDs deutlich erkennbar sein. Das JSON-Index ist ein **Extraktions- und Prüfindex** und kann keine fehlende Textpflicht „magisch“ ersetzen. Ein Prüfer liest die tatsächlichen Bytes und vergleicht sie mit den Indexeinträgen. Ein Inhaltskonflikt ist `FAILED`, nicht ein stilles Re-Write.

## Negativfälle
Fehlt eine Work Unit, ist die Liste verkürzt, wurde eine zusätzliche ID erfunden, ändert sich der Package Owner, wird ein Supporting Scope als Primary umgedeutet oder fehlen Must-Not-Change-/Prerequisite-Regeln, ist Gate B objektiv fehlerhaft. Ein ausgefüllter Tabellenplatzhalter oder eine erfundene Testzahl ist keine belegte Implementierungspflicht. Eine freie Reihenfolge, die der Quellgraph verbietet, ist ebenso fehlerhaft. Ein vom Modell erzeugter Sprach- oder Formatwechsel darf nicht zur inhaltlichen Umdeutung führen.

## Leerer Work-Unit-Sonderfall
P05 erlaubt für Governance-/Kontroll-Packages ggf. eine leere Unit-Liste. Eine leere Liste ist nur dann gültig, wenn `expected_work_units = 0` im freigegebenen P05-Plan explizit belegt ist. Dann beschreibt `AGENTS.md` einen nicht-exekutiven Governance-Auftrag, ohne künstlich eine Dummy-Work-Unit zu erzeugen. Das Gate prüft diesen Nullfall getrennt; keine Code-Execution aus leerem Manifest.
