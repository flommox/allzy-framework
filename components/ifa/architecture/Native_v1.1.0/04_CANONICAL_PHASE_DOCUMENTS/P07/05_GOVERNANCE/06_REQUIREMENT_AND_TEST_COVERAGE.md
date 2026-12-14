# P07 Governance 06 — Requirements, Szenarien und Ownergrenzen

- P00 besitzt 132 Anforderungen, davon exakt 12 mit `owner_phase=P07`.
- P07 verweist auf alle 40 P00-Entscheidungen, kopiert sie unverändert als Mirror.
- `P07_REQUIREMENT_TRACE.json` verknüpft jede Owner-Anforderung mit mindestens zwei normativen Dokumenten.
- `P07_ACCEPTANCE_SCENARIOS.json` führt 70 geplante Abnahmeszenarien über SOURCE, HANDOFF, AGENTS, CONTEXT, ACCEPTANCE, RETURN und GATE_B. Sie sind **nicht** 70 tatsächlich an einer Anwendung ausgeführte Tests.
- `03_FIXTURES/` enthält positive und negative synthetische JSON-Fälle. `09_VALIDATION/VALIDATE_P07.py` prüft tatsächliche Schema- und Semantikregeln dieser Testdaten sowie Archivverifikation.
- Release- und Code-Tests gehören nicht zu P07. Die `CROSS_AUDIT.md` wird erst nach den beiden unabhängigen Auditdurchläufen als Befund ausgefüllt.
