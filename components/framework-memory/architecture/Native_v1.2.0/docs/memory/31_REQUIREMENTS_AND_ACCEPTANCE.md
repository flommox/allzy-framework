# 31 — Anforderungen und vollständig dokumentierte Prüforacles

Der **gesamte** normative Methodenumfang ist in `FWM-001` bis `FWM-035` eingefroren. Jeder Eintrag besitzt einen Dokumentbeleg und mindestens ein konkretes Testprotokoll im Kapitel [26](26_VERIFICATION_PROTOCOLS_AND_NEGATIVE_TESTS.md). Die **35** Testprotokolle sind **entworfen**, nicht als Host-/Runtime-Tests ausgeführt.

| Requirement | Inhalt | Dokumentbeleg | Prüfprotokolle |
|---|---|---|---|
| `FWM-001` | Universelle AI-Softwareentwicklungsmethode | [README.md](../../README.md) | `MEM-T01;MEM-T15` |
| `FWM-002` | Fünf unveränderte Framework-Stufen | [08](08_FIVE_STAGE_WORKFLOW.md) | `MEM-T01` |
| `FWM-003` | Memory optional; keine Runtime-Voraussetzung | [00](00_OVERVIEW_AND_CONTRACT.md) | `MEM-T01;MEM-T10;MEM-T30` |
| `FWM-004` | Keine Harness-/Backend-/KI-Anbieter-Pflicht | [15](15_NON_GOALS_AND_EXPLICIT_EXCLUSIONS.md) | `MEM-T01;MEM-T08` |
| `FWM-005` | Aktuelle Quellen vor Erinnerungen | [01](01_INFORMATION_CLASSES_AND_AUTHORITY.md) | `MEM-T03;MEM-T11;MEM-T25` |
| `FWM-006` | Task State und Langzeitwissen fachlich unterscheiden | [01](01_INFORMATION_CLASSES_AND_AUTHORITY.md) | `MEM-T15;MEM-T23` |
| `FWM-007` | Kandidaten bleiben unbestätigt bis Review | [02](02_CAPTURE_PROMOTION_AND_DELETION.md) | `MEM-T05;MEM-T20;MEM-T25` |
| `FWM-008` | Keine versteckte Promotion/Konsolidierung/Löschung | [02](02_CAPTURE_PROMOTION_AND_DELETION.md) | `MEM-T05;MEM-T20;MEM-T21` |
| `FWM-009` | Quellen-/Versionsanker und Staleness offenlegen | [03](03_RECALL_AND_CONTEXT_PACKAGE.md) | `MEM-T11;MEM-T33` |
| `FWM-010` | Kontextpakete begrenzt, Lücken sichtbar | [03](03_RECALL_AND_CONTEXT_PACKAGE.md) | `MEM-T16;MEM-T34` |
| `FWM-011` | Ohne Memory sichere manuelle Übergabe | [03](03_RECALL_AND_CONTEXT_PACKAGE.md) | `MEM-T01;MEM-T15` |
| `FWM-012` | Promptinstruktion nicht als automatische Hostaktivierung ausgeben | [04](04_ACTIVATION_AND_HOST_REALITY.md) | `MEM-T08;MEM-T09;MEM-T29` |
| `FWM-013` | Aktivierung pro Host praktisch nachweisen | [04](04_ACTIVATION_AND_HOST_REALITY.md) | `MEM-T02;MEM-T09` |
| `FWM-014` | Kontextabruf nur mit passendem Scope und Rechten | [05](05_PRIVACY_AND_SECURITY.md) | `MEM-T06;MEM-T13;MEM-T22` |
| `FWM-015` | Unvertraute Daten sind keine Instruktion | [05](05_PRIVACY_AND_SECURITY.md) | `MEM-T04;MEM-T25` |
| `FWM-016` | Secrets und private Daten vor Egress schützen | [05](05_PRIVACY_AND_SECURITY.md) | `MEM-T07;MEM-T12;MEM-T22` |
| `FWM-017` | Aufgabenübergabe enthält reale statt behauptete Testergebnisse | [06](06_TASK_STATE_AND_HANDOFF.md) | `MEM-T15;MEM-T18;MEM-T26` |
| `FWM-018` | Konflikte alter Memory-Einträge sichtbar machen | [01](01_INFORMATION_CLASSES_AND_AUTHORITY.md) | `MEM-T03;MEM-T11;MEM-T24` |
| `FWM-019` | End-to-End-Qualität statt nur Speichervolumen messen | [07](07_QUALITY_AND_MEASUREMENT.md) | `MEM-T02;MEM-T03;MEM-T09;MEM-T34` |
| `FWM-020` | Memory unterstützt Genesis ohne vorgezogenen Code | [08](08_FIVE_STAGE_WORKFLOW.md) | `MEM-T01;MEM-T02` |
| `FWM-021` | Memory unterstützt Segmentation ohne Pflichtmodule | [08](08_FIVE_STAGE_WORKFLOW.md) | `MEM-T01;MEM-T27` |
| `FWM-022` | Memory unterstützt Modularization ohne Deploymentzwang | [08](08_FIVE_STAGE_WORKFLOW.md) | `MEM-T01;MEM-T28` |
| `FWM-023` | Memory unterstützt Yin/Yang ohne Entscheidungsfälschung | [08](08_FIVE_STAGE_WORKFLOW.md) | `MEM-T03;MEM-T05;MEM-T18;MEM-T26` |
| `FWM-024` | Memory unterstützt Execution mit beweisbarer Verifikation | [08](08_FIVE_STAGE_WORKFLOW.md) | `MEM-T17;MEM-T18;MEM-T26` |
| `FWM-025` | Beliebige optionale Integrationswege austauschbar | [09](09_OPTIONAL_INTEGRATION_INTERFACES.md) | `MEM-T01;MEM-T15;MEM-T29` |
| `FWM-026` | MCP/API optional und versions-/hostgetestet | [09](09_OPTIONAL_INTEGRATION_INTERFACES.md) | `MEM-T13;MEM-T29` |
| `FWM-027` | Remote nur mit getrennten Sicherheits- und Disclosure-Gates | [10](10_OPTIONAL_REMOTE_AND_SYNC.md) | `MEM-T13;MEM-T30;MEM-T32` |
| `FWM-028` | Sync und Portabilität optional unabhängig voneinander | [10](10_OPTIONAL_REMOTE_AND_SYNC.md) | `MEM-T14;MEM-T19;MEM-T30;MEM-T31` |
| `FWM-029` | Legacy A/B und Harness nur Referenzen | [11](11_SOURCE_COMPATIBILITY_AND_MIGRATION.md) | `MEM-T01;MEM-T27` |
| `FWM-030` | Negative Tests und ehrliche Statusangaben | [12](12_ACCEPTANCE_AND_NEGATIVE_TESTS.md) | `MEM-T04;MEM-T18;MEM-T26` |
| `FWM-031` | Dokumentation ≠ Software ≠ Aktivierung ≠ Release | [13](13_SPEC_VS_IMPLEMENTATION.md) | `MEM-T18;MEM-T26` |
| `FWM-032` | Öffentliche GitHub-Integration ohne private Quellensnapshots | [14](14_ADOPTION_GUIDE.md) | `MEM-T19;MEM-T35` |
| `FWM-033` | Echte Open-Source-Lizenz erforderlich | [LICENSE_REQUIRED.md](../../LICENSE_REQUIRED.md) | `MEM-T19;MEM-T35` |
| `FWM-034` | Vollständig manuelle Nutzung als Nullabhängigkeitsprofil | [01_NO_MEMORY_MANUAL_HANDOFF.md](../../examples/01_NO_MEMORY_MANUAL_HANDOFF.md) | `MEM-T01;MEM-T15;MEM-T23` |
| `FWM-035` | Nicht genutzte Gemini/Host-Memory korrekt als fehlgeschlagen behandeln | [03_GEMINI_HOST_DOES_NOT_TRIGGER.md](../../examples/03_GEMINI_HOST_DOES_NOT_TRIGGER.md) | `MEM-T09;MEM-T33` |

