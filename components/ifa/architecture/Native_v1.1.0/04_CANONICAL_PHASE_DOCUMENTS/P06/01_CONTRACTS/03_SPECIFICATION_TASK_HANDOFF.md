---
id: ifa.p06.03
phase: P06
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05
requirement_anchors: [IFA-YYA-001, IFA-YYA-002, IFA-YYA-004]
language: de
---

# P06.03 — SPECIFICATION_TASK_HANDOFF

**Normstatus:** Verbindlicher P06-Architekturvertrag. Keine Softwareimplementierung und kein erfolgreicher Laufzeit- oder KI-Test wird behauptet. Normative Vorphasen bleiben byteunverändert; diese Phase besitzt ausschließlich die Yin/Yang-Auftragserstellung, Eingangsprüfung, Gate-A-Abnahme, Reparatur und Übergabe an P07.

## Stage-Vertrag
Ein `SPECIFICATION_TASK`-Handoff verweist auf `project_id`, aktuellen Genesis- und Package-Plan-Snapshot, exakt gewählte `module_id`/`submodule_id` und `package_id` soweit vorhanden, `scope_ids[]`, `source_block_ids[]`, `target_platform_ids[]`, `scope_mode`, Originaltemplate-Bytes, Prompt-/Model-/Formatprofil-Snapshots, verpflichtende Ausgabedateien und `expected_trace_ids[]`. Keine eigene fachliche Zerlegung. Der Nutzer kann Spezifikation pro Modul/Block oder mehrere unabhängig referenzierte Einheiten in einem Batch anfordern; Owner- und Revieweinheiten bleiben separat.

## Externer Ablauf
1. Aus P05 werden genehmigte Input-IDs und Slice-Referenzen *deterministisch* ausgewählt. Bei offenem Split/Scope-Risiko → `NEEDS_REVIEW`, kein heimlicher Split.
2. Der Scope-Mode wird vom freigegebenen P05-Plan übernommen und nach P06-Risikoentscheidungen geprüft; bei zu riskanter Kurzform blockieren oder revidierten Plan extern beantragen.
3. Die tatsächlichen Templates und Quellfragmente werden nach P04-Template-/Data-/Budget-/Escape-Gates in das Handoff übernommen; Formatvariante je Zielmodell, unveränderte Fachquellen. Ein Handoff ohne erforderliche Templatebytes ist unzulässig.
4. Ausgabe ist ein `SPEC_TASK.zip` oder Prompt/Dateien zum Kopieren, jeweils mit `HANDOFF_INDEX.md`, einem maschinenlesbaren `spec_task.json`, Quellenmanifest, Readme und Template-/Source-Bytes. Das ZIP wird **niemals** mit einer von IFA generierten fertigen Yin-/Yang-Spezifikation verwechselt.
5. Nutzer übergibt manuell oder wählt explizit einen externen neutralen Tool-Adapter. Copied/Exported bedeutet nicht agent-seitig erfolgreich ausgeführt. Rückgabe als ZIP/Einzeldateien wird separat verifiziert.

## Two-Agent-Prinzip
Falls das autoritative Framework-Verfahren einen vorbereitenden Agent und einen zweiten Spezifikationsagenten vorsieht, erzeugt IFA nur den passenden Aufgaben-Prompt und überprüft die Outputs. Die Generator-/Review-Stufen dürfen in beliebigen externen KI-Modellen stattfinden, solange die Quellautorität und Ergebnisverträge identisch bleiben. Bei bloßer manueller Übergabe darf der Betreiber beide Schritte selbst verwalten; keine heimliche Tool-Ausführung.

## Output Agreement
Für volle Yin/Yang-Spezifikation je Scope sind ein kanonischer Yin- und ein kanonischer Yang-Kandidat sowie Index, Trace und unveränderliche SourceReferenzen zu erwarten. Yin-only/Compact/Direct folgen ihrem eigenen freigegebenen Scope-/Risiko-Profil; sie dürfen **nicht** als vollständiges Yang-Paar gekennzeichnet werden. Der Outputvertrag nennt explizit welche Dateien, welcher Modus, welche Revision, welche ID und welche Prüfgates verlangt werden.

## Korrektur und Modellwechsel
Fehler erzeugen ein neues Attempt, identische Frozen Scope/Authority und gezielte Findings; Nutzer kann Provider/Modell wechseln. Re-render ändert lediglich Transport/Prompt; er mutiert niemals den Approved Plan oder die schon geprüften Originaldokumente.
