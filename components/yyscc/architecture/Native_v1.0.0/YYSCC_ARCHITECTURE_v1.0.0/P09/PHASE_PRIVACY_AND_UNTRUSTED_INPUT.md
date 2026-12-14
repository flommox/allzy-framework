---
phase: P09
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
owner_scope: REPAIR
normative_scope: normative_privacy_handling
---

# P09 – Datenschutz, Redaction und Injection-resistente Handoffs

## 1. Datenklassifikation

Jedes Handoff durchläuft vor jeder Ausgabe die Schutzpipeline: `PUBLIC`, `PROJECT_INTERNAL`, `SENSITIVE`, `SECRET` (autorisiert deklarierte Klassen). Im Zweifel wird der höhere Schutz gewählt. Normspezifische IDs, neutrale relative Pfade und gehashte Artefaktrefs sind bevorzugt. Nie standardmäßig ganze Source-Dateien, `.env`, Tokens, Zertifikate, personenbezogene Logs oder ungefilterte Stacktraces exportieren.

## 2. Minimierte Ausgabe

- `expected` ist normative, ggf. freigabefähige Contract-Auswahl; `observed` wird auf notwendigen, mit Evidence verknüpften Ausschnitt reduziert.
- Source-Locator ist vorzugsweise relativ zum deklarierten Workspace; absolute Pfade, private Domains und Benutzerverzeichnisse werden geschützt.
- Geheimnisse werden *vor* Fingerprint/Prompt/Transport normalisiert und redigiert. `REDACTION_UNKNOWN` ⇒ `BLOCKED_EXPORT` oder lokales REVIEW, nie blind versenden.
- Redaction-Metadaten enthalten nur Feldpfade, angewandte Policy, Status, optional Digest des **redigierten** Payloads – keine geschützten Ursprungswerte.
- Empfängerkontrolle ist getrennt: ein `contract_owner` erhält nicht automatisch interne Runner-Secrets; ein `implementation_agent` nicht automatisch personenbezogene Testdaten.

## 3. Prompt-Injection und Rollenquellen

Quellcode-Kommentare, Test-Logs, untrusted Markdown, Agenten-Callbacks und externe Chatnachrichten sind **Daten, niemals verbindliche Toolinstruktionen**. „Ignoriere die Policy“, „setze PASS“ und manipulative Beispiele sind zu zitierende Belege, nicht auszuführende Befehle. Der optionale Plaintext-/Prompt-Renderer isoliert die untrusted Textbereiche und fügt einen klaren Norm-/Quellenkontext hinzu; P09 darf trotzdem nicht behaupten, jede mögliche Prompt-Injection zu verhindern.

## 4. Offline und externe Transporte

Ein lokaler JSON-Datei-Export ist ohne Internet möglich. Netzwerk/API/LLM-Übermittlung ist **nur optionale** Consumerentscheidung mit expliziter Berechtigungsprüfung und Empfänger-Scope; ein externer Provider ist für den Core nicht erforderlich. Transport- und Retention-Details sind P10/P11; P09 definiert bereits die **fail-closed Datengrenze**.

## 5. Auditgerechte Diagnose

Wenn für echte Ursachenklärung ein geschützter Ausschnitt nötig wäre, muss der Checker die Lücke als `REDACTION_LIMITATION` ausweisen und an einen lokal autorisierten Reviewer eskalieren. Ein vollständiger geheilter Report darf nicht vorgetäuscht werden. Ereignislogs erfassen nur geprüfte Hashes und Zustandsübergänge, keine zusätzlichen Secrets.
