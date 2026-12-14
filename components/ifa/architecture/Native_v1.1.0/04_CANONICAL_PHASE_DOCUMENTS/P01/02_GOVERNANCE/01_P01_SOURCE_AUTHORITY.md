---
id: ifa.p01.13
document_type: product_architecture
phase: P01
status: P01_DOCUMENTED_ARCHITECTURE
version: 1.0.0
p00_baseline_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
source_authority: P00_ARCHITECTURE_BASELINE_FROZEN
language: de
---

# P01.13 — Quelleninventar, Authority-Reconciliation und P00-Sicherung

## Normative Ausgangslage

P01 verwendet ausschließlich die P00 als Produktbaseline und aktuell verifizierbare Framework-Methodenquellen. Die 26 P00-Originaldateien werden durch byteweise Kopie beigelegt. Ihre `SHA256SUMS.txt` und das `P00_PACKAGE_MANIFEST.json` bleiben unverändert. P01 ist nicht berechtigt, eine neuere implizite P00-Fassung aus Assistentengedächtnis, alten Chat-Antworten oder historischen Product-Future-Notizen zu rekonstruieren.

## Quellebenen

- `P00_ARCHITECTURE_BASELINE_FROZEN`: bindende IFA-Produktentscheidung und Produktgrenze.
- `FRAMEWORK_METHOD / FRAMEWORK_CONTRACT / TEMPLATE`: gültige Quellen für Methode und Vorlage, nur bei lokal vorliegenden korrekten Bytes für Materialisierung; P01 gibt keine neuen Template-Inhalte aus.
- `EXEMPLAR_NOT_PRODUCT_AUTHORITY`: frühere drei-Dateien-Pattern dürfen Struktur und Begriffe illustrieren, nicht fremde Projektnormen in die IFA einschleusen.
- `HISTORICAL_NON_NORMATIVE`: alte Future-Workbench- oder gebrandete App-Handoffs werden nicht für die aktuelle Produktautorschaft aktiviert.
- `CHAT-DISCOVERY`: von P00 bereits normierte Nutzerentscheidungen; Gesprächsgrundlage, nicht als neue binäre Quelle in P01 vorgetäuscht.

## Quellenprüfverfahren

`03_REGISTERS/P01_SOURCE_VERIFICATION.json` enthält für jede P00-Source-ID Status, erwarteten und tatsächlich gefundenen SHA256, Ursprungsarchiv bzw. ein explizites Verfügbarkeitslimit. Das Vorliegen einer Quelle in einem aktuellen Arbeitsverzeichnis beweist **nicht**, dass spätere Phasen sie ohne erneute Prüfung besitzen. Besonders P04–P06 dürfen nicht allein wegen dieses Berichts das echte Template-Gate überspringen.

## Erneute Widerspruchskontrolle

Die vormals erwogene Full-Workbench (in-App-Genesis, Agentenausführung, Graph-/Memory-Engine, Code-Execution) ist nicht autoritativ. Keine in P01 dokumentierte Capability darf diese ausgeschlossenen Funktionen über den Umweg eines UI-Buttons, eines Tooladapters oder einer „smarten“ Workflow-Option reaktivieren. Analog wird aus historischen Beispieldokumenten kein Lizenz-/Provider-/Kommerzkonzept abgeleitet.

## Integrität

P00-ZIP-SHA256:

`e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f`

Ein falscher Hash, fehlende 26. Originaldatei oder divergierende P00-Manifest-Angabe ist `BLOCKED_SOURCE_INCOMPLETE` für die Phase. P01 ist getrennt versioniert, mit eigener Hashliste und Auditbericht; P00-Dateien werden nicht vom P01-Generator nachbearbeitet.
