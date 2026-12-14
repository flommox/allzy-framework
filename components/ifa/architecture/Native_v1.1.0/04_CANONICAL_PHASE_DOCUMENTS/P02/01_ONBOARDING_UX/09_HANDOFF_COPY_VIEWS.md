---
id: ifa.p02.09
phase: P02
version: 1.0.0
status: P02_DOCUMENTED_ARCHITECTURE
source_authority: P00_AND_P01
p00_zip_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
p01_zip_sha256: efb95129d130fd6ea842127c64e8a758bea15b938e70a8fe87290938e5c08024
requirement_anchors: [IFA-ONB-005, IFA-ONB-006, IFA-ONB-008]
language: de
---

# P02.09 — Handoff Builder, Copy/ZIP, Batch und optionale Tools

**Status und Reichweite:** Normativer P02-Bedienvertrag, keine implementierte Oberfläche. Die auf P03–P10 entfallenden technischen Verifikations-, Schema-, Adapter- und Promptformate werden nicht vorweggenommen. Alle Anforderungen gelten für den vollständigen manuellen Ablauf ohne KI-Verbindung.

**P00-Anker:** IFA-ONB-005, IFA-ONB-006, IFA-ONB-008. [P00 `02_CONTRACTS/13_UI_UX_ONBOARDING.md`; P01 `01_PRODUCT_MASTER/02_STAKEHOLDERS_AND_JOURNEYS.md`].

## 1. Einheitliche Handoff-Oberfläche
Es gibt genau einen gemeinsamen UX-Pattern-Typ mit konfigurierbarer Phase, nicht für jedes Modell eine eigene App. Felder: Phase, Package/Unit/Fragment-Ziel, geprüfte Source-Revisionsgrenze, benötigtes Prompt-Template, Zielprovider/Modell(e), Zielplattformen, Ausgabe-/Transportformat, optionales Zieltool, geschätzte Payload-Größe und erwartete Rückgabe. Echte Payload-Spezifikation und Adapter-Capabilities sind P04/P05–P08-Owner; P02 beschreibt die Bedienung.

## 2. State-basierter Handoff Builder
1. Nutzer wählt zulässigen Schritt; gesperrte Schritte zeigen Prereqs statt inaktive leere UI.
2. Materialquellen werden vorab als **vollständige Liste** mit Source-Hashes ausgewiesen.
3. Falls gewünscht mehrere Modelle wählen: gemeinsame normative Inhalte, Promptvariante je Ziel, gemeinsamer README-/Index-Einstieg.
4. Check: Template da, Scope/Rev zugeordnet, Kontextgröße und Datenschutzentscheidungen sichtbar.
5. Preview: Prompttext und ZIP-Tree getrennt ansehen; keine fachlichen Dokumente vom IFA erzeugen lassen.
6. `Copy` / `Export ZIP` / `Export files` / `Send with…` (optional nach explizitem Consent).
7. Transportbeleg protokollieren, dann Rückgabe erwarten. Copy/Download selbst ist kein Agenten-Acknowledgement.

## 3. Paket- und Mehrmodell-Anzeige
Für `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md`: Die Docs werden in einer **eigenen externen Erstellungsrunde** erzeugt. Der Handoff dafür enthält freigegebene Yin/Yang-Slices und den Auftrag zur Erstellung der drei Docs. Nach Import und Gate B erzeugt die IFA aus **einem** kanonischen Triple je Zielmodell nur die passenden Prompt-/Transportvarianten. Bei `Model A` + `Model B` zeigt UI immer 3 kanonische Dokumente, 2 modellspezifische Prompt-Ansichten und 1 übergeordneten Routing-Index, nicht 6 unabhängige Fachverträge.

## 4. Manueller Transport als Vollpfad
Es muss für *jede Phase* möglich sein, per Copy/Datei/ZIP zu arbeiten – einschließlich externer Reparatur- und semantischer Review-Handoffs. Optionaler Adapterausfall wird vor dem Export benannt und bietet Copy/ZIP ohne neue fachliche Planung. UI darf für lokale Dateiübergaben keine API-Keys, Provider-Login oder „Install Agent“ verlangen.

## 5. Optionales „An Tool übergeben“
Der Dialog nennt Zielname, Capability, Dateien/Fragmente, mögliche Datenabgabe und Transportweg. Er verlangt konkrete Nutzeraktion und sichtbare Einwilligung; niemals generische Shell-Execution und keine unsichtbare Übertragung privater Source-Dateien. Wenn das Ziel nicht erreichbar ist: `ADAPTER_UNAVAILABLE`, alternativer manueller Export; tatsächliches externes Ergebnis bleibt unbekannt bis zum Return. P08 definiert Transport-Trust und technische Capability-Contracts.

## 6. Batch-Übergabe
Nutzer wählt mehrere **bereits erlaubte** Fragments/Units; UI gruppiert nach Package/Target/Dependencies, zeigt Stückzahl, Gesamtgröße und mögliche Konflikte. Ein Klick auf „Batch exportieren“ erzeugt mehrere eindeutig zuordenbare Handoffs plus Index, keine einzelne KI-Megaaufgabe ohne eindeutige Grenzen. Partial Returns bleiben nach ID im Batchboard offen; Retry betrifft nur gewählte Items. Der Ausgangsplan wird durch Gruppierung nicht umstrukturiert.

## 7. Handoff-History
Liste enthält `handoff_id`, Quell-Snapshot, Template/Prompt-Hash, Profil-ID/Revision, Ziel, Exportart, Returnzahl, Gate, Blocker, Zeitpunkt. Aktionen: erneut exportieren (identischer Snapshot), neue Revision vorbereiten (explizit), Return importieren, Prüfbericht ansehen. Keine automatische Modelnamen-Migration alter Handoffs.

## 8. Negative Cases
Copy wegen OS-Berechtigung fehlgeschlagen → Download verfügbar, kein „kopiert“. Adapter sendet keine Ack → `delivery acknowledgement unknown`. Mehrmodell-Handoff erzeugt DOCS nur einmal. Falsche Unit im Code-Return → Zuordnungsreview. Batch mit unbekanntem Source → gesperrte Items mit konkretem Defekt, restliche nur wenn unabhängig.
