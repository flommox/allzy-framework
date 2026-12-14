# P08 – Run History, Append-only Event Ledger und Archivbeweise

## Run- und Eventidentität
Ein neuer Conformance-Run erzeugt neue `run_id` und einen neuen `RUN_CREATED`-Event. Alle Events tragen `sequence`, `event_id`, `run_id`, `previous_event_digest`, `event_digest`, `payload_digest`, Actor und Zeitpunkt. Bei einer versiegelten History beginnt die Sequenz bei 0; jeder nächste Eintrag referenziert den Vorgänger ohne Lücke; `sealed_head_digest` referenziert den letzten Event. Eine neue Code-Revision erzeugt einen neuen Run mit optionalem Supersession-Link, niemals das Umschreiben des vorherigen Runs.

## Echte Tamper Evidence
Ein Hash-Chain allein kann nachträglich vollständig neu generiert werden. Zur Resistenz gegen bösartige Umschreibung muss ein Checkpoint-Digest unabhängig autorisiert signiert, extern notariert oder in einer vom beurteilten Coding-Agent getrennten Host-Trust-Domäne persistiert werden. Das gewählte Assurance-Tier wird mit der Trust Policy dokumentiert. `audit_state=TAMPER_EVIDENT` ohne überprüfbaren Checkpoint ist unzulässig. Im Architekturbeispiel sind Digests modelliert; **kein echter Preimage-/Signature-Test** findet statt.

## Historie und Konflikt
Eine Requalifizierung hebt alte Findings nicht auf; sie fügt einen neuen Event und einen neuen Qualifikationsdatensatz hinzu. Ein späterer Widerruf (`EVIDENCE_REVOKED`) markiert die aktuelle Trustfähigkeit nicht mehr gültig, löscht aber keine archivierte Entscheidung. Wiederholtes Replay eines alten Report-Events wird anhand Run-ID, Nonce, Baseline und Checkpoint erkannt. Mehrfachzustellung mit identischem Event-ID und identischem Inhalt kann idempotent behandelt werden; gleiche ID mit anderem Inhalt ist `EVIDENCE_INVALID`.

## Retention und Recht
Ein auditpflichtiger Event kann nach projektpolitischer Aufbewahrungsfrist gelöscht werden; dann muss die Historie als unvollständig bzw. archiviert ausgewiesen werden. Weder „append-only“ noch Signatur implizieren unbefristete Speicherung personenbezogener Daten. Sichere Datenminimierung, getrennte Belege und Retention-PoI werden in `PHASE_PRIVACY_RETENTION.md` behandelt.
