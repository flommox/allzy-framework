---
phase: P08
title: Evidence Integrity & Reproducibility
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_kind: architecture_documentation
owner_scope: evidence qualification, provenance, trust, anti-tamper, reproducibility, offline audit
---
# P08 – Normativer Architekturmaster

## Zweck und zeitliche Einordnung
P08 ist die qualifizierende Evidenzschicht **nach** der Erstellung von Code und Testkandidaten und **vor** der in P04 autorisierten finalen Conformance-Gate-Entscheidung. P08 ist kein Codegenerator, keine Testengine, kein Spezifikationsautor und kein Release-Orchestrator. P08 prüft, ob die vom Analyzer (P05), Runtime-Runner (P06), formalen Verifier oder Cross-Contract-Prüfer (P07) vorgeschlagenen Beweise die gefrorene Yin/Yang-Baseline, das obligatorische Testinventar, vertrauenswürdige Aussteller, den relevanten Zeitraum und die gegenwärtige Policy erfüllen. Nur P04 darf aus diesen qualifizierten Belegen das Release-Gesamtergebnis `PASS` oder `BLOCKED` bilden.

Die gesamte Architektur ist als öffentlich wiederverwendbare, lokal nutzbare Framework-Komponente ohne Abhängigkeit auf einen Produktanbieter spezifiziert. Keine Cloud, kein Konto, keine zentrale PKI, kein einzelnes Runner-Produkt, keine KI und keine spezielle Sprache ist erforderlich. Wenn ein Projekt die für seine Pflichtprüfung nötige Trust-Capability nicht bereitstellt, erhält es **nicht** stillschweigend ein schwächeres PASS, sondern einen klaren, blockierenden Zustand.

## Normative Anforderungen und Owner
P00 `registries/requirements.json` ist das unveränderliche Source-of-Truth für **10 MUST-Requirements YYSCC-EVD-001 bis YYSCC-EVD-010**. Sie haben exakt eine P08-Verantwortlichkeit. P08 darf die Bedeutung von P02-Contract-IDs, P03-Coverage, P04-Gates, P05-Static-Result, P06-Testorakeln und P07-Konfliktregeln weder überschreiben noch in die eigene Komponente verschieben.

### Verfahrensschritte – logischer Prozess
1. **Intake:** Kandidatendatensätze aus P05/P06/P07/externen Adaptern lesen; vollständig parsen, Sicherheitslimits und deklarierte Schema-Version prüfen. Kein eingefügtes Datenfeld darf als neue Weisung gelten.
2. **Frozen Binding:** `run_id`, `scope_id`, `spec_digest`, `code_digest`, `policy_digest`, `tool_digest`, `environment_digest`, `test_inventory_digest`, `required_contract_inventory_digest` und die atomare `lock_digest` vergleichen. Cross-Run-, Stale- oder Mischbelege zurückweisen.
3. **Artifact Integrity:** Originalbytes im autorisierten Storage lesen, Hash selbst berechnen, MIME/Format sicher erkennen, manifeste Größe vergleichen. Fehlende Bytes oder geschützte Inhalte sind `UNKNOWN`/`REJECTED`, keine Validierung durch bloßes Vertrauen in das Manifest.
4. **Issuer Authentication:** Attestation-Statement auf genau den geprüften Subjektdigest binden. Signatur bzw. autorisierte lokale Trusted-Collector-Verbindung tatsächlich prüfen, dann Schlüsselgültigkeit, Rollenbindung, Key-Usage, Trust Root, Widerruf und Signaturverfahren gemäß Policy prüfen.
5. **Test/Proof Inventory:** Pflichtprüfungen aus P02/P03 gegen gesiegelte, vom Contract Owner genehmigte Definitionen und Orakel auflösen. Entfernte Testfälle, veränderte Assertions, nicht ausgeführte Methoden und Geltungsmanipulationen bleiben Pflichtlücken.
6. **Freshness/Revocation:** Evidence nur für autorisierten Zeitpunkt oder signiertes Trust-Snapshot-Fenster qualifizieren. Eine spätere Widerrufsinformation kann vormals qualifizierte Evidenz invalidieren; sie darf nicht als zeitloses PASS fortgeschrieben werden.
7. **Reproduction:** Bounded Replay-Protokoll einschließlich Inputs, Tools, Locks, optionalen Seeds, Clock, I/O, Isolationsprofil und dokumentierten Unbestimmtheiten; sensible Daten nur referenzieren. Ein nicht mögliches Replay wird als Limitierung belegt, nicht erfunden.
8. **Qualification:** Für jeden Kandidaten `QUALIFIED`, `REJECTED` oder `UNKNOWN` mit Reason Codes, Assurance Class, Trust Policy und geprüften Artefaktrefs ausgeben. Ein inhaltlicher `FAIL` kann als **vertrauenswürdig nachgewiesener FAIL** qualifiziert werden; `QUALIFIED` ist nicht synonym mit `PASS`.
9. **Ledger & Detached Audit:** Ereignisse geordnet und tamper-evident aufzeichnen; eigenständig lesbaren Report mit Verweisen und erforderlichen Trust-Materialien exportierbar machen. Offline-Validierung gilt nur für ein explizites Zeitfenster und die verfügbare Widerrufsevidenz.
10. **P04 Handoff:** Zustandsbehaftete Prüfung liefert an P04 nur Ergebnis- und Qualifikationsobjekte, niemals einen künstlichen finalen PASS. Bei unvollständiger Beweiskette Pflichtkriterium nicht als `VERIFIED_PASS` zählen.

