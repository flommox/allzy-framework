---
phase: P03
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_P01_P02
---

# P03 — Abnahme, Definition of Done und Negativschutz

## Dokumentarischer P03-PASS (nicht Runtime-PASS)
- Alle 12 P00-Owner-Anforderungen `IFA-DAT-001` bis `IFA-DAT-012` genau einer P03-Ownerphase zugeordnet, mit mindestens einer normativen Sektion und definierten Prüf-IDs.
- Alle 132 P00-Anforderungen und 40 P00-Entscheidungen ohne veränderten Text/Owner als Mirror referenziert.
- Entitäten und alle fünf unabhängigen Statusachsen im Ledger/State-Contract konsistent; IDs/Hashes/Revisionen/FKs vollständig definiert.
- Snapshot-Stale-/Dependency- und Gate-Approval-Gesetze widersprechen weder P00 noch P01/P02.
- Closed JSON Schema Draft 2020-12 vorhanden, Status- und Relationstabellen maschinenlesbar, Migrationspolicy existiert.
- Negative Szenarien u. a. fremde Approval-Behauptung, verlorene Source Hashes, Unknown Impact, Concurrent Write, Crash, Restore-Konflikt, Secret Export vorhanden.
- Alle drei Vorgänger-ZIPs byteidentisch eingebettet, ZIP CRC und SHA256SUMS stimmig; Begleitdokumente enthalten die genehmigten Grenzen.
- Offene Detailfragen nur im zuständigen Ownerbereich; keine neue AI-/Codeausführung oder private Ökosystem-Abhängigkeit.

## Runtime-DoD ausdrücklich später
Nicht geprüft: ob es eine IFA-App gibt, ob sie Daten atomar committed, ob sie echte ZIP-Exploits abwehrt, ob tatsächliche maschinelle semantische Prüfungen funktionieren, ob Code-/CI-Evidenz glaubwürdig ist, ob Browser-/Desktop-Clients testbar sind. JSON-Schema-/Fixture-Checks sichern nur den spezifizierten Datenvertrag, nicht die Produktimplementierung.

## Harte Negativregeln
`NOT_RUN`/`NEEDS_REVIEW` dürfen nicht ohne evidenzierte Behebung in `PASS` verwandelt werden. `manual_checked` darf nicht `verification_status` oder `approval_status` steigern. `state=approved` in importiertem ZIP ist keine App-Approval. Ein Modellprofilwechsel erzeugt neue Handoff-Eingaben, aber nicht fachlich neue Source. Ohne klare Impact-Kante kein nachgewiesenes Unaffected. Snapshot-/Owner-Rev darf nicht überschrieben werden. Parallele Schreiber brauchen CAS. Credentials nie in Standard-Handoffs.
