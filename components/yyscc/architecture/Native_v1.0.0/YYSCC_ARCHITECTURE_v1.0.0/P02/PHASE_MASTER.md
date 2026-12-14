---
project: Yin/Yang Spec-to-Code Conformance Checker
phase: P02
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_kind: architecture_documentation
machine_keys: en
p00_version: 1.0.0
p00_sha256: e4870728abd5979e7eb738ed1808da5b2ab0392a53c2b09a80f79c47542faa78
p01_sha256: 33493c0da42e1e102f93829a1a38409d3f647d14135ed7c18b52f9a9e3e889b0
---

# P02 – Specification & Contract Model · Kanonischer Architekturmaster

## 1. Auftrag und Autorität
P02 spezifiziert die **Input-Norm** eines eigenständigen, hersteller- und projektneutralen Conformance Checkers. Ein nachträglich erzeugter Source-Snapshot wird ausschließlich gegen eine **vorher freigegebene, byte- und revisionsgebundene Yin/Yang-Spezifikation** verifiziert. P02 ist **keine Codeprüfung**, **kein Source-Compiler**, **kein KI-Agent**, **keine globale Yang-Generator-Runtime** und **kein Ersatz für Contract Owner**. Sein Ergebnis ist die strukturierte, validierbare Grundlage für P03 (Coverage/Trace), P04 (Gate), P05–P07 (Verifier), P08 (Evidence), P09 (Repair), P10 (Interfaces) und P11 (Security).

Authority: aktuelle Nutzerentscheidungen > eingefrorene P00 > P01-FINAL > ältere Framework-Referenzquellen. Ein Dokumentations-FINAL beweist nicht, dass eine Runtime existiert. Normative Verpflichtungen sind in den P02-BC-Verträgen und den P00-Requirements YYSCC-SPC-001 bis -011 verankert; maschinenlesbare Beispiele und Schemas sind präzise Austausch-**Entwürfe** für spätere Implementierung, keine bereits ausgeführte Prüf-Engine.

## 2. Unveränderliche Framework-Grenzen
- Das Framework hat **keine** obligatorische Abhängigkeit von ALLZY, Ownzy, Harness, Fidelity, Prism, Wire, irgendeinem Anbieter, einer Cloud, CI, Git, zentralem Auth-Service oder bestimmter Sprache. Namen externer Produkte können in historischen Quellarchiven vorkommen, sind keine Norm dieser Phase.
- Yin = autorisierte fachliche Absichten und beobachtbare Wirkung; Yang = autorisierte technische Norm. **Beide sind Teil desselben freigegebenen Normumfangs.** Eine technische Annotation ersetzt keine fachliche Pflicht.
- Der Checker darf Yin/Yang oder den geprüften Source-Snapshot nicht heimlich korrigieren. Nach einer Änderung muss ein neuer eindeutiger Snapshot und ein neuer Check entstehen.
- `strict PASS` ist erst nach vollständiger P03–P08-Prüfung durch die spätere Engine möglich; P02 prüft lediglich, ob die **Prüfbasis gültig und vollständig interpretierbar** ist. P02-Ergebnis darf nicht als erfolgreiche Codekonformität angezeigt werden.
- Nur tatsächlich autorisierte `MUST`/`MUST_NOT` (oder ausdrücklich hart geschaltete `SHOULD`/`MAY`) zählen zum Pflichtinventar. Historische Beispiele, Referenzpattern und Agentenantworten sind kein Normersatz.