## Wesentliche technische Unterscheidungen
- **Integrität ≠ Authentizität ≠ Ausführer-Vertrauen ≠ methodischer Beweis ≠ Release-Freigabe.** Ein `SHA-256`-Treffer sichert nur angeforderte Bytes gegen die referenzierte Prüfsumme; Angreifer können sowohl Daten als auch selbst vergebene Checksummen neu berechnen. Eine gültige Signatur bindet an einen Schlüssel, nicht an einen vertrauenswürdigen Aussteller. Eine Trusted-Root-Entscheidung ist host-/projektpolitisch, niemals global vom Framework-Autor festgeschrieben.
- **Kandidat ≠ qualifiziert:** Ein Test mit Exitcode 0 und grünem Runner-Report bleibt ein Testkandidat, bis autorisierte Definition, Oracle, Host-Beobachtung und Trust nachgewiesen sind. Ein Analyzer-Fund ist nicht automatisch ein mathematischer Beweis. P07-KI-Advisory bleibt niemals alleiniger formal qualifizierter Nachweis.
- **100-%-Scope bleibt P03/P04:** P08 reduziert weder die Required-Contract-Menge noch autorisiert es `NOT_APPLICABLE`. P03 deckt Geltung/Coverage ab; P04 übernimmt ausschließlich qualifizierte Nachweise. Bei `UNKNOWN` und `NOT_RUN` gilt Fail-Closed.
- **Reproducible ≠ deterministic:** Ausgeführte Tests können von Race, Clock, RNG oder externer Umgebung abhängig sein. Das Protokoll muss Bedingungen und Grenzen offenlegen. Hashgleiche Artefakte sind nicht automatisch ein erneut ausgeführtes Runtime-Ergebnis.
- **Tamper-evident ≠ tamper-proof:** Hash-Ketten ohne unabhängig verifizierten Checkpoint können vollständig umgeschrieben werden. Bei möglicher externen Manipulation verlangt das gewählte Assurance-Profil signierte/extern verankerte Checkpoints oder entsprechende Host-Sicherheitsgarantien.
- **Offline-Validierung ≠ aktueller Revocation-Status:** Ein korrekt signierter lokaler Snapshot kann nur einen attestierten Zustand zu einem definierten Zeitpunkt belegen. Ein späterer Widerruf bleibt ohne Aktualisierung unerkannt; ein überalterter Snapshot wird `UNKNOWN` statt `VERIFIED`.

## Vertragspalette
Die elf P08-Schemafamilien liegen unter `PHASE_DATA_SCHEMAS/`: `evidence-record`, `trust-policy`, `attestation-verification`, `test-inventory-seal`, `freshness-revocation-snapshot`, `evidence-qualification`, `reproducibility-bundle`, `run-event`, `run-history`, `detached-audit-package`, `evidence-batch`. JSON Schema 2020-12 prüft die lokalen Formen; `AUDIT/validate_p08.py` führt ausschließlich **synthetische semantische Konsistenztests** aus und simuliert keine kryptografischen Primitive.

## Native Verträge und Legacy-Kompatibilität
P00 `evidence-manifest` und `verification-report` werden nicht ersetzt. P08 liefert ergänzende, versionierte Qualifikationsobjekte. P00-`evidence[].trust_status=verified` darf nur durch den P08-Status `QUALIFIED` bei gültigem Trustprofil und nachweisbarer Zuordnung zur gleichen Evidence-ID interpretiert werden. Bei `REJECTED` oder `UNKNOWN` gilt das alte Feld nicht als Freigabe. Die P00-Felder `method`, `verification_id`, `artifact_digest`, `issuer`, `observed_at` bleiben erhalten und werden über explizite Adapterzuordnungen konsistent zu P08 erweitert.

## Phasenreferenzen
P00 als direkte Baseline; P01/P02 transitiv; P03/P04/P05/P06/P07 direkte harte Architekturvoraussetzungen. Die tatsächlich verwendeten byteidentischen FINAL-ZIPs mit ihren Hashes stehen in `PHASE_DEPENDENCIES.json` und liegen im Paket. P09: Findings/Handoffs; P10: Export/CLI/CI; P11: Threat- und Runtime-Hardening; P12: übergreifender Final-Audit.

## Nichtziele / nicht behauptete Ergebnisse
Keine produktive Kryptografie-Implementierung, kein tatsächlicher Key- oder Trust-Server, keine realen Signaturen, keine Sandboxausführung, kein Nachweis realer Sprachadapter, kein produktiver Conformance-PASS und kein abgeschlossener unabhängiger Security Audit. Alle Beispielbelege sind ausdrücklich synthetisch. Der Dokumentations-Cross-Audit validiert Architekturmodelle und Referenzen, nicht reale Drittanbieter-Trust-Roots.
