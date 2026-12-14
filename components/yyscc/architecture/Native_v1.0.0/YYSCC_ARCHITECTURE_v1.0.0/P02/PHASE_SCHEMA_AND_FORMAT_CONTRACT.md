---
phase: P02
scope: machine-readable exchange-format
status: ARCHITECTURE_FINAL_FROZEN
---
# P02 – Datenformate und Schema-Verträge

## 1. Formatfamilien
Die P02-Schemas sind herstellerneutrale, maschinenlesbare **Austauschverträge**, keine Vorgabe, wie eine bestimmte Zielsoftware intern gebaut sein muss. Alle verpflichtenden Kernfelder sind in Englisch benannt. Mit `schema_version` werden Formatänderungen getrennt von `contract_revision` und `manifest_revision` verfolgt. Für normative Objekte gilt standardmäßig `additionalProperties: false`; optionaler `extensions`-Bereich kann Namespaced-Inhalte tragen, ohne die bekannte Norm umzudeuten.

| Schema | Autoritative Aufgabe | Wichtige Invarianten |
|---|---|---|
| `spec-manifest` | Geschlossenes Inventar, Owner, Quellen, Scope, Profilreferenzen | Quelle/ID/Revisionsbezug, YIN/YANG/POLICY Materialisierung |
| `yin-intent` | Fachliche Norm, Modalität, beobachtbare Wirkung | Eine verpflichtende Yin-Absicht hat konkrete Yang-IDs |
| `yang-obligation` | P00 Contract Anchor plus Yang-Facets | Nested Anchor bleibt exakt P00-konform; Facets vollständig und begründet |
| `applicability-expression` | Typsichere, ausführungsfreie Geltungsregeln | nur `literal|equal|in|not|and|or`, unknown bleibt unresolved |
| `verification-profile` | Methode, Capability, Orakel, positive/negative Bedingungen | keine Beweisbehauptung, nur spätere Prüfpflicht |
| `baseline-lock` | Revisionsgebundene Norm-Kopie für einen Check | SHA256 der kanonischen Payload, Vertrauen getrennt von Hash |
| `contract-registry` | Aktive Yin/Yang/Verifikations-Sammlung | einzigartige IDs, nur existente aktive Ziele und Quellen |
| `change-request` | Autorisierter Vertrag-/Format-/Scope-Change | `PUBLISHED` nur mit Entscheid und neuem Baseline-Digest |
| `vendor/p00-contract-anchor` | unveränderte gebündelte P00-Ankernorm | SHA256 exakt gleich mit P00 `schemas/contract-anchor.schema.json` |

## 2. Identitätsräume und Resolver
Alle externen P02-Schema-$refs sind interne, **URN-adressierte lokale Schemas**, kein Netzwerkladevorgang. Die Schema-Registry verknüpft die `$id` mit vorhandenen Ressourcen. `$ref: urn:yy:scc:schema:contract-anchor:v1` ist ausdrücklich die P00-Ankerquelle, in `PHASE_DATA_SCHEMAS/vendor` nur als unveränderte Kopie für offline arbeitende Validatoren geliefert. Eine URL-/Network-Resolver-Fallback darf nicht heimlich aktiviert werden. `ref` auf eine nicht verfügbare Norm blockiert den Check. Source-URIs in Beispielen sind referenzierte Fixture-Pfade; reale Publisher dürfen ihre eigenen lokalen/abstrakten URI-Schemata verwenden.

