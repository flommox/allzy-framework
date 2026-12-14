# P12 – Risiko- und Limitationsregister / Kein falsches 100-%-Versprechen

| ID | Severity für Dokumentations-Freeze | Sachverhalt | Bewertung und Gate |
|---|---|---|---|
| R-01 | P2, nicht blockierend | 904 Vorgänger-Produktakzeptanzszenarien sind nur geplant | Vollständige Soll-Spezifikation vorhanden; produktive Freigabe gesperrt bis Implementierung und Ausführung |
| R-02 | P2, nicht blockierend | 48 P12-Dokumentations-Szenarien sind vorab geplant, nicht auf einem produktiven Checker ausgeführt | P12-Quell- und Schema-/Validatorprüfungen sind separat tatsächlich ausgeführt; Tests künftig verifizieren |
| R-03 | P2, nicht blockierend | Kein organisatorisch unabhängiger externer Prüfer | Methodisch unabhängiger Validator vorhanden; keine externe Zertifizierung behauptet |
| R-04 | P2, nicht blockierend | 1.926 historische KB-Dateien nicht semantisch voll gelesen | P00 klassifiziert nur relevante Quellpakete; kein stilles Eigenprodukt-Normimport |
| R-05 | P2, nicht blockierend | P02–P07 historischer Zusatzbericht nicht im inneren Manifest | Original-Gesamt-SHA-256 + CRC und parsebarer Bericht sichern den konkreten Stand |
| R-06 | P2, nicht blockierend | P10 enthält manifestiertes `__pycache__`-Artefakt | Bytecode nicht normativ, nicht ausführen; in nächster Packaging-Version entfernbar |
| R-07 | CLOSED | P00 vs P10 Exit0-Auslegungsunterschied | P12-DEC-CLI-001 fixiert Release- vs Utility-Gültigkeitsbereich, CI Negative Test |
| R-08 | zukünftiges Produkt-Gate | Sicherheits-Isolation und Cryptographic Attestations nur modelliert | Für reale Software unverzichtbare Runtime- und externe Prüfungen ausstehend |
| R-09 | zukünftiges Produkt-Gate | Fremde CI-/Deploy-Controller können Gate missachten | Release-PASS ist keine extern erzwungene Deployment-Garantie; Verbraucherpflicht |
| R-10 | zukünftiges Produkt-Gate | Nicht unterstützte Sprachen/Contracts, undeutliche Specs | Muss zu UNKNOWN/SPEC_GAP und BLOCKED führen, kein semantischer Schätzwert-PASS |
| R-11 | zukünftiges Produkt-Gate | Generated tests und AI Reviews können manipuliert werden | Keine autonome Gate-Autorität; Tests bedürfen Owner-Freigabe und Trust |
| R-12 | zukünftiges Produkt-Gate | TOCTOU, Egress, ArchiveBomb, Secret-Leak und Cleanups | P11 spezifiziert notwendige Kontrollen, Realtest noch offen |

## Kein noch offener P0/P1-Befund für dokumentarische Normkonsistenz
Die unabhängige Maschinenprüfung weist keine Fehler in verifizierten Struktur-/Schema-/Trace-Prädikaten nach. Der einzige konkret identifizierte semantische Normkonflikt (`R-07`) wurde als versionierte P12-Auslegung geschlossen. Das ist **nicht** gleichbedeutend mit Beweisfreiheit aller möglichen versteckten natürlichen Sprachwidersprüche. Werden solche gefunden, muss der Freeze invalidiert werden.

## Praktische Re-Open-Trigger
Änderung einer MUST-ID oder Owner-Zuordnung, API/Schema-Inkompatibilität, zusätzlicher normativer Dienst, geänderte N/A-Rechte, andere `PASS`-Semantik, Erweiterung eines verpflichtenden Denominators, fehlender Source-Fingerprint, neue Host Trust-Bedingung, geänderte KI-Gate-Autorität oder ein nicht dokumentierter Cross-Contract-Konflikt.
