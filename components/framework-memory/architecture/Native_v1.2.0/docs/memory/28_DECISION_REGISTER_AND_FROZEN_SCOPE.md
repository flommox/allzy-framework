# 28 — Entscheidungen, festgelegte Grenzen und ausdrücklich nicht getroffene Festlegungen

## 28.1 Eingefrorene Methodenentscheidungen

| Kennung | Verbindliche fachliche Entscheidung | Belegklasse |
|---|---|---|
| FM-01 | Das Framework ist allgemeine GitHub-Methodik für KI-Softwareentwicklung | ausdrückliche Nutzeranweisung, P00 U-01 |
| FM-02 | Fünf Schritte: Genesis, Segmentation, Modularization, Yin/Yang, Execution | P00 U-06, Framework-V5 |
| FM-03 | Memory ist dokumentierter, optionaler Querschnittsbestandteil | ausdrückliche Nutzeranweisung, reissued P00 |
| FM-04 | Harness, ALLZY/Ownzy, Legacy A/B und Knowledge Base nur Referenzen | Nutzerkorrektur, P00 U-02/U-05 |
| FM-05 | Keine vorgeschriebene Runtime/Programmiersprache/Datenbank/Protokoll | P00 U-02/U-11/U-12 |
| FM-06 | Aktuelle belegte Quelle schlägt alte Memorybehauptung | Framework-Quelle, Sicherheitsprinzip |
| FM-07 | Arbeitszustand, Kandidat, bestätigt, Hypothese, Historie/Quelle unterscheiden | allgemeine Methodenregel |
| FM-08 | Langzeitpromotion braucht gültige Prüfung statt bloßes Modellvertrauen | Quellen- und Privacy-Prinzip |
| FM-09 | Private Daten/Secrets vor jeder zusätzlichen Weitergabe schützen | P00 U-03 |
| FM-10 | Keine automatische unautorisierte projektübergreifende Weitergabe | Privacy-Prinzip, nicht Verbot genehmigter Shared Memory |
| FM-11 | Host-Einbindung und tatsächliche Benutzung separat nachweisen | berichteter Gemini-Fehler, Statuswahrheit U-13 |
| FM-12 | Manuell ohne Server/MCP/Sync ist vollwertiger Standardweg | P00 U-01/U-02 |
| FM-13 | Remote/API/MCP/Sync/Export sind voneinander unabhängige Zusatzentscheidungen | P00 U-10/U-11 |
| FM-14 | Keine Ersetzung der fünf Stufen oder Implementation in Genesis | P00 U-06 |
| FM-15 | Testbelege müssen tatsächlich ausgeführt sein oder `NOT_RUN` tragen | P00 U-13 |
| FM-16 | Dokumentationsfreeze, Implementation, Hostnutzung und Public Release sind verschiedene Gates | P00 U-13 |

## 28.2 Nicht eingefrorene Technik

**Keine Entscheidung für:** `ContinuityOrchestrator`, System-B-Record-IDs, Sync-Sidecar, Python 3.9/3.10, MCP-Operationennamen, feste Ports, konkrete OAuth- oder Identity-Provider, Kryptografie-Bibliothek, Datenbank, globale oder lokale physische Speicherung, Triggernamen, Agentenloop, eine bestimmte Integration in Gemini/Claude/ChatGPT, Cloud-Provider, E2EE-Implementierung, Einwilligungs-UI oder Git-Speicherlayout.

Eine spätere Implementierung kann solche Details begründet festlegen. Sie muss dann ihre eigenen verifizierten Verträge und Tests mitbringen; dadurch entsteht keine Pflicht für **alle** Framework-Nutzer.

## 28.3 Noch offene, außerhalb des Dokumentationsfreeze liegende Punkte

- **REL-01:** tatsächliche OSI-konforme Lizenz und Rechteinhaberschaft für öffentliche Veröffentlichung.
- **REL-02:** Integration in das echte öffentliche Zielrepository, einschließlich Dokumentnavigation und Altdateien.
- **HOST-01:** tatsächliche Aktivierung in konkreten Hosts — erst bei einer hostbezogenen Implementierung/Testaufgabe.
- **TECH-01:** keine Entscheidung zum Bau optionaler MCP-, Remote-, Sync- oder Exportsoftware; deren Verträge sind eigene Projekte.

Diese Punkte ändern **nicht** die eingefrorene universelle Methodenarchitektur. Sie sind jedoch harte Sperren für entsprechende weitergehende Erfolgsbehauptungen.