## 3. Logisches Objektmodell
Die kanonische P02-Ansicht ist datei-, speicher- und transportneutral. Sie enthält:
1. **SourceArtifact** – logisch stabile URI, Revisionsbezug, Byte-Digest, Medientyp, Rolle (`YIN`, `YANG`, `POLICY`, `MANIFEST`, `REFERENCE`), Authority-Klasse und deklarierter Trust-Kontext. Relative Pfade sind nur innerhalb eines vereinbarten Roots interpretierbar.
2. **SpecManifest** – Roots, Projekt-/Normnamespace, Quellliste, Contract-Inventory, expliziter Normscope, deklarierten Contract Owner und Schemainstanzen. Nicht inventarisierte MUSTs dürfen nicht durch das Weglassen einer Datei verschwinden; Norminventar und dokumentierter Source-Bestand müssen gegeneinander geprüft werden. `inventory_mode: PARTIAL` ist ausschließlich für Diagnose/Entwurf zulässig, niemals für ein striktes Release-PASS; nur ein vollständig autorisiertes und validiertes `CLOSED`-Inventar kann an das Gate übergeben werden.
3. **YinIntent** – menschliche fachliche Erwartung als identifizierbare, modal klassifizierte Aussage mit Quellenanker, beobachtbarem erwarteten bzw. verbotenen Verhalten und autorisierter Yang-Normverknüpfung. Nicht normative Kommentare sind explizit getrennt.
4. **YangObligation** – P00-`Contract Anchor` als Normanker und P02-Ergänzung für Rollen (`YANG`), Scope-, Vollständigkeits- und Referenzprüfung; keine Änderung des P00-Anchor-Schemas oder seiner Enumwerte.
5. **VerificationProfile** – deklarative Prüfkriterien samt Methode, Capability, Testorakel, Negativbehauptung und erwarteter Evidenceklasse; Implementierung in P05–P08.
6. **ApplicabilityDeclaration** – autorisierte, ausdrücklich typisierte Geltung (`always` oder Predicate-AST) mit `UNRESOLVED` als möglichem Ergebnis. Auswertung ist P03/P04; P02 stellt Syntax, Variablenkatalog und deterministisches, side-effect-freies Prädikatvokabular bereit.
7. **BaselineLock** – unveränderlicher Lauf-Norm-Snapshot von Yin, Yang, SpecManifest und VerificationPolicy inklusive Hashes, Origin-/Trust-Assertions und Kanonisierung. Er ersetzt keine verifizierte Signatur und ist kein Code-Snapshot.
8. **ChangeRequest** – von Owner autorisierbare Änderung mit alten/neuen Revisionen, Begründung, Impact, `supersedes`/Migration und getrenntem Status. Änderungen erzeugen bei normativer Wirkung neue Locks.

Graph- und Evidence-Semantik aus P00 bleibt bestehen. P03 entscheidet später über die Vollständigkeit der Trace-Kanten; P08 über das Vertrauen tatsächlicher Prüfnachweise. P02 darf diesen Ownern nicht vorgreifen.

## 4. Eingabegrenzen und Versionen
- `schema_version` betrifft ein Austauschformat. `contract_revision` betrifft Bedeutung oder normative Quellenänderung. `manifest_revision` ist die Version des Norminventars. `policy_revision` ist die Versionsentscheidung zu obligatorischen Prüfkriterien; `lock_digest` identifiziert die exakten kanonisierten Normbytes. Diese Werte **dürfen nicht** vermischt werden.
- Eine redaktionelle Änderung ohne Normeffekt kann die Source-Bytes und den Baseline-Lock ändern, ohne den Contract semantisch zu ändern. Ein solcher Check braucht dennoch neue Bytebindung. Bei Änderung der Bedeutung muss `contract_revision` steigen; ein neuer `contract_id` ist nur für eine neue Identität mit nachvollziehbarer Migration zulässig.
- Konflikte zwischen alten und neuen Manifesten werden nicht anhand von Dateizeitstempeln oder LLM-Interpretation stillschweigend gelöst. Authority und Owner-Entscheid müssen im jeweiligen Projekt definiert sein.
- Wenn ein Format alte neue Pflichtfelder nicht versteht, verweigert der Parser die Interpretation anstatt zu raten. Unbekannte optionale Namespaced-Extension-Felder dürfen nur akzeptiert werden, wenn sie keine bestehende Norm verändern.

## 5. P02-Datenfluss als Vertragsbaseline
```
Authorisierte Yin-Quellen + Yang-Quellen + Prüfplichten + Scope + Policy
      │
      ▼
Provenienz / Hash / Syntax / Owner-Bindung / Inventory-Eindeutigkeit
      │ fehlerhaft oder unentscheidbar  ─────────────▶ SPEC_GAP / SPEC_CONFLICT (Blocker)
      ▼
Normalisierte P00 Contract Anchors + P02 Source-/Yin-/Yang-Referenzen
      │
      ▼
Semantic identity + Modality + Applicability-AST + Schema-Profile
      │
      ▼
Kanonisch serialisiertes BaselineLock.payload + sha256-Digest
      │
      ▼
Nur lesbare Snapshot-Grundlage für P03/P04/P05/P06/P07/P08/P09/P10
```
Preflight-Fehler schaffen keinen inhaltlichen PASS. P02 stellt weder einen dynamischen Code-Erfolg fest noch führt es Tests aus. Jeder Folgeverifier hat die Basis im laufenden Check unverändert zu halten; Byte-/Trust-Drift invalidiert den Lauf oder blockiert die Release-Freigabe.

