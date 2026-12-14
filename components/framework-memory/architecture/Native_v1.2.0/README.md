# ALLZY Framework — Memory (framework-neutral)

Das ALLZY Framework ist eine **universelle GitHub-basierte Arbeitsmethodik** für Softwareentwicklung mit KI: von klarer Problemdefinition über Segmentierung, kleine Arbeitseinheiten und Yin/Yang-Verträge bis zur überprüften Umsetzung. Es lehrt Vorgehensweisen, stellt Leitfäden, Prüfregeln, Beispiele und übertragbare Prompt-/Kontextvorlagen bereit. Es ist **nicht** identisch mit einer bestimmten Agentenlaufzeit und verlangt kein eigenes Backend.

## Der neue Bestandteil: Memory

Memory beschreibt, wie ein KI-gestützter Entwicklungsprozess relevante, bestätigte Informationen **über Aufgaben, Sitzungen und Übergaben hinweg** wiederfindbar halten kann, ohne die aktuelle Repository-Wahrheit zu überstimmen oder unvertraute Ausgaben als Fakten zu übernehmen.

**Memory ist optional.** Das Framework muss ohne Memory-Anbindung, ohne MCP, ohne Account, ohne Internetzugang, ohne bestimmte KI und ohne installiertes Agentenprogramm vollständig als Methode benutzbar bleiben.

Drei voneinander unabhängige Fragen werden behandelt:

1. **Welche Information soll erhalten bleiben?** Entscheidungen, offene Fragen, Quellenverweise, nachweisbare Lernerkenntnisse, begrenzter Arbeitskontext.
2. **Wie wird sie zuverlässig wiederverwendet?** Expliziter Kontextübergang, vom Host bereitgestellter Lebenszyklusmechanismus oder manuelle Übernahme. Das Aktivierungsniveau wird geprüft, nicht behauptet.
3. **Welche Kontrolle gilt?** Quellenrangfolge, Benutzerbestätigung bei dauerhaftem Wissen, Grenzen für Privates/Secrets, Löschung, Scope und Widersprüche.

Die Beispiele in `templates/`, `examples/` und `checklists/` sind kopierbar und auf beliebige Repositories übertragbar. Sie sind keine verbindlichen API-Namen, Laufzeitmodule, Datenbankschemas oder Werkzeuginstallationsanweisungen.

## Anwendbarkeit

- Ein Solo-Entwickler verwendet nur Markdown-Notizen und manuell eingefügte Übergaben.
- Ein Team nutzt sein Git-Repository, Issues und ein eigenes Ticketsystem.
- Ein Editor/Agent mit verlässlichen Lifecycle-Hooks kann erlaubte Memory-Abfragen am Sitzungsstart anstoßen.
- Eine selbstgehostete Memory-Implementierung kann optional eine API oder MCP anbieten, wenn die Sicherheits- und Autorisierungsbedingungen erfüllt sind.
- Ohne Hook-Unterstützung ist **keine automatische Aktivierung** garantiert. Das Framework erklärt die Ausweichstrategie und fordert Tests.

## Dokumentationsstruktur

`docs/memory/00–17`: Zweck, Quellen-/Rollenmodell, Capture/Recall, Aktivierung, Datenschutz, Qualität, Integration in die fünf Methodikstufen, Zugänge, Synchronisation und Audits. `templates/memory/`: vendorneutrale konkrete Texte/Layouts. `examples/`: End-to-End-Fälle. `checklists/`: Selbstkontrolle.

Das Framework setzt weder bestehende ALLZY-Projekte noch historische Systeme A/B, eine `ContinuityOrchestrator`-Fassade, proprietäre Harness-Dienste oder spezielle Repository-Verzeichnisse voraus. Der Nutzer bestimmt den Speicherort; die Pfade in Vorlagen sind **Beispiele**, keine Norm.

## Vertiefte normative Kapitel (Architecture Freeze v1.2.0)

Die Grundkapitel `00–17` bleiben erhalten. `docs/memory/18–30` präzisieren die allgemeinen Methodenverträge ohne zusätzliche Pflichtsoftware:

| Kapitel | Thema |
|---|---|
| [18](docs/memory/18_NORMATIVE_ARCHITECTURE_AND_BOUNDARIES.md) | Verbindliche Methodenarchitektur und Status der Anforderungen |
| [19](docs/memory/19_PROVENANCE_RECALL_AND_CONTEXT_SELECTION.md) | Quellen-, Fakt-, Recall- und Kontextregeln |
| [20](docs/memory/20_ACTIVATION_LIFECYCLE_AND_HOST_ADAPTERS.md) | Aktivierung mit getrennten Bereitstellungs- und Nutzungsstatus |
| [21](docs/memory/21_CAPTURE_REVIEW_RETENTION_LIFECYCLE.md) | Kandidaten, Confirmation, Staleness, Löschung |
| [22](docs/memory/22_SECURITY_SCOPE_EGRESS_AND_THREAT_MODEL.md) | Threat Model, Privacy, Egress und Rechtegrenzen |
| [23](docs/memory/23_YIN_YANG_MEMORY_CONTRACT_PATTERN.md) | Yin/Yang als konkrete, testbare Methode |
| [24](docs/memory/24_PROFILES_DECISION_TREE_AND_ADOPTION.md) | Nullabhängigkeits- und optionale Integrationsprofile |
| [25](docs/memory/25_END_TO_END_FIVE_STAGE_WALKTHROUGH.md) | Durchgängiger synthetischer Fünf-Stufen-Fall |
| [26](docs/memory/26_VERIFICATION_PROTOCOLS_AND_NEGATIVE_TESTS.md) | Ausgearbeitete positive/negative Testprotokolle MEM-T01..35 |
| [27](docs/memory/27_MAINTENANCE_GOVERNANCE_AND_CHANGE_CONTROL.md) | Governance, Revisionsregeln |
| [28](docs/memory/28_DECISION_REGISTER_AND_FROZEN_SCOPE.md) | Festgelegte Methode vs. nicht entschiedene Technik |
| [29](docs/memory/29_EVIDENCE_PROFILES_AND_TEST_STATUS.md) | Nachweisstufen, Oracle und Statuswahrheit |
| [30](docs/memory/30_RELEASE_INTEGRATION_AND_CHECKLIST.md) | Optionales GitHub-Release, Lizenz-/Rechtegates |
| [31](docs/memory/31_REQUIREMENTS_AND_ACCEPTANCE.md) | 35 normative FWM-Anforderungen, Dokumentbelege und Prüfprotokolle |

Der [dokumentarische Architecture Freeze](ARCHITECTURE_FREEZE.md) gilt **nur** für diese Methodik. Eine gültige Open-Source-Lizenz für ein tatsächliches öffentliches Repository ist weiterhin erforderlich.

**Wichtig:** Das Framework schließt ausdrücklich autorisierte, freiwillige Shared-Memory-Projekte **nicht** aus. Verboten ist der *unbeabsichtigte bzw. unautorisierte* Scope-Übergang, nicht jede projektübergreifende Verwendung. Die Methode folgt keinen historischen lokalen Speicherpfad-Konventionen.

