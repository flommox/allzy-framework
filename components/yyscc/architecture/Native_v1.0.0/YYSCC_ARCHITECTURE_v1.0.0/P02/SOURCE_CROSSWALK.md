# P02 – Quellen- und Entscheidungs-Crosswalk

| Norm/Quelle | Tatsächlich verfügbar | Verwendung/Authority |
|---|---|---|
| Aktuelle Nutzerentscheidung im Chat: Spec-to-Code-Gate erst nach Code; Framework herstellerneutral; 100%-Pflichtabdeckung, Rückkopplung, Export, Anti-Bypass, Sicherheitsgrenzen | im Gespräch | Vorrangig im P00-Lock konsolidiert; hier nicht rückgängig gemacht |
| `P00_REFERENCE/...zip` | byteidentisch vorhanden | P00 `registries/requirements.json` enthält elf `YYSCC-SPC-001..011`, P00 `schemas/contract-anchor.schema.json` wird unverändert referenziert |
| `P01_REFERENCE/...zip` | byteidentisch vorhanden | alle P01-BC-001..012; Product Scope, Read-only, Offline und Patternneutralität |
| `01_Yin_Yang_Spec_to_Code_Conformance_Check.zip` | in P00-Quellenregister dokumentiert | historischer Auftragsauslöser; überholte proprietäre Integrationen ausdrücklich NICHT übernommen |
| Breites früheres `Archive(1).zip` | im P00-Quellenregister dokumentiert | allgemeine Yin/Yang-Prinzipien nur durch P00-Autorität übernommen; keine fremden Produktdateien als Core-Norm |
| `02_Context_Memory_Remote_Access_MCP_API.zip` / `03_Integrated_Framework_Application.zip` | in P00 dokumentiert | Nachbarscope; keine erzwungenen P02-Abhängigkeiten |

## P02-Inventar
Alle elf P02-Requirements sind ohne neue P00-Revision übernommen. Für jede Pflicht liegen ein Abschnitt `P02-BC-<id>`, ein Datenschema-/Source-Verweis, ein `PHASE_TRACEABILITY.json`-Eintrag und acht Testplan-Szenarien vor. Cross-Audit bindet ihre Identitäten an die unveränderte P00.

## Bewusste Nichtübernahmen
Keine ALLZY-Backend-URI, kein proprietärer Qualitätstestdienst, keine gesetzte Hersteller-Sprache, kein globales Architekturmuster, keine zwingende Git-Plattform, kein verpflichtendes Cloud-/Key-/Accountsystem. Kein aus dem alten Checker-Konzept stammender Dateipfad wird als kanonische CLI-Runtime erfunden. Diese Abgrenzung ist Bestandteil des Vertrags und keine Funktionsverschiebung in eine V2.

## Restunsicherheiten
Die tatsächliche Prüfung fremder Projektquellen, echte Ed25519-/X509-/SLSA-Verifikation, RFC8785-Float/Unicode-Vektoren, Sprachanalysis, Sandbox-Runtime und CI-Ausgabe liegen **nicht** in diesem P02-Architektur-Audit. Sie werden über P04/P05/P06/P08/P10/P11 und spätere Implementierung behandelt. Die spätere Open-Source-Lizenzwahl ist eine externe Veröffentlichungsentscheidung, keine vorausgesetzte Runtime-API.