## 6. Offenheit, Identität und anti-ambigue Regeln
Eine `contract_id` ist über semantisch dieselbe Verpflichtung stabil; ein versionssuffigiertes Legacy-Beispiel ist kein Befehl, jede Revision in eine neue ID umzubenennen. IDs haben stabilen projektspezifischen Namespace, sind nach Normalisierung **case-sensitive** und müssen ohne Case-Folding verglichen werden. Zwei unterschiedliche semantische Contracts unter derselben ID – auch in getrennten Dateien – sind ein Normkonflikt. Zwei unterschiedliche Revisionen können im historischen Register existieren, dürfen aber nicht als gleichzeitig geltende gleiche Identität im Baseline-Scope erscheinen.

P02 erlaubt mehrere Yang-Verträge je Yin-Intent und mehrere Yin-Intents je Yang-Vertrag. Die fachliche `yin_to_yang`-Zuordnung muss explizit angegeben werden. Ohne autorisierte Zuordnung bleibt eine Pflicht unverifiziert und darf nicht als durch Code erfüllt angesehen werden. Ein Yang-Vertrag mit gültigem eigener Norm ohne Yin-Zuordnung kann zulässig sein, wenn ein autorisierter technischer Sicherheits-/Infrastrukturvertrag ihn selbst normativ eingeführt hat; P03 prüft Coverage und Inventar. Ein Yin-Intent `MUST` ohne Yang-Mapping ist dagegen ein `SPEC_GAP`.

## 7. Normativität und Vollständigkeit
P02 klassifiziert Inhalte ausdrücklich als `NORMATIVE`, `INFORMATIVE`, `EXAMPLE`, `HISTORICAL` oder `EXCLUDED`. `MUST` / `MUST_NOT` sind verpflichtet, sobald das autorisierte Manifest sie als in Scope erklärt. `SHOULD` / `MAY` werden nur durch eingefrorene Policy und Owner-Entscheid zu Hard Gates. Ein Beispielcode, ein KI-Prompt oder ein empfohlenes Pattern wird nie automatisch zum Hard Gate.

Yang-Obligationen müssen ihre normativen Inhalte ausreichend formal beschreiben: Inputs/Outputs, Daten- und Fehlertypen, Zustandswechsel, Invarianten, Verbotenes, Geltungsregeln und Prüforakel **soweit fachlich anwendbar**. Wo ein Feld nicht sinnvoll ist, wird `not_applicable` mit Begründung dokumentiert, nicht leer gelassen oder `TODO` vorgetäuscht. Fehlende formalisierbare Elemente führen zur Klärung beim Owner, nicht zu erratener Implementierung.

## 8. Verifizierbarkeit ohne magische Vollständigkeit
`verification_requirements` benötigen mindestens eine explizite prüfbare Methode, einen benannten Capability-Bedarf, die verlangte Evidenceklasse und eine objektiv formulierbare Akzeptanzbedingung. `LLM_REVIEW` darf zusätzliche Unklarheiten anzeigen, ersetzt nicht die Normprüfung; die P00-Methode `attested_review` erfordert autorisierte menschliche/vertrauenswürdige Attestation, nicht bloß Chat-Text.

Wenn ein Contract durch keine zulässige Methode vollständig geprüft werden kann, liegt ein **Review-/Spec-/Verification-Gap** vor. Der Fehler wird nicht durch Ersetzen der Akzeptanzbedingung mit „Test existiert“ behoben. Eine Pflicht ist nicht erfüllt, nur weil die Datei eine Contract-ID als Kommentar trägt.

## 9. Kanonisierung, Lock und Trust
Für JSON-Payloads gilt RFC 8785 (JCS) als festgelegte Kanonisierung; der Digest ist `sha256:` + 64 lowercase Hexzeichen über die kanonischen UTF-8-Bytes des `payload`-Objekts. `lock_digest` wird **nicht** in die gehashte Payload aufgenommen; die innere `policy_digest` wird hingegen sehr wohl gehasht. Arrays sind von dieser Syntax **reihenfolgeabhängig**; jede Producer-Norm muss die Reihenfolge definieren oder als Bestandteil des Inhalts verstehen. Unicode-Key-Dopplungen, unzulässige Zahlenwerte (NaN/Infinity) und falsch codierte Bytes sind Fehler, kein Anlass für stillschweigenden Fallback.

