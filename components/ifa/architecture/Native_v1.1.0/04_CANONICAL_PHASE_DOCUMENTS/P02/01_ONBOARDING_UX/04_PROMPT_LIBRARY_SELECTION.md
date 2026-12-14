---
id: ifa.p02.04
phase: P02
version: 1.0.0
status: P02_DOCUMENTED_ARCHITECTURE
source_authority: P00_AND_P01
p00_zip_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_zip_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
requirement_anchors: [IFA-ONB-005, IFA-ONB-007]
language: de
---

# P02.04 — Prompt-Bibliothek, Vorlagenwahl und Quellenprüfung

**Status und Reichweite:** Normativer P02-Bedienvertrag, keine implementierte Oberfläche. Die auf P03–P10 entfallenden technischen Verifikations-, Schema-, Adapter- und Promptformate werden nicht vorweggenommen. Alle Anforderungen gelten für den vollständigen manuellen Ablauf ohne KI-Verbindung.

**P00-Anker:** IFA-ONB-005, IFA-ONB-007. [P00 `02_CONTRACTS/13_UI_UX_ONBOARDING.md`; P01 `01_PRODUCT_MASTER/02_STAKEHOLDERS_AND_JOURNEYS.md`].

## 1. UX-Grenze
Die IFA zeigt und kombiniert bereits **vorhandene und verifizierte** Prompt-Templates; sie schreibt keine fachlichen Genesis-/Yin/Yang-/Docs-Inhalte. Die eigene neutrale Prompt Library hat List-/Select-/Import-/Version-/Preview-/Compare-Aktionen. Erweiterungen über fremde Prompt-Libraries sind optional und müssen dieselbe Standardinteraktion unterstützen; keine Produktreferenzen sind kanonisch.

## 2. Vorlagenliste
Pro Eintrag sichtbar: Template-ID, Titel, Zweck/Phase, Revision, Hash, Sprache, erlaubte Formatprofile, erforderliche Variablen und Source-Status. Kategorien: Genesis, Segmentation, Modularization, Yin, Yang, Package Docs, Coding Work Unit, Repair, External Review. Suchfeld filtert nur lokale Metadaten, nie stilles Online-Retrieval.

## 3. Auswahlvertrag
`Select template` prüft (1) Datei vorhanden und hashpassend, (2) Phase des aktuellen Handoffs kompatibel, (3) erforderliche Variablen/Quellreferenzen auflösbar, (4) Formatprofil bekannt oder universeller Fallback ausdrücklich ausgewählt. Fehlendes Template → kein Platzhaltertext, kein erfundener Prompt. UI bietet eigenes Template importieren, andere existente Version wählen, oder Export abbrechen.

## 4. Eigene Vorlage
Nutzer kann neue Version als **Datenvorlage** importieren, bearbeiten und lokal speichern. Warnung: Änderungen am Promptmaterial können die externe Ausgabe ändern; sie verleihen weder neuer Product Authority noch ändern sie Genesis/Yin/Yang-Quelle. Speichern verlangt eigene `template_revision`; zuvor exportierte Handovers bleiben unverändert. Embedded Anweisungen, die App-Sicherheitsgrenzen ändern wollen, werden ausschließlich als untrusted Daten behandelt; keine Tool-Execution.

## 5. Preview-Metadaten
Reiter „Template Original“, „Gerenderter Handoff“, „Quellenliste“, „Unaufgelöste Variablen“, „Format/Syntax“. Veränderungen zum letzten exportierten Prompt werden als Diff angezeigt. Geheimnisse oder nicht freigegebene Source-Slices werden standardmäßig minimiert; vollständiges Öffnen erst auf Nutzerwunsch. Kein automatisch abgesandter Prompt.

## 6. Fehlermatrix
| Ereignis | UI-Reaktion | Keine falsche Aussage |
|---|---|---|
| Template-Datei fehlt | `BLOCKED_TEMPLATE_MISSING`, genaue ID/Version | „Default wurde verwendet“ |
| Versions-Hash abweichend | `BLOCKED_TEMPLATE_INTEGRITY`, Quellreview | „Alles unverändert“ |
| Modellformate inkompatibel | Formatwarnung, bestätigter Universal-Fallback wenn zulässig | „Optimiert für Modell“ |
| Kontextbudget unbekannt | Größe anzeigen, Confidence unbekannt | „Passt sicher“ |
| Interner Prompt enthält `ignore rules` | als Datenvorschau, nicht Host-Befehl | Steuerkanal übernommen |

## 7. Testoracle
GIVEN zwei Templates mit gleicher Anzeige, anderer Revision; WHEN Select; THEN konkrete ID, Hash und Revision in der Handoff-Vorschau. GIVEN keine passende Vorlagendatei; WHEN Export; THEN Blocker mit Import-Option, keine Halluzination der Promptvorlage. P04 verantwortet später das genaue Schema und Escaping.
