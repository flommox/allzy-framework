---
phase: P02
scope: identifiers-and-relations
status: ARCHITECTURE_FINAL_FROZEN
---
# P02 – Identifier, Normativität und Yin/Yang-Verknüpfungen

## Identitäten (normativ)
Die Identität eines Vertrags ist eine **logische Normidentität**, nicht ein Dateiname, eine Zeilennummer, eine Git-Branch oder eine Agentenausgabe. Der Normpublisher vergibt projektweit eindeutige und revisionsübergreifend stabile IDs. Urn-, URI- oder namespaced String-Schemata sind möglich; das Manifest nennt genau eine Identifier-Policy. Vertrags-IDs werden innerhalb eines Spec-Namespaces und Case-sensitiv verglichen. Ein stark strukturiertes Beispiel lautet `urn:yy:contract:example.session.lockout`; `contract_revision: 1.0.0` wird in einem eigenen Feld geführt. Das ältere P00-Beispiel mit einem numerischen Suffix gilt als gültiges historisches Beispiel, ohne die Regel „Revision getrennt von ID“ aufzuheben. Migration aus historisch versionsgebundenen IDs erfolgt nur über explizite `supersedes`-/Alias-Verträge.

| Identität | Bedeutung | Wechselgrenze |
|---|---|---|
| `source_id` | logische Quelle innerhalb eines freigegebenen Spec-Satzes | Quellenänderung ⇒ neuer Hash; neue logische Quelle ⇒ neue ID |
| `yin_intent_id` | fachliche Verpflichtung/Verbot | Semantikwechsel ⇒ höhere Revision; Split ⇒ Nachfolger mit `supersedes` |
| `contract_id` | technischer, bindender Normanker | Semantikwechsel ⇒ neue Contractrevision; Duplikat im aktiven Inventar verboten |
| `verification_id` | konkret spezifizierte Verifikationspflicht am Contract | Änderung von Orakel/Verifierprofil ⇒ Profil-/Normrevision |
| `scope_id` | durch Owner genehmigter Normumfang | Änderung ⇒ neues Manifest und neuer Lock |
| `baseline_id` | ein identifizierbarer Norm-Lock | jede geänderte Hash-Payload ⇒ neues `lock_digest` |
| `change_request_id` | revisionssichere Änderungstransaktion | niemals als stillschweigende Aktualisierung des alten Contracts |

IDs sind in physischen Projekten lokal eindeutig, sie müssen **nicht** über ein globales Remote-Konto registriert werden. Parser dürfen Standardisierung der Zeichen-/Unicode-Darstellung nur nach explizitem, verifiziertem Identifier-Profil durchführen, da stille Normalisierung Kollisionen erzeugen kann. Manuelle semantische Gleichsetzungen erfolgen durch einen autorisierten Migrationseintrag.

## Autoritative Quellklassen
`NORMATIVE`: gilt innerhalb deklarierter Modalität und Scope; `INFORMATIVE`: kontextuell, nicht verpflichtend; `EXAMPLE`: lediglich illustrativ; `HISTORICAL`: nicht aktueller Normstand; `EXCLUDED`: aktiv außerhalb des Scopes. Der Source-Publisher muss bei Textblöcken mit normativen Wörtern (`MUST`, `MUST_NOT` etc.) klären, ob diese tatsächlich zum aktuellen Norminventar gehören; bloßes Durchsuchen der Dateien nach `MUST` erzeugt keine vollständige Authority. Inventarverschleierung (ausgelassene Normdatei, ungebundener Bereich) ist bei geschlossenem Inventar ein Blocker.

## Yin→Yang-Graphvertrag
Jeder aktive normative Yin-Intent muss mindestens eine gültige Yang-Contract-ID referenzieren. Eine Yang-Obligation darf mehrere Yin-Intents abdecken und umgekehrt; P03 wird später prüfen, ob die Menge gemeinsam alle Akzeptanzbedingungen abdeckt. P02 entscheidet vorläufig nur die **Referenzgültigkeit und das Vorhandensein expliziter Kanten**. Beispiel:

```
yin:urn:yy:intent:demo.session.lockout@1.0.0
   ├── yin_to_yang ──> urn:yy:contract:demo.session.lockout.threshold@1.0.0
   └── yin_to_yang ──> urn:yy:contract:demo.session.lockout.duration@1.0.0
                                  └── verified_by (P03–P08) ──> test/evidence
```

Für jede Yin→Yang-Kante sind Quelle, Revision, Relation und Ownerautorität deklariert. Eine reine textuelle Ähnlichkeit, eine ID aus einem Kommentar oder ein LLM-Vorschlag sind keine gültige Kante. Das Contract-Inventar bewahrt auch Negativpflichten. Eine Verbotsregel muss durch ein tatsächlich widerlegbares/verifizierbares Negativorakel beschrieben sein; ein leeres Feld `prohibited_outcome` bei sicherheitsrelevanter Norm löst ein Spec-Gap aus.

## Normativität und Geltung sind zwei verschiedene Achsen
Modalität entscheidet, wie stark eine Regel verpflichtet. Applicability entscheidet, **ob sie in einem bestimmten autorisierten Kontext überhaupt gilt**. Ein `MUST` kann legitimerweise `OUT_OF_SCOPE` sein, aber nur gemäß vorher festgelegtem, nachvollziehbarem Predicate und autorisiertem Kontext. Ein unentscheidbares Predicate ist nie automatisch `NOT_APPLICABLE`. `SHOULD` ist nicht automatisch hart, auch wenn das Predicate true ist; eine Projektpolicy kann das explizit ändern. `MAY` ohne Policy-Härtung bleibt optional. `MUST_NOT` ist ebenso verbindlich wie `MUST` und kann negative Testorakel erfordern.

## Invariante gegen selbstgewählte Normen
Der Conformance Checker bestimmt nicht, **welche Architektur gut wäre**. Er kontrolliert, ob die vom Projekt selbst genehmigte Architektur eingehalten wird. Wenn die Norm keinen Datenspeicher vorschreibt, darf der Checker nicht „PostgreSQL erforderlich“ behaupten. Wenn die Norm einen State-Transition-Vertrag verbindlich festschreibt, darf sie nicht durch eine geringere Abdeckung oder anders gewählte Tests ersetzt werden.

## Fehler- und Korrekturpfad
Missing Yang ⇒ `SPEC_GAP`/Owner-Review; Duplicate active ID ⇒ `SPEC_CONFLICT`; defekte vererbte Quelle ⇒ `SCHEMA_INCOMPATIBLE`; geänderte Sourcebytes ⇒ `BASELINE_DRIFT`; Owner verweigert Änderung ⇒ alter aktiver Contract bleibt gültig oder sein Scope wird separat autorisiert geändert. Ein Coding-Agent erhält keine Freigabekompetenz für den Spec-Release.
