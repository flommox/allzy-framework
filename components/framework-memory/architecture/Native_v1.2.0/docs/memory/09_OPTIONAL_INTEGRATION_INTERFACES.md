# 09 — Optionale Integrationswege (keine Framework-Pflichten)

Das Framework definiert **Verhalten und Sicherheitsgrenzen**, keinen universellen Memory-Prozess, Dienstnamen, Host, TCP-Port, Datenbanktyp oder SDK.

| Integrationsweg | Wann sinnvoll? | Zu prüfen |
|---|---|---|
| Markdown/Issue-Handoff | überall, niedrigster Einstieg | Scope, Quellen, manuelle Auswahl, keine Secrets |
| Host-native Speicherung | wenn Host belegbare Funktionen bietet | tatsächliche Aktivierung, Export, Revocation, Bindung an Projekt |
| CLI oder lokale API | Entwickler wollen skriptbaren Recall | Pfadkonfinement, sichere Argumente, Outputkontrolle |
| Host-Lifecycle-/Policy-Integration | automatischer Recall benötigt | tatsächliche Hook-Unterstützung, Wiederholung, Sicherheit, Regressionsnachweis |
| MCP | kompatibler Host + explizite Integration | aktuelle Protokollversion, Operation/Auth, Egress, Host-Interop |
| Self-hosted Remote | Geräteübergreifender Zugriff erforderlich | gesicherte AuthN/AuthZ, Scope, Consent, Transport, Abschaltung |
| Sync/Backup | freiwillige Portabilität erforderlich | Konflikte, Löschfortpflanzung, Verschlüsselung, Restore-Preview |

## Gemeinsamer semantischer Mindestvertrag

Eine Integration **kann** Fähigkeiten anbieten wie `capabilities`, `retrieve_relevant_context`, `read_source_excerpt`, `propose_memory_candidate`, `review_candidate`, `handoff_export`, `delete_or_revoke`. Diese Bezeichner sind **Beispiele**, keine festgeschriebenen MCP-Toolnamen oder vorhandene APIs. Der tatsächliche Anbieter definiert Versionen und Testverträge. Eine Implementation darf z. B. ausschließlich `retrieve_relevant_context` anbieten.

Die **Sicherheitsregel** liegt vor dem Transport: Ein externer Client bekommt nicht dieselben Daten wie der lokale Besitzer, nur weil beide denselben RPC-Namen aufrufen. Rechte, Datenklasse, Empfänger und Scope werden vor jedem Egress überprüft. Direkter Zugriff auf rohe Getter oder Search-APIs ohne Policycheck ist für externe Clients unzulässig.

## Versions- und Hostrealität

MCP, ACP und hostnative Integrationspunkte sind unterschiedliche Dinge. Es ist nicht nachgewiesen, dass jeder Host dieselben Funktionen anbietet. Bei einer echten Implementation sind aktuelle Spezifikation, nachweisbare Clienttests und Fehlerpfade zu prüfen. Eine alte Beispielversion wird nicht als universeller Standard eingefroren.

## Migration

Historische System-A/System-B-Tools können als **optionales Legacy-Beispiel** analysiert werden. Weder ihre Python-Fassade noch ihre Record-IDs, Dateiformate oder Ordner sind verbindliche Schnittstellen des universellen Frameworks.
