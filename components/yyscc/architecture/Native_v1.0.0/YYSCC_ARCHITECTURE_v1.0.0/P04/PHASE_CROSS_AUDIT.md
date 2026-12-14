# P04 – Interner Cross-Audit und Grenzen

## Prüfgegenstand
Die vollständige P04-Architekturspezifikation wird gegen eingefrorene P00–P03 Quellbytes, P04-Owner-Register, Status-/Policy-/Gate-Invarianten, JSON-Schemafamilien, Positiv-/Negativbeispiele, Querverbindungen und Ausgabeintegrität geprüft. Dies ist **kein** externer Audit und **keine** ausgeführte reale Checker-Verifikation.

## Harte Auditkriterien
- Exakte SHA-256, ZIP-CRC und Phasenmanifeste von P00–P03; P04 ist keine losgelöste Neuimplementierung.
- Exakt 13 P04-MUST aus P00, jede Requirement-ID genau einmal als `P04-BC-XXX` und Trace-ID gebunden.
- Für jede P04-MUST vier positive und vier negative Akzeptanzszenarien, insgesamt 104 PLANNED_NOT_RUN.
- Acht gültige Draft-2020-12 JSON-Schemas mit expliziter Eigennamespace und ohne Netz-Refs.
- Positivfixtures bestehen Schema- und semantische Selbstchecks; Negativfixtures werden nach erwarteter Art verworfen.
- Run-State-Übergänge, DAG-Zyklenerkennung, sechs Criterion-Statuswerte, 12 P00-Blockgründe und `PASS/BLOCKED` werden nicht erweitert.
- Preflight-Pass ohne kompletten Pflichtcheck oder geschlossene Spec-Quelle wird abgewiesen.
- `gate_status=PASS` nur für strict/release, korrekte Counts, nichtleeren Pflichtumfang, vollständige Nachweise, keine Blocker und gleiche Baseline.
- Policy-Selbstausnahmen, Evidence-Drift, Terminal-State-Reopen, fehlende Controller-Durchsetzung und Spec-vs-Code-Klassifikation werden als Negativfälle abgewiesen.
- Keine normative Bindung an proprietäre Produkte oder externe Dienste.
- Manifest enthält SHA256 sämtlicher Lieferdateien außer Manifest und dynamischem Auditresultat; Archiv nach Neu-Extraktion neu verifiziert.

## Einschränkungen
Eine rein statische JSON-/Semantikfixture-Validierung kann keinen allgemeinen Codebeweis, keine echte Signaturprüfung, keine Sandbox-Isolation und keine Produktkompatibilität mit beliebigen Sprachen leisten. Ein demonstratives synthetisches `PASS` ist keine echte P08-Evidence. Die finale Releaseentscheidung für realen Code kann erst bei vollständiger P05–P11-Implementierung plus Lauf-Evidence geprüft werden.

## Echte externe Prüfungen
Unabhängiger externer Architektur-Audit: **nicht durchgeführt**. Komplette 104 Szenarien gegen reale Engine: **nicht ausgeführt**. End-to-End Test: **nicht ausgeführt**. Die interne Paketprüfung darf als bestanden ausgewiesen werden, sofern `AUDIT/P04_VALIDATION_RESULT.json` 0 Fehler aufweist.