## 3. Syntaktische und semantische Validierung
JSON Schema 2020-12 prüft Feldtypen, Enums, Kardinalitäten, bekannte Properties und bedingte Required-Regeln. Es kann **nicht** ohne zusätzliche Logik feststellen, dass ein Digest den tatsächlichen Bytes entspricht, zwei Contracts semantisch identisch sind, ein Owner die nötige Authority besitzt, alle Yin↔Yang-Kanten vollständig sind oder ein `not_applicable`-Grund fachlich plausibel ist. P02 definiert deshalb einen zweiten, eigenständigen **Cross-Object Validator** als Sollvertrag. Das enthaltene `AUDIT/validate_p02.py` prüft exemplarisch aktive ID-Eindeutigkeit, Sourcehashes, Normreferenzen, Facet-Vollständigkeit, Sample-Lock und P00-Schema-Kompatibilität. Es ist ein **Dokumentations-Audittool**, keine spätere universelle Conformance Engine.

## 4. Kanonischer Hash und Datenverlust
P02 normiert `sha256(RFC8785-JCS(payload))` für `lock_digest`. Der Lock selbst wird nicht mitgehasht; damit gibt es keine Hash-Selbstreferenz. Bei Formaten außerhalb JSON muss ein unabhängiger, gesonderter Bytehash gelten. Importer dürfen Zeichenketten nicht stillschweigend normalisieren, JSON-Objektschlüssel doppeln, Zahlen runden oder Arrayreihenfolgen ordnen. Die synthetische Fixture verwendet lediglich einfache ASCII-Strings ohne kritische Floatwerte: ihre lokal mit Python erzeugte sortierte Serialisierung stimmt für **diesen eingeschränkten Input** mit JCS überein. Dies ersetzt ausdrücklich **keine** vollständige RFC-8785-Konformitätsprüfung des späteren Checkers. Dafür gehören separate Vektoren, Unicode- und Zahlencases in P08/Implementierung.

## 5. Verifizierbarkeit und Negativfixtures
`EXAMPLES/*.example.json` sind syntaktisch valide **Entwurfstests** und können miteinander in einem Fixture-Bestand verbunden werden. `EXAMPLES/negative/*.invalid.json` müssen entweder vom JSON-Schema oder vom Cross-Object Validator abgewiesen werden. Eine einzelne positive Fixture ist keine reale Source- oder Runtime-Evidence; der Status `provenance.verification_state: UNVERIFIED` ist absichtlich als Warnung vorhanden und darf bei einem echten strikten Gate keinen Trust-PASS erzeugen.

## 6. Ergänzende semantische Pflichten
- Bei `inventory_mode: CLOSED` muss die Vollständigkeit der vom autorisierten Owner deklarierten Quellenmenge nachweisbar sein; ein selbst herausgefiltertes Muss darf den Denominator nicht verkleinern.
- Jedes Norminventar enthält einzelne, revisionsgebundene `MUST`/`MUST_NOT` und die explizit policy-gehärteten übrigen Modalitäten.
- Ein `YangObligation.anchor.related_yin_ids` darf nicht einem unpassenden `YinIntent.yang_contract_ids` widersprechen.
- Eine Facetliste enthält jeden definierten Facetnamen höchstens einmal, Pflicht-Facets vollständig; `not_applicable` enthält einen nichtleeren Reason.
- Der P00-Anker mit `verification_requirements` und die P02-`verification_profiles` haben korrespondierende IDs, Methoden und Evidenceklassen.
- `source_ref.digest` muss zu einer materialisierten, autorisierten Quelle der gleichen Revision gehören; eine frei erfundene URI wird nicht stillschweigend geladen.
- Normrevision wird niemals aus Zeilenposition, Dateiname, Timestamp oder Provider-Account abgeleitet.

## 7. Versionierte Erweiterungen
Neue `kind`-Werte können nicht allein per unkontrolliertem String in den P00-Anchor eingeführt werden. Zusätzliche projektspezifische Semantik gehört in Namespaced-Extensions oder in eine autorisierte gemeinsame Schema-Revision. Bei unbekannter Pflicht-Extension blockiert die Engine, statt sie zu ignorieren. Eine optionale Extension mit reinem Informationsgehalt darf für einen bereits bekannten Normumfang ignoriert werden, sofern die Policy das ausdrücklich erlaubt.
