# P08 — Authority, Source-Lock und Scope-Matrix

Die bindende P00-Baseline ist `e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f`; die vollständigen exakten Hashes aller P00–P07-ZIPs stehen im maschinenlesbaren `P08_UPSTREAM_ARCHIVES.json`. Die acht Vorphasen liegen bytegenau direkt im P08-ZIP; Namen allein haben keine Autorität. P08 darf ihre Bytes weder ändern noch neu normalisieren.

Die 22 Owner-IDs aus P00 bilden den normativen P08-Scope; alle restlichen 110 IDs bleiben bei den bereits festgelegten Owner-Phasen. Für Konflikte gelten P00 und die dem jeweiligen Bereich ausdrücklich zugeordneten Phasenowner. Unbekannte Rechte, fehlende Genehmigung, nicht vorhandene Quellbytes und stale Snapshots führen zu Blockaden statt neuen impliziten Entscheidungen.

P08 spezifiziert neutrale Handoff-Container, Tool-Profile, Consent und Return-Kandidat-Transport. Normative Promptkomposition, Kanon-Dokumente, KI-generierte Verträge, Implementierungscodes, Gate A/B/C und P03-Journalzustände verbleiben bei ihren Eigentümern. Das verhindert eine zweite API/Runtime für dieselben Funktionen.
