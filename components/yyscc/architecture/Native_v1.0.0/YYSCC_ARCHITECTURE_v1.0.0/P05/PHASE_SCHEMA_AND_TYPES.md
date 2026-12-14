# P05 – Schema And Types


## Welche Semantik geprüft wird
P02 bestimmt, welche Aspekte verpflichtend sind. Der statische Feldvergleich umfasst (wo normativ): Feld-Existenz, required vs optional, absent vs explicit null, nullable, `undefined`/Uninitialized, String/Number/Boolean/Object/Union/Generic, Enum-Grenzen, Constraints `(min,max,pattern)`, zusätzliche/unbekannte Felder, Verschachtelung, Arrays, map keys, Deserialisierung, serialisierte Defaults, Versionen und Schema-Migrationen. Ein `required`-Feld in einer Source-Type-Definition ist noch kein Beweis, dass ein Runtime-Serializer es garantiert ausgibt.

### Paritätsalgorithmus (konservativ)
```
for each normative field path in bound Yang type facet:
    assert matching resolved implementation type OR record UNRESOLVED
    compare presence, nullable, value domain, serialization and schema-version axes
    if sound witness of violation: CONTRADICTED
    elif every required type/subtype/transform edge proved: PROVEN
    else: INCONCLUSIVE
```
Für ein normatives `MUST_NOT` braucht der Verifier einen sound geschlossenen Scan der relevanten Typ-/Serializer-Domäne. Ohne solche Schließung keine Universal-Aussage. Für ein `MUST` kann ein eindeutiger durchgereichter statischer Typproof reichen, sofern der Vertrag nur die statische Typeigenschaft verlangt.

### Typische Gegenbeispiele
- Pflicht `user_id:string`, Implementierung `user_id?:string` → belegte Mismatch bei bekanntem Serialisierungspfad.
- `null` wird als leerer String behandelt, obwohl Yang eine explizite Null-Unterscheidung fordert.
- Enum-Value `TEMPORARY` implementiert obwohl vom Vertrag ausgeschlossen.
- `min_length=5`, Validator akzeptiert 4 (nur falls tatsächlich analysierbare Validatorlogik).
- Config hängt `additionalProperties` an trotz P02-Verbot.
- Source-Typ korrekt, aber dynamischer Deserializer/ORM nicht aufgelöst → `INCONCLUSIVE`, nicht `PROVEN`.

### Verbotene Abkürzungen
Automatische Korrektur der Yang-Spezifikation auf Codeform, stilles Entfernen unbekannter Pflichtfelder, TypeScript-only Runtimeannahmen oder alleiniger Vergleich der Feldnamen sind nicht zulässig. P05 bestimmt kein neues anwendungsspezifisches Type DSL, sondern liefert eine interoperable Paritätsprojektion.
