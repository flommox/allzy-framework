---
phase: P09
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
owner_scope: REPAIR
normative_scope: normative_finding_diagnostics
---

# P09 – Finding-Triage und diagnostische Beweise

## 1. Mindestanforderung je einzelnem Finding

Die unveränderte P00-`finding.schema.json` ist das öffentliche Grundformat. P09 ergänzt ein separates `finding-detail`-Objekt mit `finding_id`, `source_report_id`, `run_id`, revisionsgebundener `contract_ref`, `evidence_qualification`, `root_cause_status`, `fingerprints`, `data_classification`, `verification_target_ids` und einer `locator_status`-Aussage. **P00-Finding-Bytes werden dabei nicht umgedeutet**.

`expected` muss aus der kanonischen P02-Norm stammen; `observed` aus einem verifizierten P05/P06/P07-Witness und nicht aus hypothetischem Agententext. Eine Fundstelle wird nur dann mit `line_start`/`line_end` angegeben, wenn sie gegen den richtigen Code-Hash aufgelöst ist. Wo das nicht möglich ist, lautet `locator_status=UNRESOLVED` und der Finding-Text erklärt die Lücke. `PROOF_VERIFIED` erfordert mindestens eine passende P08-Qualifikation, nicht nur eine nichtleere `evidence_refs`-Liste.

## 2. Fehlerursache vs. Symptom

`root_cause_status=VERIFIED` ist nur bei reproduzierbar belegter Kausalität erlaubt. Wenn stattdessen mehrere plausible Ursachen bestehen, `HYPOTHESIS`; bei reinem Signal ohne Ursachenanalyse `UNKNOWN`. Eine spekulative Root Cause darf nicht als zwingende Änderungsvorgabe versendet werden. `repair_guidance` formuliert das **zu erfüllende Verhalten**, nicht zwingend einen Codepatch.

## 3. Identität und Fingerprints

- `case_key`: stabil über Code-Revisionswechsel und **reproduzierbar**: `SHA-256(RFC8785-JCS-UTF8({normalization_profile, contract_id, classification, normalized_symptom_key, scope_key}))`. `normalization_profile`, `normalized_symptom_key` und `scope_key` stehen explizit in `finding-detail`; ein Consumer darf sie nicht vom Agenten unkontrolliert übernehmen. Feldnamen sind genau die fünf aufgeführten, nicht sortierbare freie Parameter. Die RFC-8785-Kanonisierung ist normativ, einschließlich ihrer I-JSON-Grenzen; keine String-Separatorverkettung. Es enthält **keinen** neuen Code-Snapshot-Hash; sonst würden wiederkehrende Fehler nicht erkannt.
- `observation_digest`: SHA-256 über die kanonisch serialisierten Felder `{finding_id, run_id, baseline, classification, evidence_refs, expected, observed}`. Das schützt revisionsgebundene Beobachtungen gegen Vertauschung. Die normative JSON-Kanonisierung folgt RFC 8785 (JCS, UTF-8, I-JSON) und die Normalisierungsversion ist Bestandteil des Datensatzes. Der Python-Fixture-Generator demonstriert nur eine kompatible, eingeschränkte Teilmenge ohne besondere Unicode-/Floating-Point-Fälle und ersetzt keine vollständige RFC-8785-Implementierung.
- **Warnung:** `case_key` ist nur eine Gruppierungshilfe und beweist keine identische Ursache. `normalized_symptom_key` darf keine unredigierten Geheimnisse enthalten und muss kollisionsverdächtige Gruppierungen manuell überprüfbar machen.
- P09 darf anhand bloßer Hashgleichheit keinen False-Positive-Dispute verwerfen; es müssen Witness und Kausalzusammenhang geprüft werden.

## 4. Reihenfolge der Triage

1. Report- und Run-Lock auf P04 prüfen.
2. Contract-ID/Revision, Scope und P03-Geltung auflösen.
3. P08-Qualification und Evidence-Strength prüfen; ungültige oder verlorene Evidence wird nicht hochgestuft.
4. Finding-Klasse und Empfänger nach Owner-Matrix bestimmen.
5. Expected/Observed strikt getrennt rendern; Code-Snippets untrusted und redigiert behandeln.
6. Test-/Contract-Nachprüfung bestimmen; soweit möglich beide Seiten direkt referenzieren.
7. Ausgabe nur nach Privacy-Gate und schema-/semantischer Endvalidierung.

`finding-detail` kann für alle Klassen existieren, aber ein unqualifizierter Befund bleibt `UNVERIFIED/REVIEW_REQUIRED` und ist nicht als bestätigter Code-Bug weiterzugeben.
