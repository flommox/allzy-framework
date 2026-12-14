---
id: ifa.p02.12
phase: P02
version: 1.0.0
status: P02_DOCUMENTED_ARCHITECTURE
source_authority: P00_AND_P01
p00_zip_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_zip_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
requirement_anchors: [IFA-ONB-010, IFA-ONB-009]
language: de
---

# P02.12 — Accessibility, Tastaturnavigation und UX-Abnahme

**Status und Reichweite:** Normativer P02-Bedienvertrag, keine implementierte Oberfläche. Die auf P03–P10 entfallenden technischen Verifikations-, Schema-, Adapter- und Promptformate werden nicht vorweggenommen. Alle Anforderungen gelten für den vollständigen manuellen Ablauf ohne KI-Verbindung.

**P00-Anker:** IFA-ONB-010, IFA-ONB-009. [P00 `02_CONTRACTS/13_UI_UX_ONBOARDING.md`; P01 `01_PRODUCT_MASTER/02_STAKEHOLDERS_AND_JOURNEYS.md`].

## 1. Ziel und Verifikationsgrenze
WCAG 2.2 AA ist das Ziel für relevante UI-Komponenten und den vollständigen manuellen Flow; P02 definiert beobachtbares Verhalten und Testfälle, P10 ergänzt unabhängige Sicherheits-/Barrierefreiheitsabnahme. Kein bestimmtes UI-Framework, CSS-System oder OS-Installer wird hier vorgeschrieben. Dokumentationsaudit ist kein tatsächlich bestandener Assistive-Technology-Test.

## 2. Tastatur-Interaktionsvertrag
- Alle primären Aktionen via Tab/Shift-Tab; Enter/Space entsprechend Rolle; keine Drag-and-drop-only-Funktion.
- Sichtbarer Fokus, logische Fokusfolge und Rücksprung nach Dialogschluss auf auslösendes Element; keine Fokusfalle außerhalb erlaubter modaler Dialoge.
- Projekterstellung, Plattform-Multi-Select, Provider-Profilierung, Prompt-Auswahl, Copy/Download, File Upload, Gate Report, Repair-Handoff und Fortschrittshaken müssen ausschließlich per Tastatur erreichbar sein.
- Tree/Package-Katalog benötigt nachvollziehbare Expand/Collapse-Steuerung mit Ansage der Hierarchiestufe und des aktuell markierten Knotens.
- Für großes JSON/XML-Promptpreview: scroll-/kopierbar ohne ungewollte Tastatureingabefalle; unabhängiger „Alles kopieren“-Button.

## 3. Screenreader-Semantik
Statusänderungen über aria-live/äquivalente Hostmechanismen nur einmal, ohne Spam; harte Blocker und Formvalidierung werden beim Auslöser angesagt. Feldbeschriftung enthält klarer Text statt icon-only, Pflicht/Optional wird ausgezeichnet. Dateiübersichten besitzen Tabellen-/Listenstruktur und zugängliche Metadaten. Jeder „Prüfung bestanden“-Status enthält die *Art* der Prüfung (struktur/fachlich/Runtime-Evidence) in der Ansage.

## 4. Wahrnehmung
Farbe niemals alleiniger Statusmarker; Icon+Text, Kontrast mindestens WCAG-AA-Anforderungen in Komponenten, robuste Schriftvergrößerung/200% Zoom und Reflow bei 400% nach WCAG-Kriterium, wo anwendbar. Ausgedehnte Dateinamen/Hashes dürfen visuell gekürzt werden, müssen aber kopierbar und vollständig abrufbar sein. Animationen begrenzen und Reduced-Motion respektieren. Kein zeitkritisches Ablaufintervall für externen KI-Handoff.

## 5. Fehlervermeidung und Sicherheit
Destruktive Dateien-/Revision-/Projektlöschung bestätigt Nutzer explizit; für Approvals mit Folgewirkung wird Scope und Evidence vor dem Klick gezeigt. Copy und Export erhalten separate Erfolgs-/Fehlermeldungen erst nach bestätigt erfolgreichen lokalen Aktionen. Geheimnisse in Preview minimieren; zum Offenlegen vollständiger Source-Felder bewusste Aktion.

## 6. Prüfkatalog mit manueller Durchführung
| ID | Szenario | Messpunkt / Soll |
|---|---|---|
| UX-A11Y-01 | Neues Projekt ohne Maus | alle Pflichtaktionen bis Promptdownload erreichbar |
| UX-A11Y-02 | Windows+macOS+Web ohne Mobile | exakt drei Zielauswahlen + Screenreader-Bestätigung |
| UX-A11Y-03 | Custom-Provider ohne Credentials | keine erzwungene API-Key-Eingabe, Copy-Export möglich |
| UX-A11Y-04 | XML-Vorschau mit Sonderzeichen | korrekte Textausgabe, kein aktives Markup im Host |
| UX-A11Y-05 | Drag & Drop deaktiviert | Datei-Select importiert denselben ZIP-Rücklauf |
| UX-A11Y-06 | Import ZIP unsafe | verständlicher Blocker, Fokus auf Abhilfe |
| UX-A11Y-07 | Gate A braucht Fachreview | `NEEDS_REVIEW` im Status und mit Hilfetext hörbar |
| UX-A11Y-08 | Arbeits-Haken trotz `NOT_RUN` | technische Verifikation bleibt unverändert |
| UX-A11Y-09 | 200%/400% Zoom und Narrow viewport | kein Bedienverlust für Primäraktionen |
| UX-A11Y-10 | Adapter nicht verfügbar | manueller Copy/ZIP-Pfad ohne Dead End |
| UX-A11Y-11 | Stale Approved Source | Scope+Revision hör-/sichtbar, Freigabe nicht aktuell |
| UX-A11Y-12 | Batch 40/50 mit Partial Returns | exakter Status und fehlende IDs zugänglich |
| UX-A11Y-13 | Konflikt nach Restore | beide Revisionen unterscheidbar, kein stilles Überschreiben |
| UX-A11Y-14 | Keyboard-only Repair-Handoff | Bericht lesen, exportieren, Return auswählen und revalidieren |
| UX-A11Y-15 | Color deficiency und Reduced Motion | Status ohne Farbe erkennbar; Bewegungen optional |
| UX-A11Y-16 | große Package-Liste | Fokusposition stabil, Tree-/Listenalternative vorhanden |

## 7. Acceptance-Disziplin
Jeder spätere Implementation-Test muss Host, Browser/OS soweit zutreffend, eingesetzte Screenreader/Keyboard-Methode, Viewport/Zoom, Version, Tester und Evidence enthalten; in P02 werden nur Cases/Oracles spezifiziert. Wenn ein Attribut nicht geprüft wurde, `NOT_RUN`, kein WCAG-konformes System behaupten. P10 kann weitere Prüfungen ergänzen, aber P02 darf die Baseline nicht verschlechtern.
