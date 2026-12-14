---
id: ifa.p02.03
phase: P02
version: 1.0.0
status: P02_DOCUMENTED_ARCHITECTURE
source_authority: P00_AND_P01
p00_zip_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_zip_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
requirement_anchors: [IFA-ONB-005, IFA-ONB-006, IFA-ONB-007]
language: de
---

# P02.03 — Modellwahl und Default-Hierarchie

**Status und Reichweite:** Normativer P02-Bedienvertrag, keine implementierte Oberfläche. Die auf P03–P10 entfallenden technischen Verifikations-, Schema-, Adapter- und Promptformate werden nicht vorweggenommen. Alle Anforderungen gelten für den vollständigen manuellen Ablauf ohne KI-Verbindung.

**P00-Anker:** IFA-ONB-005, IFA-ONB-006, IFA-ONB-007. [P00 `02_CONTRACTS/13_UI_UX_ONBOARDING.md`; P01 `01_PRODUCT_MASTER/02_STAKEHOLDERS_AND_JOURNEYS.md`].

## 1. Aufgabenmodell
Die Oberfläche führt getrennte Profilfelder für `genesis`, `segmentation`, `modularization`, `yin`, `yang`, `implementation_docs`, `coding`, `repair` und `review`. Mehrere Coding-Modelle können **gleichzeitig als Kandidaten** vorgemerkt werden; pro konkretem Handoff wird ein Ziel beziehungsweise ein Mehrziel-Handoff-Profil explizit bestätigt. Die bestehende Methodikreihenfolge wird nicht als Annahme über die Reihenfolge der Modellkonfiguration missverstanden.

## 2. Hierarchie
`Handoff override > Work-Unit/Package override > Project phase default > Global phase default > Global default > no selection`. Ein fehlender Eintrag darf sichtbar auf den nächsten gültigen Wert zurückfallen; jede geerbte Auswahl wird als „geerbt aus …“ kenntlich gemacht. Ein explizites „ohne Präferenz“ darf nicht von einem globalen Standard überschrieben werden. Wie das persistent kodiert wird, entscheiden P03/P04. Globale Änderungen aktualisieren nicht heimlich bereits materialisierte Handoff-Snapshots.

## 3. Editor und Auswahl
- Provider-Liste: nutzerdefinierte Namen, frei registrierbare Selbsthosted-/lokale Provider, generische Profile.
- Modell-Liste: freie `model_id`, Displayname, Providerreferenz, optionales Promptformat und Größen-/Kontextinformationen mit Quelle/Confidence.
- Projektvorgabe: Genesis-Auswahl prominent, optionale Phase-Defaults als einblendbare Matrix; Coding besitzt Multi-Select plus konkretes „aktives Modell für Handoff“.
- `custom model`: frei eintippbar, keine vorgetäuschte Live-Verfügbarkeit; Kontextlimit kann unbekannt bleiben; dann nur konservative Warnung bzw. bei Pflichtbudget Blocker.
- Templateformat ist eigenes Feld. Anbieterbezeichnung `Claude` erzeugt **nicht** automatisch garantiert gültiges XML; XML erscheint, wenn ein formatlich passendes Profil gewählt wurde.
- Ohne API-Schlüssel keine Sperre für Copy/ZIP; die Anwendung testet keine Inferenz und braucht keine Provider-Credentials.

## 4. Dialogfälle
**Profil fehlt:** „Kein gültiges Modellprofil. Eigenes Profil anlegen, Modell wechseln oder (falls zulässig) universelles Handoff-Format wählen.“ Nicht automatisch einen modernen Modellnamen erfinden.

**Provider entfernt:** verwendete historische `profile_id`, Anzeigename, Revision und Prompt-Hash bleiben im Audit erhalten; neue Übergabe verlangt Ersatzauswahl. Referenzschutz ist P03/P04, UI zeigt Betroffene.

**Custom Profil geändert:** UI zeigt vor dem nächsten Export Formatänderung, mögliche Kontext- und Quellenrisiken, Link auf Preview. Keine Neubearbeitung der kanonischen Yin/Yang-/Docs-Dateien.

**Mehrziel-Modus:** `Model A` und `Model B` erhalten eine gemeinsame normative Source und eigene nur transportbezogene Promptansichten. Ein Master-Handoff erklärt Zielvarianten; eine einzelne Ergebnisrückgabe darf nicht versehentlich beide Zielaufträge als abgeschlossen markieren.

## 5. Audit-Anzeige
Vor Übergabe: `Provider`, `Model`, `Model profile version`, `Prompt template version`, `Prompt format`, `Content digest`, `Source snapshot`, `Target platforms`. Nutzer kann die vollständigen Werte kopieren. Der UI-Status „bereit“ bedeutet nur Materialisierung, nicht Modell-Support oder Provider-Zustellung.

## 6. Testoracle
- Ein lokales Custommodell wird ohne Netzwerk/Key eingerichtet und als Genesis-Default gewählt; Copy-Export bleibt möglich.
- Yin-Modell und Yang-Modell unterscheiden sich; UI zeigt beide und vermischt keine übergreifenden Fachverträge.
- Globale Modellvorgabe wird geändert, älterer Handoff bleibt revisionsgebunden; neuer Handoff übernimmt nur nach bestätigter Auswahl.
- Zwei Coding-Modelle ausgewählt, keine Docs-Duplizierung: drei kanonische Docs, getrennte Promptvarianten.