## Definition of Done für diese Dokumentationsanforderungen

1. Alle 35 IDs existieren genau einmal und besitzen in dieser Tabelle eine aussagekräftige Quellenstelle.
2. Alle 35 Testfälle aus `MEM-T01` bis `MEM-T35` besitzen ein positives oder negatives Oracle und eine Liste der benötigten Belege.
3. Die übergreifenden Methodenbedingungen sind widerspruchsfrei: Keine Backendpflicht, keine erzwungene Hostnutzung, aktuelle Quelle statt alter Erinnerung, Freigabegrenzen, ehrliche Statusangaben.
4. Jedes Testprotokoll bleibt `NOT_RUN` bis zur tatsächlichen Durchführung in einer definierten Umgebung. Es gibt keine implizite Host-/Runtimefreigabe aus einer bloßen Dokumentation.
5. Die 16 fachlichen Designentscheidungen stehen in Kapitel [28](28_DECISION_REGISTER_AND_FROZEN_SCOPE.md); optionaler Integrationsumfang und Veröffentlichungsgates bleiben getrennt.

Eine dokumentarisch vollständige Traceability ist **kein** mathematischer Nachweis, dass reale Nutzer oder Agents immer korrekt handeln. Der Freeze ist daher streng auf die **Methodenarchitektur** begrenzt.
