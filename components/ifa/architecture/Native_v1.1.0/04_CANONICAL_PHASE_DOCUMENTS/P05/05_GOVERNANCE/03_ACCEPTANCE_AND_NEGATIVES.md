# P05 — Definition of Done, Prüfgrenzen und Negativregeln

## Phasenabschluss
Die P05-Architekturdokumentation ist nur vollständig, wenn **alle 12 Owner-Requirements** normativ dokumentiert, ihre P00-Quellen und P04/P03-Schnittstellen konsistent, die sieben normalisierten Artefakt-Schemas lesbar, Beispiel-Fälle ausgearbeitet, Audit- und Quellmanifest vollständig und die 5 Vorgängerarchive byteidentisch sind.

## Laufzeit-DoD (noch NICHT getestet)
- Erstellter Genesis-Prompt basiert auf realen und freigegebenen Templates, benutzt explizite Nutzerinputs und den ausgewählten Provider/Format; keine externe KI läuft in der App.
- Genesis-Reimport hat verifizierte Originalbytes, sichere Pfade, Quarantäne, Revisionbindung und eindeutige Zuordnung.
- Segmentation/Modularization/Package Planning werden **extern erstellt**; App prüft IDs/Hashes/Coverage/Owner/Zyklen, dokumentiert semantische Ungewissheit und fordert Human Approval.
- Kein fachliches Erfinden/Ändern von Quellanforderungen, Modulen, Package-Ownership oder Work Units durch die Application.
- Export/Re-Import, Offline/Copy funktionieren ohne optionalen Adapter; Providerprofile und Plattformziele beliebig erweiterbar.
- Fehlerberichte führen zu externen Korrekturen; die App verändert Originalbytes nicht selbst.

## Blocker vs Review vs Fail
- **BLOCKED:** Input/Template/Source/Dependency/Lizenz für Export fehlt, Sicherheits- oder Hashprüfung scheitert, Owner ungültig, Zyklus.
- **FAILED:** deterministischer Vertragsfehler, z. B. unzulässiges JSON oder doppelte ID.
- **NEEDS_REVIEW:** fachliche Mehrdeutigkeit, ungewöhnliches Compact-Risiko, unklare Authority, unvollständige nachvollziehbare Semantik.
- **PASSED:** nur nach *allen* definierten technischen Checks, mit Scope und nachweisbarem Snapshot. Fachliche Freigabe ist gesondert.

## Spätere Validierung
`04_REGISTERS/P05_ACCEPTANCE_SCENARIOS.json` definiert 76 benannte Positiv-/Negativ-Szenarien. `execution_status=NOT_RUN_APPLICATION` ist verpflichtend, bis echte Implementierung/Runtimes verfügbar sind. Die maschinellen Fixture-/Schema-Tests beweisen allein Konformität der Architekturaustauschformate.
