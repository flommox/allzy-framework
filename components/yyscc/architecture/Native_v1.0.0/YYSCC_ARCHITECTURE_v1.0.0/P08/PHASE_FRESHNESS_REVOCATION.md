# P08 – Evidence Freshness, Revocation und Expiry

## Vier Zeitachsen
`observed_at` ist die behauptete Runnerbeobachtung; `signed_at`/Attestation-Zeit wird anhand vorhandener vertrauenswürdiger Attestation-Fakten geprüft; `verified_at` ist der Abschluss der tatsächlichen Validierung; `snapshot_valid_at` und `not_after` begrenzen Offline-Aussagen. Ungesicherte lokale Uhrzeiten beweisen keinen historischen Trust-Zustand. Clock-Skew wird per Hostpolicy beziffert, nicht als unlimitiertes Toleranzfenster interpretiert.

## Revocation
Widerruf kann Keys, Issuer, einzelne Evidence oder Report-Pakete betreffen. Neue Widerrufe werden als Event erfasst und invalidieren konsumpflichtige Belege. Key-Kompromittierung kann frühere Signaturen fragwürdig machen; trusted timestamp und Policy definieren, ob historische Qualifikation weiter zulässig ist. Für Trust-Snapshot gelten selbst signierte/autorisiert beschaffte Provenienz, Root-Fingerprint, Vollständigkeit der Revocation-Quelle und Max-Alter.

## Offline-Profil
Der Offlineprüfer darf `VERIFIED_AT_SNAPSHOT` nur ausgeben, wenn Snapshot Signatur/Root/Time und alle referenzierten Artefakte wirklich prüfbar sind, und zwar **nur** für den attestierten Snapshot-Zeitpunkt. Nach `not_after` oder bei fehlender Revocation-Vollständigkeit ist der Zustand `UNKNOWN` beziehungsweise `INCOMPLETE`. Ein scheinbar gültiger alter Report ist kein dauerhaft gültiges PASS.

## Expiry-Fail-Closed
Expiry oder revoked status hat Vorrang vor zuvor gespeicherten qualifizierten Ergebnissen. Ändert sich Policy oder Scope, wird die Qualifikation nicht einfach über neue Baseline hinweg kopiert. `REJECTED` bei nachgewiesener ungültiger Signatur oder Widerruf; `UNKNOWN` bei unzureichender Zeit-/Widerrufsevidenz. Beide verhindern Pflicht-PASS.
