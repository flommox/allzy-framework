# P08 — Handoff an P09 und P10

## P09: Eingänge
P09 konsumiert aktuelle P07-Docs-/Unit-Approval-Contracts und P08-Handoff-/Return-Candidates. Jeder Coding-Handoff enthält genau eine Work-Unit-ID plus den genehmigten `AGENTS.md`/`CONTEXT.md`/`ACCEPTANCE.md`- und Yin/Yang-Quellenstand. P08 liefert `P08_HANDOFF_ENVELOPE`, `P08_TRANSPORT_MANIFEST`, optional Receipt/FragmentSet, `P08_RETURN_CANDIDATE` sowie nach menschlicher Bindung `P08_ATTRIBUTION_DECISION`. Die Rückgabe ist bis P09-Gate-C weiterhin unverified.

## P10: Eingänge
P10 konsumiert P08-Open-Points, Threatmatrix, Rechte-/Consent-Verträge, Transport- und Adapter-Schemas, negative Import- und Fragmenttests. Bei P10 wird nur Architektur-Freeze erreicht, wenn alle P00–P09-Owner-Coverages und Widersprüche geklärt sind. Laufzeitevidenz für produktiven Code entsteht nicht dadurch, dass ein Markdown- oder JSON-Schema erfolgreich validiert wurde.

## Lock
P00–P07-Archive sind immutable; P08 darf nur eigene zusätzliche Dateien versionieren. Nutzer kann zu beliebigem Zeitpunkt ein neues Modellprofil oder einen externen Tooladapter auswählen; dadurch ändern sich ohne explizite Source-Revision weder Kanon-Dokumente noch akzeptierte Unit-Contracts.
