---
id: ifa.p02.02
phase: P02
version: 1.0.0
status: P02_DOCUMENTED_ARCHITECTURE
source_authority: P00_AND_P01
p00_zip_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_zip_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
requirement_anchors: [IFA-ONB-002, IFA-ONB-003, IFA-ONB-004]
language: de
---

# P02.02 — Zielplattformen als Mehrfachauswahl

**Status und Reichweite:** Normativer P02-Bedienvertrag, keine implementierte Oberfläche. Die auf P03–P10 entfallenden technischen Verifikations-, Schema-, Adapter- und Promptformate werden nicht vorweggenommen. Alle Anforderungen gelten für den vollständigen manuellen Ablauf ohne KI-Verbindung.

**P00-Anker:** IFA-ONB-002, IFA-ONB-003, IFA-ONB-004. [P00 `02_CONTRACTS/13_UI_UX_ONBOARDING.md`; P01 `01_PRODUCT_MASTER/02_STAKEHOLDERS_AND_JOURNEYS.md`].

## 1. Ebenentrennung
**Zielplattform** bezeichnet die Plattform des zu entwickelnden Projekts, nicht die Umgebung des KI-Modells und nicht die Laufzeit der Framework Application. Die UI trennt „Was wird entwickelt?“ von „Mit welchem Modell wird gearbeitet?“ und „Wohin wird der Handoff transportiert?“. Ein selbst gehostetes Modell kann beispielsweise für iOS + Web-Code genutzt werden, ohne dass die Anwendung selbst iOS können muss.

## 2. Auswahlgruppen
| Gruppe | Wählbare Ziele (Beispiele, keine abschließende Anbieter-Matrix) | Zwingende UX-Regel |
|---|---|---|
| Desktop | Windows, macOS, Linux, andere | Gruppe kann als Oberziel und/oder konkret spezifizierte Unterziele benutzt werden; keine automatische Komplettauswahl |
| Web | Browser/Webapp, optional PWA | Web ist unabhängig von Mobile |
| Mobile | iOS, Android, sonstige | nur bei expliziter Wahl |
| Server/CLI | Server, CLI, Dienste | nicht als implizites Cloud-Pflichtziel markieren |
| Andere | Embedded, Library, eigene Bezeichnung | offen erweiterbar ohne Herstellerpflicht |

**Beispiel als bindender Testfall:** „Desktop: Windows+macOS“ und „Web“ gewählt, „Mobile: keine“ → Export enthält nur diese Ziele und explizit keine mobilen Pflichten. Der Fall „Desktop + Web“ mit noch offenen konkreten Desktop-OS muss als *ungeklärte Details* kenntlich sein, nicht heimlich alle OS aktivieren.

## 3. UI-Verhalten
- Mehrfach-Checkboxen statt ein exklusives Dropdown; Gruppenwahl darf optionale Unterauswahl öffnen.
- Plattformvarianten sind *fachliche Zielmerkmale* und haben pro Eintrag Sichtbarkeit für Constraints, Source und Entscheidungstatus; Plattformabhängigkeiten werden nicht automatisch erfunden.
- „Noch offen“ ist eine explizite Alternative zu einer festen Auswahl und verhindert nicht die Projektanlage. Bei Erstellung eines plattformspezifischen Prompts wird die Unschärfe angezeigt; fehlende verpflichtende Angaben führen zu `NEEDS_REVIEW` oder `BLOCKED` nach dem jeweiligen Handoffvertrag.
- Nutzer kann einzelne Ziele entfernen. Bereits exportierte Handoffs behalten ihren Snapshot; neue Wahl markiert betroffene Ausgaben als potenziell `STALE`, soweit Bezug nachgewiesen. Keine stille Revision historischer Packages.

## 4. Plattform-Detailblatt
Felder: Anzeigename; technische Zielklasse; optional OS/Version/Architektur, Mindestkompatibilität, Laufzeit-/UI-Anforderungen, Device-Special-Cases, unterstützende Quellbelege und offene Fragen. Technische Profilstruktur und Schema-Validierung gehören P03/P04; die P02-Ansicht verlangt nur transparente Sichtbarkeit und Editierbarkeit. Plattform-Constraints sind Input für spätere **externe** Genesis/Spezifikation, nicht vom IFA-Parser erfundene Architektur.

## 5. Edge Cases und Accessibility
- Eine Plattform wird nach Exports gelöscht → vorher/neu Vergleich, Warnung über mögliche Revisionen, keine automatische Neufreigabe.
- Zielgruppe leer ohne explizites „offen“ → Validationshinweis vor Fortschritt, nicht still Plattform „Desktop“ voraussetzen.
- Gruppenkennzeichnung plus Checkbox-Label/Status; Tastatur mit Space/Tab erreichbar; Auswahlzusammenfassung in Klartext.
- Keine Dropdown-Mehrfachauswahl, die Selected Chips nicht für Screenreader verfügbar macht; keine farbbasierte Kennzeichnung.

## 6. Testoracle
GIVEN Windows+macOS+Web aktiv, iOS/Android inaktiv; WHEN Prompt Preview; THEN Zielübersicht nennt exakt diese drei und setzt kein Mobile-Flag. GIVEN ProjectTargetRevision wird geändert; WHEN alter Handoff geöffnet; THEN „alter Snapshot“ sichtbar und notwendige Prüfung beim nächsten Export.
