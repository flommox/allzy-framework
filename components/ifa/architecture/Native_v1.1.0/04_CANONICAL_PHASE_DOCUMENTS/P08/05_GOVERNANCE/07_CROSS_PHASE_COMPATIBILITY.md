# P08 — Explizites Cross-Phase-Compatibility-Mapping

## P03: Transport vs. Work/Gate

Der P08-Handoff-Transport ist ein Zusatzdatensatz innerhalb des P03-Journal-/Ledger-Modells; er führt **keine** zweite globale Lifecycle-Achse ein. Die P08-Transportzustände `PREPARED`, `COPIED`, `DOWNLOADED`, `DISPATCHED`, `ACKNOWLEDGED_UNKNOWN` werden als Events auf die vorhandene `delivery_status`-Achse projiziert. Batch-/Fragment-Sammelzustände sind lokale Containerstatus und dürfen weder `verification_status` noch `approval_status` hochsetzen.

Rückgaben werden zuerst als P03-`ingest_id`/`ReturnCandidate` mit unverändertem Hash aufgenommen. Eine lokale Attribution wird nur bei eindeutiger `(handoff_id, attempt_id, source_snapshot_id, package_id, work_unit_id falls erforderlich)`-Identität plus bestätigtem Hash gebunden. `AMBIGUOUS`, `UNKNOWN_ORIGIN`, `CONFLICT` oder `STALE` bleiben ungeprüft. `APPROVED` ist allein den jeweiligen Gate-Ownern vorbehalten.

## P04: Promptvarianten und Hash-Domänen

`P08_HANDOFF_ENVELOPE.profile_snapshot_ref` und `target_profile_ids[]` referenzieren P04-Profile mit festgehaltener Version. `content_digest` kommt aus dem P04-Composer und bleibt byteidentisch. P08 legt darüber einen eigenen **Transport-Root-Digest** aus dem Transportmanifest (ohne `root_digest` und ohne die Manifestdatei selbst) und einen getrennten physischen ZIP-SHA. Gleiche P04-Quellenbytes und Profile liefern denselben P04-Content-Digest; ZIP-Kompression/-Zeitstempel dürfen den logischen P08-Root-Digest nicht ändern.

## P05: Package Planning ist kein neuer P03 Lifecycle

`task_kind=PACKAGE_PLANNING` in P08 ist lediglich das Transport-Etikett für einen P05-Modularisierungs-Teilauftrag und erzeugt weder eine neue P03-Statusachse noch neue Modul-/Work-Unit-Owner. Der freigegebene P05-Plan ist Eingang, nicht Ergebnis eines P08-Batch-Splits. Abhängigkeitsgraph und Parallelisierbarkeit werden aus P05 bezogen, nicht neu berechnet.

## P06: Gate A

P08 transportiert Yin/Yang-Auftrags-/Rückgabehüllen. P06 validiert gegen Genesis, prüft Coverage, technische Konsistenz und notwendige semantische Reviews. Ein `P08_RETURN_CANDIDATE` mit `completeness=COMPLETE` bedeutet niemals `SPEC_APPROVED`.

## P07: Docs-Handoff und Rückgabetransport

- P07 `transport_kind=THREE_FILES` entspricht P08 `transport_kind=FILES`; P07 `ZIP` und `MARKDOWN_BUNDLE` bleiben äquivalent benannt. P07 `ADAPTER` entspricht P08 `ADAPTER` für den eingehenden Kanal und P08 `DIRECT_ADAPTER` für die ausgehende Methode. Die Abbildung ist dokumentiert, keine stillschweigende Schemaänderung an P07.
- P07 `P07_DOCS_RETURN.handoff_id/attempt_id/source_snapshot_id/package_id` müssen aus dem untrusted P08 `claimed_*` gegen das lokale Ledger matchen; die Fremdclaims sind keine Authorität.
- P07 `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md` bleiben logisch **exakt drei** kanonische Dateien. P08-Manifeste, Readmes, Prompts und Transportquittungen sind nur Hüllen. Ein Docs-Handoff hat `task_kind=IMPLEMENTATION_DOCS` und `package_id`; bei P07-Coding gilt `task_kind=CODE_WORK_UNIT` mit **genau einer** `work_unit_id`.
- P07 Gate B bleibt alleiniger Docs-Acceptance-Owner, P08 kann lediglich `ReturnCandidate` bereitstellen. Ein neuer Agent erzeugt neuen Attempt, nicht eine neue kanonische Docset-Authority.

## P09: Gate C

P09 konsumiert die P08-Kandidaten zusammen mit dem aktuellen P07-Approval. `RETURN_RECEIVED`, `ASSEMBLED`, `DOWNLOADED`, `DISPATCHED` und `is_external_ack_verified` sind niemals Beleg für Compilation, Runtime-Tests, Security oder Release. Alle fehlenden externen Testnachweise bleiben `NOT_RUN`/`BLOCKED`; P08 implementiert keinen Work-Unit-Codevalidator.

## P10: Security Gate

Safe ZIP-Limits, Parser-Fuzzing, OS-spezifische Adaptervalidierung, tatsächliche Datenweitergabe-Tests und Lizenzprüfung stehen im P10-Security-/Cross-Audit. P08 dokumentiert verpflichtende Sicherheitsinvarianten und synthetische Negativfälle, behauptet aber keinen End-to-End-Security-PASS.
