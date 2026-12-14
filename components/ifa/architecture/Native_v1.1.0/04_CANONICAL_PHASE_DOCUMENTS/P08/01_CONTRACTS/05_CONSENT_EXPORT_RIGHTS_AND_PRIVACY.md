---
id: ifa.p08.05
phase: P08
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03_P04_P05_P06_P07
requirement_anchors: [IFA-EXT-010, IFA-HOF-011]
language: de
---

# P08.05 — Consent, Exportscope, Rechte, Datenschutz

**Geltung:** Normativer P08-Architekturvertrag, keine tatsächliche IFA-Implementation und keine KI-/Codeausführung. Vorphasen bleiben byteunverändert. Bei Konflikt hat P00 bzw. der fachliche Vorgänger-Owner Vorrang; Fehlstellen werden als `UNRESOLVED` dokumentiert, nicht kreativ ergänzt.


## Expliziter Nutzereingriff vor externer Weitergabe
Die Zustimmungsansicht nennt `handoff_id`, `adapter_id`, Zielidentität, voraussichtliche Dateigrößen, jedes exportierte Source-Objekt (inklusive Sensitivitätslabel), Credential- und PII-Risiken, Rechtebasis und ob Daten das Gerät verlassen können. Sie enthält eine echte Abwahlmöglichkeit, ohne den Kernworkflow zu blockieren. Eine frühere globale Zustimmung darf nicht als Blanket-Consent für neue fremde Empfänger benutzt werden.

`P08_CONSENT_GRANT` bindet präzise auf `handoff_id`, `adapter_id`, `target_identity`, `source_manifest_digest`, `approved_file_digests[]`, `actor_id`, `granted_at`, `scope` und Optionalablauf. Wenn die Source-Dateien, das Toolprofil oder Empfänger wechseln, ist eine neue Zustimmung erforderlich. `revoked=true` unterbindet künftige Weitergaben; die bereits extern geteilten Bytes kann die lokale IFA nicht zurückholen.

## Rechte-Gate
Bestehende historische Templates oder importierte Quellen ohne bestätigte Weitergabelizenz dürfen nicht im öffentlichen Distributionspaket erscheinen. Für tatsächliche externe Agenten-Handoffs muss je Quelle **eine erlaubte Übertragungsbasis nachgewiesen** werden, nicht durch Auswahl eines beliebigen KI-Modells fingiert. Der Gate-Status kann `PUBLIC_REDISTRIBUTABLE`, `PRIVATE_USER_AUTHORIZED`, `LOCAL_ONLY`, `UNRESOLVED` sein (normative Semantik, kein neues Lizenzrecht). Bei `LOCAL_ONLY/UNRESOLVED` gilt Transportblockade; manuelle Exporte mit diesen Quellen dürfen nicht irreführend als rechtlich frei weitergabefähig ausgewiesen werden. Separat der Nutzer verantwortete lokale private Verarbeitung nur im zulässigen Rechtekontext.

## Secrets/PII
Standardmäßig werden Tokens, API-Keys, lokale Home-Pfade, Prompt-Templates mit versteckten Secrets und personenbezogene Daten vor externer Weitergabe erkannt und zur manuellen Prüfung markiert. Wenn kein zuverlässiger Scanner vorliegt, Status `NOT_ASSESSED`, nie `CLEAN`. Sensible Daten dürfen nicht ungefragt in Logs, `HANDOFF_INDEX`, Clipboard oder Download-Verzeichnis landen. Redaktion nur als separate, ausdrücklich genehmigte **neue Exportkopie** mit eigener Hash-Provenienz, Original bleibt unverändert.

## Grenzen von Consent
Consent bestätigt nur erlaubte Übertragung; er bescheinigt nicht inhaltliche Richtigkeit, nicht die Veröffentlichungslizenz und nicht die Antwort des Agenten. Jeder Export erhält manipulationsgeschützten Audit-Journaleintrag in der P03-Domäne. Fehler bei Audit-Commit verhindern ein irrtümliches `DISPATCHED` ohne nachvollziehbare Ereignisspur.
