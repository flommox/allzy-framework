---
id: ifa.p02.10
phase: P02
version: 1.0.0
status: P02_DOCUMENTED_ARCHITECTURE
source_authority: P00_AND_P01
p00_zip_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_zip_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
requirement_anchors: [IFA-ONB-009, IFA-ONB-010]
language: de
---

# P02.10 — Prüfzentrum, Evidenz, Review und Freigabe

**Status und Reichweite:** Normativer P02-Bedienvertrag, keine implementierte Oberfläche. Die auf P03–P10 entfallenden technischen Verifikations-, Schema-, Adapter- und Promptformate werden nicht vorweggenommen. Alle Anforderungen gelten für den vollständigen manuellen Ablauf ohne KI-Verbindung.

**P00-Anker:** IFA-ONB-009, IFA-ONB-010. [P00 `02_CONTRACTS/13_UI_UX_ONBOARDING.md`; P01 `01_PRODUCT_MASTER/02_STAKEHOLDERS_AND_JOURNEYS.md`].

## 1. Trennung von UI und Fachvalidatoren
Die UI übernimmt Prüfergebnisse von Gate-A/B/C-Validatoren, die P06/P07/P09 definieren. P02 entscheidet keine neuen fachlichen PASS-Algorithmen. Reportansichten zeigen pro Regel die **tatsächliche Prüfklasse**: Struktur/Hash/Link/Schema deterministisch, semantisch durch Mensch oder externe belegte Reviewentscheidung, Runtime/Tests als externe Evidence. Die App darf keine Tests selbst ausführen und keinen sicheren Release nur aus Dokumentenprüfungen behaupten.

## 2. Mindestinhalt jeder Ergebnisansicht
| Feld | Pflichtinformation |
|---|---|
| Gate + Scope | A, B, C bzw. Package/Project, betroffene Requirement-/Work-Unit-IDs |
| Snapshot | genaue Source- und Artifact-Revisionen/Hashes |
| Ergebnis | `PASS`, `FAIL`, `BLOCKED`, `NEEDS_REVIEW`, zusätzlich `STALE`-Markierung |
| Checkliste | Rule-ID, Schweregrad, bestandene/fehlgeschlagene/nicht ausgeführte Prüfung |
| Evidenz | ID, Herkunft, Datei-/Artefaktreferenz, Vertrauensstatus, ggf. Testlaufkennung |
| Diff | Soll/Ist und zulässiger Dateiausschnitt, geschützte sensible Daten minimiert |
| Entscheidung | Actor, Zeitpunkt, Begründung, Source-Bindung, offene Fragen |
| Next action | Repair-Handoff, fehlende Quelle importieren, Review bestätigen, erneut prüfen |

## 3. Zusammenfassung darf nicht überhöhen
„12/12 strukturelle Checks erfolgreich“ bedeutet **nicht** „Yin/Yang fachlich 100% korrekt“. Die Zusammenfassung nennt gesondert `deterministic_checks`, `semantic_review`, `external_test_evidence`, `approval` und `freshness`. Ein Blocker auf Required Evidence bleibt Blocker, auch wenn ein Mensch eine Checkbox setzt. Falls Fachreview stattgefunden hat, werden Begründung, Actor und Scope angezeigt; die UI darf diese Entscheidung nicht aus Parseroutput vortäuschen.

## 4. Review-Ablauf
1. Resultat sichern und aus exakten Report-/Source-IDs anzeigen.
2. Ungeklärte semantische Feststellungen nach Kategorie/Severity gruppieren.
3. Nutzer wählt „Zur externen Begutachtung exportieren“ oder „Mit Begründung prüfen/entscheiden“, soweit P06/P07/P09 die Rolle erlaubt.
4. Entscheidung wird revision- und scopegebunden protokolliert; technische Gate-C-Tests bleiben separat erforderlich.
5. Bei `FAILED` öffnet „Korrektur vorbereiten“ Handoff mit unveränderten Source-Slices und präziser Fehlerliste.
6. Nach Repair neuer Candidate, erneuter Check, historischer Report bleibt erhalten.

## 5. Freigabe-CTA / Permission Integrity
`Approve` wird nur angezeigt/aktiviert, wenn erforderliche aktuelle Prüfungen und Actorberechtigungen nach späterem P03/P10-Regelsatz vorliegen. Ansonsten „Noch nicht freigabefähig“ mit konkreter Liste. Manuelles „Erledigt“ ist **separater** CTA ohne Approval-Wirkung. `Revoke` braucht Grund und Folgehinweis; nicht aus Dashboard-Karte durch zufälligen Klick.

## 6. Exportierbare Berichte
User kann maschinenlesbaren Report samt Belegen (soweit berechtigt) und eine kompakte menschenlesbare Zusammenfassung herunterladen. Export zeigt Vollständigkeit/Redaction, damit keine „Beweise fehlen“-Maskierung entsteht. Return manifest und Report-ID gehören in den Repair-Handoff; App setzt nicht automatisch Modell oder Schuldige fest.

## 7. Negative Tests
- `Gate A deterministic passed`, fachlicher Review offen → Gesamtstatus `NEEDS_REVIEW`.
- `Gate B missing ACCEPTANCE.md` → `FAIL`, keine Coding-Freigabe.
- `Gate C TestEvidence NOT_RUN` → kein `PASS` auf Package-Level.
- Quellhash nach Approval geändert → `STALE`, keine aktuelle Freigabe.
- Prüfreport für fremde Unit → UI blockiert Zuordnung.
- Nur manueller Haken „fertig“ → kein technischer Gate-Statuswechsel.
