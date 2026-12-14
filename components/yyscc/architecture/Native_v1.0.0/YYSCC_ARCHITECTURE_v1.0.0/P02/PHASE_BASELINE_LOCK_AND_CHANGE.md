---
phase: P02
scope: baseline-versioning-and-owner-change
status: ARCHITECTURE_FINAL_FROZEN
---
# P02 – Baseline-Lock, Provenienz, Migration und Docs-first

## 1. Freeze-Protokoll (spezifizierter Sollzustand)
1. Owner identifiziert alle geltenden Yin- und Yang-Quellen, normativen Teilbereiche, Normscope, Profile und Policy; Referenzierte Inhalte müssen tatsächlich physisch oder durch verifizierbar aufgelöste externe Sources verfügbar sein.
2. Parser validiert Syntax und Austauschformatversionen, inventarisiert Quelle/Contract-IDs, prüft Duplikate, Normativität, Referenzen und notwendige Yang-Facets; keine automatischen normativen Reparaturen.
3. Materialisierte Bytes werden gehasht; bei JSON wird normativ benannt, ob Source-Bytehash oder ein JCS-Objekthash verwendet wird. Die beiden Verfahren dürfen nicht miteinander verwechselt werden.
4. Owner kontrolliert formale `authority`-Angaben und bestätigt den aktuellen Normscope vor dem Check; die eigentliche Trust-Verifikation verwendet projektseitige, vorab definierte Trust-Policy und wird später durch P08/P11 konkretisiert.
5. `BaselineLock.payload` enthält identifizierbare `spec_manifest_digest`, je einen Yin- und Yang-Quellenbestand samt Digests, Scope/Policy-Digest, Contractinventar-Digest und `canonicalization: RFC8785-JCS`. Das getrennte äußere `lock_digest` ist exakt SHA-256(JCS(payload)).
6. Bevor irgendeine spätere Gate-Freigabe erteilt wird, wird der relevante Quellen- und Trust-Zustand mit der Baseline nochmals auf Unverändertheit geprüft. Nach Norm-/Policy-Änderung wird ein neuer Lock erzeugt, kein Hash im alten überschrieben.

## 2. Trust ist kein SHA-Feld
Ein Digest bestätigt beim Vergleich von Bytes die Unverändertheit **gegenüber einer gegebenen Referenz**. Er beweist weder Urheberrecht noch Bearbeitungsberechtigung. Deshalb trennt das Provenienzmodell `publisher_claim`, `authority_ref`, `trust_profile_ref`, `attestation_type` und die spätere `verification_state`. Die synthetischen Beispiele setzen fiktive lokale Owner-Claims und behaupten **keine** validierte kryptografische Signatur.

## 3. Versionsmatrix
| Änderung | Manifestrevision | Contractrevision | Baseline-Lock | Alter PASS auf neue Bytes? |
|---|---:|---:|---:|---|
| Byte-identische erneute Nutzung | gleich | gleich | gleich möglich | nur bei identischem gesamten Verifikationsschlüssel |
| Rechtschreibung in Normquelle (Owner: semantisch gleich) | neue Source-/Manifestbindung | ggf. gleich | **neu** | nicht ohne neue Bindungsprüfung |
| Neues verpflichtendes MUST | **neu** | neu/zusätzlicher Contract | **neu** | niemals |
| Verbotsschwelle angepasst | **neu** | **neu** | **neu** | niemals |
| Prüforakel/Pflichtmethode geändert | **neu** | ggf. normativ neu | **neu** | niemals ohne neuen Nachweis |
| Nur Implementierungscode geändert | Spec kann gleich bleiben | gleich | Spec-Lock gleich | alter Code-PASS ist auf neuen Code nicht gültig |
| Externer Reviewkommentar ohne Normwirkung | ggf. unverändert, wenn außerhalb gelockter Quellen | gleich | gleich | nur wenn Verifikationsinput wirklich unverändert |
| Eigentümerwechsel/Trust-Keyrotation | autorisierte Governanceänderung | ggf. gleich | meist neuer Trust-/Policy-Lock | neuer Trust-Check erforderlich |

## 4. ChangeRequest-Statusmodell
`DRAFT → SUBMITTED → (APPROVED | REJECTED | NEEDS_CLARIFICATION) → (PUBLISHED nur aus APPROVED)`. `PUBLISHED` benötigt neue Source-Bytes, Manifestrevision und `new_baseline_digest`. `DRAFT`, `SUBMITTED`, `NEEDS_CLARIFICATION` und `REJECTED` berühren den aktiven Normbestand nicht. Jeder Wechsel ist mit Actor-Ref, Zeit, Entscheidung und überprüfbarer Authority gekennzeichnet. Actor-Ref ist **keine Login-Pflicht**; lokaler Owner ist möglich. Ein Programm kann nicht durch `status: APPROVED` allein die Rechtmäßigkeit behaupten – der Owner-/Trust-Validator muss die Provenienz prüfen.

## 5. Migrationstypen
- `schema_upgrade`: strukturelle Austauschformatmigration; darf keine Normbedeutung heimlich ändern.
- `contract_revision`: dieselbe fachliche Verpflichtung wird explizit geändert; ID bleibt stabil, Revision steigt.
- `identity_split`: ein Contract wird in mehrere neue Contracts zerlegt; `supersedes`/`replaced_by` referenzieren Alt und Neu, Pflichtinventar muss neu geprüft werden.
- `identity_merge`: mehrere Verträge werden mit Owner-Genehmigung konsolidiert; die neue ID übernimmt nicht unbemerkt alte Beweise.
- `deprecation`: alter Vertrag wird im neuen freigegebenen Normscope entfernt, mit Begründung und nachvollziehbarem Review; alte historische Archive bleiben erhalten.

## 6. Downgrade-/Replay-Schutz
Ein alter Lock mit bestandenen Tests kann nicht einfach als neuer Prüfstand ausgegeben werden. Source- und Policy-Digests müssen im aktuellen Request dem aktuellen Repository-Snapshot, dem geplanten Verifier-Stand und den tatsächlichen Evidence-Artefakten entsprechen. Diese End-to-End-Kombination und die Replay-Prüfungen werden in P08/P04 definiert; P02 schafft den reproduzierbaren Normanker.

## 7. Fehlerpfade und Wiederaufnahme
Fehlende Sourcebytes, unbekannte Revision, ungeprüfte Authority, geänderte Scope-Variable, im Lauf mutierte Quellbytes oder nicht eindeutig aufgelöste `supersedes`-Ketten führen zu Blocker/Review. Rückkehr erfolgt über autorisierte Entscheidung + neuen Norm-Snapshot. Ein angefangener Prüfjob kann nicht die alte Checkidentität für eine geänderte Norm wiederverwenden.
