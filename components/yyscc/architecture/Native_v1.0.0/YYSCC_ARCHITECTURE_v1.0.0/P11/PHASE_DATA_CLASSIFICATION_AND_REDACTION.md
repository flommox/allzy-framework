---
phase: P11
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: normative_architecture_documentation
contract_id: P11-SEC-003
requirement_id: YYSCC-SEC-003
---

# P11-SEC-003 – Secrets, PII & Redaction

**Owner:** P11 / `SECURITY` · **Normative Quelle:** P00 `YYSCC-SEC-003` · **Status:** Architektur spezifiziert, nicht produktiv implementiert.

## Klassifikation
`PUBLIC`, `PROJECT_INTERNAL`, `CONFIDENTIAL`, `SECRET_REF_ONLY` sind die P08-übernommenen Klassen; tatsächliche Credentials, Private Keys und unmaskierte Tokens sind **nicht** als frei exportierbare Datenklasse zulässig. Pseudonymisierung und Hashing genügen bei geringer Entropie nicht automatisch. Dateien, Pfade, Codezeilen, Stacktraces und Testfixtures können personenbezogen oder geheim sein, auch wenn ihre JSON-Schlüssel harmlos aussehen.

## Verarbeitungs- und Redaction-Pfad
1. Vor Ausgabe, Speicherung, Weitergabe an optionalen KI-Provider, Repair-Handoff oder Export wird der Zielkanal aus `purpose`, `recipient_domain`, `allowed_classes`, `retention_policy` und `consent` bestimmt.
2. Provenienz und Klassifikation müssen für alle Felder und eingebetteten Attachments vorliegen. Bei unklaren Feldern `CONFIDENTIAL`-Default; mutmaßliche Secrets werden bis zur Review-Entscheidung zurückgehalten.
3. Redaction ist kontextbewusst (JSON-String, Markdown, HTML, URL, SARIF, XML, CLI stderr). Ersetzter Inhalt erzeugt eine **neue Bytefolge und einen neuen Digest**; die ursprüngliche P08-Evidence bleibt geschützt, niemals durch eine veränderte Kopie als identisch behauptet.
4. Der Audit-Record nennt `source_ref`, `target_ref`, `source_digest`, `rendered_digest`, `policy_digest`, redigierte Klassen, den blockierten oder freigegebenen Kanal und einen minimalen Zähler. Es werden keine Rohgeheimnisse protokolliert.
5. Die Vertraulichkeitsprüfung umfasst komprimierte und verschachtelte Artefakte, Markdown/HTML/JSON-Kopien, Tempfiles, Crash Dumps, Fehlertexte, Reports und Testlogs. Scanner-Nichterkennung darf nicht als Garantiezertifikat interpretiert werden.

## Fail-closed und Incident
Bei bestätigtem Secret-Leak wird der betroffene Export/Transport blockiert, das Material gesichert/isoliert, eine bereinigte Kopie abgeleitet und notwendige Credential-Rotation an zuständige Betreiber gemeldet. Der Checker rotiert nicht eigenmächtig Keys. Erlaubte Findings bleiben in internem Evidence Store zugreifbar, sofern Owner-/Retention-Policy dies gestatten. Logs und Handoffs müssen sensible Rohdaten minimieren, ohne Findings oder Gate-Blocker zu verheimlichen.

## Tests
Token in HTML/Markdown/JUnit/SARIF, ein Secret in einer URL, Path mit User-Namen, codierte Tokenfragmente und nicht autorisierter Remote-AI-Transfer dürfen keine Freigabe erhalten. Ein klassifizierter, redigierter Export mit neuem Digest darf als `SAFE_FOR_TARGET` gelten, **nicht** automatisch als gültige P08-Evidenz.


## Owner-/Gate-Grenze
Das Dokument normiert ausschließlich die P11-Betriebs- und Sicherheitsgrenze. P02/P03 definieren Baseline/Abdeckung, P04 entscheidet das Release-Gate, P05/P06 liefern Prüfkandidaten, P07 KI-Advisories, P08 qualifiziert Evidenz, P09 übergibt Reparaturen, P10 stellt Exporte und Integrationsports bereit. Keine P11-Kontrolle darf eine positive Release-Entscheidung allein erzeugen. Unbekannte Hostfähigkeiten bleiben blockierende Unsicherheit.
