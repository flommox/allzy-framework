# P09 Vollständigkeits- und Cross-Owner-Matrix

## Owner-Requirements
Die zwölf Requirements `IFA-COD-001` bis `IFA-COD-012` stammen **byteunverändert** aus der P00-Registerquelle und sind in `04_REGISTERS/P09_OWNER_REQUIREMENTS.json` dokumentiert. Der exakte `requirement_id → normative_contract → acceptance_test_id`-Pfad ist in `04_REGISTERS/P09_REQUIREMENT_TRACE.json` abgelegt. Jede Requirement besitzt mindestens einen normativen P09-Kontrakt und acht einzeln beschriebene Abnahmeszenarien.

## Origin-Typen
- 132 P00-Anforderungen existieren genau einmal, keine neuen normative IDs.
- Drei P09-Owner-Entscheidungen (D013, D014, D029) bleiben unverändert; 40 globale P00-Entscheidungen bleiben in identischer Reihenfolge verfügbar.
- Vier ergänzende `DER-P09-..`-Constraints sind ausschließlich konkrete Auslegungen vorhandener Normen, **keine** neuen Produktentscheidungen.
- Für P01–P08/P10 besteht ausschließlich Consume/Reference, keine Umplanung von Owner-IDs.

## Coverage-Klassen
`DOCUMENTED`: Normtext + Quellenreferenz; `SCHEMA_PROVEN`: gültiges JSON-Schema; `FIXTURE_PROVEN`: reproduzierbare synthetische Schema-/Semantikprobe; `RUNTIME_PROVEN`: erst nach tatsächlicher Implementierung und Laufzeittests. P09 ist architektonisch dokumentiert und fixturegeprüft, aber **nicht** `RUNTIME_PROVEN`.

## Owner-Schutz
P09 ersetzt P06-Yang nicht durch heuristische Codeanalyse, P07-ACCEPTANCE nicht durch AI-Bewertung, P03-Journal nicht durch ein zweites Abnahmeledger. P09 darf Zielplattformen aus P02/P05 referenzieren, aber nicht auf eine einzelne Plattform reduzieren, wenn im Projekt mehrere Ziele gelten.
