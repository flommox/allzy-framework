---
id: ifa.p04.08_context_budgets
phase: P04
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
requirement_anchors: IFA-PRO-011
language: de
---

# P04.08 — Größen-, Kontext- und Tokenbudget


## Zählung und Warnung
Der Exportdialog zeigt Zahl der Source-Dateien, UTF-8-Bytes, Zeichen, optional tatsächliche Tokens je verifizierter Tokenizer-Version und unverbindliche Token-Schätzung. Reserve für Agentenantwort, Rahmen/Format-Overhead und externe Anhänge sind explizit von nutzbarem Kontext abzuziehen. Absolute Kontextfenster und Limits werden **nicht** als produktpolitische feste Konstanten eingebaut.

## Drei Evidenzklassen
`TOKEN_COUNT_MEASURED`: explizit verifizierter Tokenizer/Modellrevision und alle tatsächlich verwendeten Prompt-/Source-Bytes nachweislich abgedeckt; `TOKEN_COUNT_ESTIMATED`: angenommener token/byte-Algorithmus, Unsicherheitsband und Sicherheitsreserve dokumentiert; `SIZE_UNVERIFIED`: Limit oder relevante Anhänge/Tokenizer fehlen. Auch gemessener Tokenverbrauch ist nicht automatisch das erlaubte Account-/API-Limit.

## Entscheidungen
Verifiziertes Modell-Limit + voraussichtlich `estimated_input + response_reserve + transport_overhead > limit`: `BLOCKED_CONTEXT_LIMIT`. Wenn sichere Korrektur möglich: vom genehmigten Package-Plan vorgegebene Work-Unit-/Fragmentgrenzen verwenden, nicht neue semantische Module erfinden. Fehlendes Limit: sichtbarer Warnzustand `SIZE_UNVERIFIED`; bei ausdrücklich zwingender Kapazitätsgarantie exportblockierend. Benutzeroverride hebt keine fehlenden Pflichtquellen auf.

## Beispielszenarien
Vier Quellen passen rechnerisch in ein verifiziertes Limit ⇒ möglich, wenn sämtliche übrige Verträge bestehen. Zweites Modell hat unbekanntes Limit ⇒ dieses Ziel gesondert mit Warnung, nicht global 'PASS für alle'. Gleiches Promptprofil mit zusätzlichem XML-Wrapper kann größere Nutzlast ergeben ⇒ pro Zielprofil rechnen. Copy-Text ohne anhängbare Quellen darf nicht den Eindruck erwecken, die Originaldateien seien bereits beim Agenten.
