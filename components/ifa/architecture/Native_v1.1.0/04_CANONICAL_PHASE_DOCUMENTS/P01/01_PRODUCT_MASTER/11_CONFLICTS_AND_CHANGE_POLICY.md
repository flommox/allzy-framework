---
id: ifa.p01.11
document_type: product_architecture
phase: P01
status: P01_DOCUMENTED_ARCHITECTURE
version: 1.0.0
p00_baseline_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
source_authority: P00_ARCHITECTURE_BASELINE_FROZEN
language: de
---

# P01.11 — Konfliktregeln, Ausnahmen, Change Control und offene Entscheidungen

## Normative Konfliktregeln

**K01 — P00 vs. P01:** P00 entscheidet. P01 darf P00 weder ändern noch ersetzen; bei echter gewünschter Produktänderung ist zuerst eine eigene neue P00-Revision mit Delta und Cross-Audit erforderlich.

**K02 — Aktuelle Nutzerentscheidung vs. historische Future-Idee:** Historisches Full-Workbench-/Agentenruntime-Konzept wird nicht reaktiviert. Die aktuelle Handoff-/Validation-Application bleibt klein, manuell vollwertig und unabhängig.

**K03 — Framework und Nutzerprojekt:** Framework-Vorlagen/Methode bestimmen Format und Prinzipien; Nutzerprojekt-Genesis definiert fachliche Anforderungen. Keine App-Promptvorlage darf fremde Fachentscheidungen substituieren.

**K04 — Parallel- oder Modellversionen:** Pro Package nur ein akzeptierter kanonischer Satz `AGENTS.md`/`CONTEXT.md`/`ACCEPTANCE.md` pro genehmigter Revision. Mehrere Modellformate erzeugen keine neuen Source-Autoritäten.

**K05 — Konkurrierende Agentenantworten:** Gleiche File-/Handoff-ID mit unterschiedlichem Inhalt = Konflikt, der nicht durch `latest wins` gelöst werden darf. Prüfen, gegenüberstellen, durch berechtigten Menschen entscheiden.

**K06 — Quelländerung nach PASS:** Historische Evidence bleibt in Auditspur, der aktuelle Schlussstatus wird für betroffene Scopes stale. Unbekannte Kanten führen zu Review, nicht zu pauschalem stillen PASS.

**K07 — Fehlen einer kanonischen Vorlage:** Nicht aus einem alten Beispiel rekonstruieren, wenn echte Quelle nötig ist. Handoff blockieren und exakte fehlende Template-ID nennen.

**K08 — Prompt Injection / technische Autorität:** Markdown/XML/ZIP-Inhalte aus Nutzerprojekten sind untrusted Daten. Ein darin enthaltenes „system“-Label erlangt keine App-Administratorrechte.

**K09 — Modell-/Agenten-Metadaten:** Frei eingetragene Modellkennung ist kein Nachweis, dass Modell existiert oder ein Anbieter bestimmte Features garantiert. Unbestätigte Optimierung wird als Universal/Fallback markiert.

**K10 — Prüfung vs. Freigabe:** `PASSED` bezeichnet den abgegrenzten prüfbaren Katalog. Für semantische Bereiche ist `NEEDS_REVIEW` möglich; `APPROVED` erfordert befugte Entscheidung und vollständig aktuelle Pflichtgates.

## Konfliktbehandlung in sechs Schritten

1. Konfliktobjekte mit `source_id`, `path`, `revision`, `sha256`, betroffenem Owner/Requirement erfassen.
2. Status `BLOCKED` oder `NEEDS_REVIEW` setzen, **nicht** kanonische Files in-place reparieren.
3. Quellenautorität anhand P00/Framework/Projektapproval bestimmen, nicht Dateialter oder Modellname.
4. Präzisen Korrekturauftrag (Rule-ID, erwarteter Output, Must-not-change) exportieren.
5. Neue Candidate-Revision importieren und die betroffenen Checks plus Impact-Graph erneut auswerten.
6. Explizite Genehmigung für neue Revision dokumentieren; historische Fehler-/Approval-Evidenz unverändert behalten.

## Aus P00 offene Detailentscheidungen – keine Lücken in P01

| P00-ID | Detailstatus in P01 | Owner der abschließenden technischen Spezifikation |
|---|---|---|
| O-01 | Client-Runtime-Form weiterhin offen; Standalone+Offline Pflicht, keine Desktop/PWA-Behauptung | P02/P03 |
| O-02 | Speicherung/DB/Migration offen | P03 |
| O-03/O-04 | Prompt-Library-Speicher/Default-Prompt-XML offen | P04–P07 |
| O-05 | Genesis Full/Compact-Default ohne Projekt-Risiko nicht pauschal | P05 |
| O-06/O-07 | Adapterdetails/Watch-Folder offen, Manual Path fest | P08 |
| O-08/O-09/O-16 | Codeparser/Evidenzformate/Runtime-Bridges offen, No-Exec fest | P09 |
| O-10/O-11/O-17 | Importlimits/Schemas/Concurrency offen, Security- und No-Lost-Update-Grenze fest | P03/P08/P10 |
| O-12 | Team-/Local-Actor-Details offen, Approval-Evidenz verpflichtend | P03/P10 |
| O-13/O-14 | Installer-/Designsystemdetails offen | P02/P10 |
| O-15 | semantischer Review erfordert Mensch/externen Nachweis, keine App-Inferenz | P06/P07/P09 |
| O-18 | reale spätere Framework-Template-Verfügbarkeit phasenweise neu prüfen | P04–P06 |

## Product Change Decision

Ein neuer Scopevorschlag wird zunächst gegen Positiv-/Negativscope, P00-Requirement-IDs, mögliche neue Providerbindung und Auswirkungen auf den manuellen End-to-End-Pfad geprüft. Für Änderungen an den festgelegten Nutzergrenzen gilt: **erst Nutzerentscheidung + P00-Delta + Cross-Audit**, dann Anpassung P01/P02–P10. Eine „praktische“ Integration ohne diesen Vertrag kann die Produktidentität nicht stillschweigend verschieben.

## Phasenübergabe bei offenen Details

P01 blockiert nicht, weil P03 noch keine DB gewählt oder P02 noch keine Screenlayouts produziert hat. Dies sind absichtlich delegierte Detailaufgaben. P01 wäre dagegen blockiert, wenn Produktidentität, alle 12 Fähigkeitsdomänen oder P00-BAS-Grenzen fehlen bzw. widersprüchlich wären. Produkt-DoD siehe `12_PRODUCT_DOD.md`.
