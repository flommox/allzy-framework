# P12 – Quellenhierarchie, prüfbare Evidenz und Auditunabhängigkeit

1. **A0**: aktuelle konkrete Nutzerentscheidungen. Keine eigenmächtigen proprietären Produktregeln.
2. **A1**: eingefrorene P00-Originaldatei und deren Requirements/Phase-DAG; P12 darf nur klar versionierte nachgelagerte Präzisierungen treffen, keine ursprüngliche Datei manipulieren.
3. **A2**: P01–P11 Normen ausschließlich in ihrem jeweiligen Owner-Scope, nicht als anonymer Ersatz von P00.
4. **A3**: historische Task-ZIP und die darin referenzierten Legacy-Frameworkdocs; bei Konflikt nach A0/A1 ausgeschlossen.
5. **A4**: historische ALLZY/Ownzy-/Fidelity-/Wire-/Prism-SSoT; Kontext, keine Pflichtabhängigkeit.

### Unabhängige Revisionsmethode
- **Erste Prüfstrecke**: originale Phasenautoren-Schema-/Beispielvalidatoren, aus Original-ZIPs frisch ausgeführt bzw. protokolliert. Deren Aussagen sind nicht allein die Freigabegrundlage.
- **Zweite Prüfstrecke**: eigenständig verfasster struktureller Gesamtvalidator `AUDIT/INDEPENDENT_STATIC_RESULT.json` bzw. `AUDIT/verify_p12.py` mit Datei-Hashing, Anker-/Owner-/Test-/Schema-Abgleich unabhängig von den Phasenautorregeln.
- **Fachliche dritte Strecke**: explizite Querschnittsmatrix, Widerspruchs-/Authority-Matrix, negativen Fallinvarianten und dokumentierte Entscheidung `P12-DEC-CLI-001`.
- **Geltungsgrenze**: methodische Unabhängigkeit von den bisher berichteten Phase-Validator-Ergebnissen; **keine** organisatorisch getrennte externe Prüfperson. Bei regulatorischer/vertraglicher Pflicht eines Dritten wäre ein zusätzlicher externer Audit weiterhin erforderlich.

### Welche Evidenz was beweist
- SHA-256: Gleichheit zum fixierten Bytesnapshot, kein Sicherheitszertifikat.
- CRC: ZIP-Leseintegrität gegen zufällige Beschädigung; nicht adversariale Authentizität.
- Schema-Metaprüfung: JSON-Schema ist syntaktisch valide; Semantik bleibt zusätzliche Prüfschicht.
- Beispiel-Payload-Prüfung: das synthetische Beispiel genügt der Schemaform; keine echte Produktvalidierung.
- Requirement-Trace: die Anforderung kommt in der zuständigen Ownerdokumentation und im Testplan vor; daraus folgt nicht logische Vollständigkeit jeder Prosa.
- Normative Fachreview: dokumentierte Entscheidungsregeln und Gegenbeispiele; kein mathematischer Beweis allgemeiner Programmeigenschaften.
- Implementierungsbeleg: aktuell keiner; künftige Checker-Version braucht einen eigenen VerificationRequest und Runtime-Lock.
