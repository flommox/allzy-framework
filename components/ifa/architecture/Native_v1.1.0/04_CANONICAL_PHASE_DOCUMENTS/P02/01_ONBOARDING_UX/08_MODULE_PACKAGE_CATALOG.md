---
id: ifa.p02.08
phase: P02
version: 1.0.0
status: P02_DOCUMENTED_ARCHITECTURE
source_authority: P00_AND_P01
p00_zip_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_zip_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
requirement_anchors: [IFA-ONB-008, IFA-ONB-010]
language: de
---

# P02.08 — Modul-, Package- und Work-Unit-Katalog

**Status und Reichweite:** Normativer P02-Bedienvertrag, keine implementierte Oberfläche. Die auf P03–P10 entfallenden technischen Verifikations-, Schema-, Adapter- und Promptformate werden nicht vorweggenommen. Alle Anforderungen gelten für den vollständigen manuellen Ablauf ohne KI-Verbindung.

**P00-Anker:** IFA-ONB-008, IFA-ONB-010. [P00 `02_CONTRACTS/13_UI_UX_ONBOARDING.md`; P01 `01_PRODUCT_MASTER/02_STAKEHOLDERS_AND_JOURNEYS.md`].

## 1. Ziel und Nicht-Ziel
Die IFA zeigt **extern definierte und genehmigte** Segmentation Blocks, Module, Submodule, Package-Grenzen und Work Units. Sie ist keine grafische IDE und darf nicht aus Drag/Drop neue fachliche Ownership erfinden. Vollständigkeit ist Darstellung einer autoritativen Planung, nicht freie spontane neue Spezifikationsautorenschaft.

## 2. Navigation und Detailhierarchie
Projekt → Module (Tree) → Submodule → Packages → Work Units → Source slices / Yin/Yang / Docs / Code Evidence. Jede Ebene enthält stabile IDs und Status. Fallback-Liste muss unabhängig vom graphischen Tree funktionieren. Ein Graph ist eine **optionale Darstellungsalternative** derselben Quellenkanten; keine stillen neuen Kanten durch Layoutalgorithmen.

## 3. Paketkarte und Detailansicht
| Feld | Anzeige | Herkunft/Owner |
|---|---|---|
| Identität | Package-/Unit-ID, Titel, Revision | genehmigte Planung (P05) |
| Scope | Primary, Guard, Supporting, Must-Not-Change | P01/P05/P07 |
| Eingang | Source-/Template-/Dependency-Liste | Source Snapshot und Handoff |
| Arbeit | External handoff, Rückgabe, manueller Fortschritt | IFA Work State |
| Gate A/B/C | getrennte Current-/Stale-/Evidence-Zustände | P06/P07/P09 |
| Ergebnis | Dateien, verifizierte Reports, offene Issues | Handoff Return / Evidence |
| Nächster Schritt | erlaubte Aktion und Gründe | P03 Transition/Dependency Model |

**Drei Kernaktionen:** `Handoff ansehen/exportieren`, `Ergebnis importieren`, `Prüfbericht ansehen`. Wenn das Package die Docs-Phase noch nicht erreicht hat, führt die erste Aktion zum zulässigen vorherigen Gate statt zum unvollständigen Docs-Export.

## 4. Trace-/Coverage-Darstellung
Jeder Requirement Slice muss zum Source-Ausschnitt navigierbar sein, soweit referenziert. Unzugeordnete Requirements erhalten eine gesonderte „Nicht zugeordnet“-Ansicht mit explizitem Blocker. Mehrere Packages dürfen denselben Supporting Scope konsumieren, ihn aber nicht als eigenen Primary Owner übernehmen. In der Detailansicht ist „consumed only“ deutlich markiert.

## 5. Work Unit Fokus
Ein Coding-Handoff bezieht sich auf **genau eine** explizit ausgewählte Work Unit. UI listet prerequisites, deren tatsächliche Freigabestände und erforderliche Source-Snapshots. Die Schaltfläche „Diese Work Unit vorbereiten“ ist gesperrt bei offenen Required Gates. Parallelzugriff auf zwei unabhängige Work Units ist über getrennte Handoff-Objekte zulässig; UI fasst deren Returns nicht zu einem semantischen Einzelresultat zusammen.

## 6. Große Projekte
Virtuell gepagter Tree/List-View oder serverlose lokale Indizierung nach Implementierung; keine feste Technologieentscheidung. Filter: blocked, needs review, stale, imported, missing specification, readiness, owner, module, target platform, model. Zahl der Treffer und genutzte Filter sichtbar; „Alle auswählen“ muss Scope/Batch-Limit und Einschränkungen nennen. Große Listen dürfen Screenreader nicht aus dem fokussierten Objekt werfen.

## 7. Diff und Source-Bezug
Vor/nach-Revision vergleichen; Auswirkungen mit `KNOWN` oder `SCOPE_UNKNOWN` unterscheiden. Kein „unbetroffen“, solange die Abhängigkeit nicht belegbar ist. Ein Katalogeintrag kann read-only sein, während fachlicher Review extern stattfindet; editorische Mutation von Modulgrenzen bleibt P05-Fachvertrag.

## 8. Tests
Package mit drei Units, zwei bestanden, eine `NOT_RUN` → Package nicht `APPROVED`. Supporting Contract ohne Owner darf nie auto-promoted werden. Importierter Block ohne Source → sichtbar unter „Unmatched“, keine automatische Ownership-Zuteilung. Unabhängige Units behalten getrennte Gate-Zustände.