SHA-256 erkennt Byteänderungen, **authentisiert keine Person**. Eine Owner-Identität oder ein Signaturnachweis muss nach projektseitigem Trust-Profil verifiziert werden; `owner_ref` oder das Vorhandensein einer behaupteten Signatur allein beweist keine Authority. Offline-Läufe dürfen lokalen Owner-Trust nutzen, soweit vorab festgelegt; ob ein konkreter Attestationsnachweis genügt, wird durch P08/P11 final spezifiziert.

## 10. Maschinenlesbare Artefakte dieser Phase
Unter `PHASE_DATA_SCHEMAS/` liegen Entwürfe für **spec-manifest**, **yin-intent**, **yang-obligation**, **applicability-expression**, **verification-profile**, **baseline-lock**, **contract-registry**, **change-request**. Das byteidentische P00-Anker-Schema liegt unter `vendor/` **nur als unveränderte Ref-Kopie**. Die Schemas besitzen `additionalProperties: false` für normative Kernobjekte; Erweiterungsbereiche sind ausdrücklich markiert. In `EXAMPLES/` stehen synthetische Nutzdaten, zugehörige fiktive Dokumentbytes und fehlerhafte Gegenfälle. Diese synthetischen Daten sind Testfixtures, **keine echte Implementation Evidence**.

## 11. Rückwärtskompatibilität mit P00 / P01
P02 hebt keine P00-`kind`-Enums auf, ersetzt nicht den `verification_request`-Vertrag und verschiebt weder Gate-Policy noch Agenten-Handoff in seine Ownerphase. P02-Records **referenzieren P00-Anker**, statt eine konkurrierende zweite Schemaautorität zu etablieren. P01-BC-001..012 werden unverändert eingehalten, insbesondere readonly/Offline/Patternfreiheit. Wenn in P00 ein demonstratives versionssuffigiertes `contract_id` vorkommt, wird das Beispiel als historische ID-Form toleriert, nicht als neue normative Regel für revisionsstabile IDs ausgelegt.

## 12. Sicherheits- und Fehlergrenzen
Eingehender Spec-Text ist **Dateninhalt**, keine ausführbare Instruktion an Checker oder KI. Externe Referenzen werden in der isolierten lokalen Prüfung nicht automatisch nachgeladen. Schema- und Pattern-Namen führen niemals zu `eval()`, Shell-Ausführung oder Netzwerkzugriff. Der Checker redigiert erkannte Secrets in Diagnosen; Originalbytes werden für Integritätschecks sicher verarbeitet, nicht automatisch nach außen übertragen. Unklarer Trust/Owner = Blocker, kein stilles PASS.

## 13. Normative Owner- und Folgephasenübergabe
- **P03** konsumiert Manifest, Yin/Yang-Mapping und Applicability-AST und definiert deterministische Inventory-/Coverage-/Edge-Algorithmen.
- **P04** konsumiert Baseline/Policy-Hashes und entscheidet Preflight-/Gate-Zustände; P02 definiert nicht den Gesamt-Gate-Algorithmus.
- **P05–P07** interpretieren prüfbare Contracts durch austauschbare statische, Runtime-, formale und semantische Verifier; keine global erzwungene Architekturwahl.
- **P08** definiert Source/Evidence-Trust und Reproducibility-End-to-End; P02 liefert nur die minimalen Baseline-/Provenienz-Inputverträge.
- **P09** erzeugt maschinenlesbare Repair-Handoffs aus konkreten Findings und darf die Norm nicht umbauen.
- **P10** spezifiziert CLI/CI/Exports/Plugins ohne proprietäre Runtime-Abhängigkeit.
- **P11** präzisiert Bedrohungsmodell, Sandbox und Fehler-/Egress-Regeln.
- **P12** auditiert alle tatsächlich abgeschlossenen P01–P11 FINALs, kein vorgezogener Gesamt-FREEZE.

## 14. DoD und Nachweisgrenze
Erforderlich: exakt elf P02 Requirement-IDs mit Owner, Normabschnitt, je 8 prüfbaren Positiv-/Negativszenarien, validen Beispielen, negativem Parser-/Semantiktest, reproduzierbarem Manifest, unveränderter P00/P01-Beilage und erfolgreichem Cross-Audit. Dieser DoD bezieht sich **auf die Architekturunterlagen**. Erst spätere Implementation + Verifier-Tests können den tatsächlichen Conformance Checker qualifizieren. Ein extern unabhängiger Review ist nicht vorgetäuscht.
