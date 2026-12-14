# 29 — Nachweise, Profile, Teststatus und zulässige Qualitätsaussagen

## 29.1 Was ein Beleg beweist

| Evidenz | Beweist | Beweist NICHT |
|---|---|---|
| Quellenhash/ZIP-CRC | genau diese Bytes sind unverändert und lesbar | Inhalt ist wahr, vollständig oder rechtlich freigegeben |
| Dokument-Trace-Matrix | eine Anforderung hat eine konkrete beschriebene Quelle und einen Akzeptanzfall | eine Runtime erfüllt die Anforderung |
| Beispielfall mit synthetischen Daten | die Methode ist als Ablauf beschreibbar | ein Agent hat ihn in der Realität durchgeführt |
| Statischer Dokumentationsvalidator | benannte Dateien/IDs/Referenzen sind vorhanden und strukturell konsistent | Hosttrigger, Datenschutz oder E2EE funktionieren |
| Lokaler Testlog mit Exit-Code | der benannte Test lief für konkrete Version/Umgebung | alle Sicherheitsfälle sind abgedeckt |
| End-to-End-Hosttrace | benannter Host nutzte im Test erlaubten Kontext | jeder Host/Agent wird künftig immer zugreifen |
| Lizenzdatei und Rechtefreigabe | öffentliche Nutzung kann nach Lizenzbedingungen beurteilt werden | Inhalte Dritter sind automatisch mitlizenziert |

## 29.2 Akzeptanzprofile

- **D0: Dokumentation:** 5/5 Stufen, 35 FWM-Anforderungen, 35 MEM-Testprotokolle, Scope-/Privacy- und Quellenregeln, neutrale Beispiele, konsistente Cross-Referenzen, Public-Paket ohne private Baselines.
- **M1: Manuell:** tatsächlich ausgeführter Handoff-Test inklusive neuem Agenten oder menschlichem Leser und korrekter Quellenentscheidung.
- **H1: Host:** dokumentierte Hostversion, Integration, berechtigter Trigger, korrekte tatsächliche Nutzung plus Negativtest.
- **C1/L1/R1/S1: Optionale Software:** eigene Runtime-, Sicherheits-, Kompatibilitäts- und Wiederherstellungstests, nur bei konkreter Implementierung.
- **R0: Public Release:** rechtlich zulässiges Repository samt gewählter und korrekter Lizenz, Attributionshinweisen und tatsächlichen Dateien.

Der Architecture Freeze kann ausschließlich **D0** bestätigen. Er führt keine stillschweigende Freigabe von M1/H1/R0 oder den optionalen Softwareprofilen herbei.

## 29.3 Statusvokabular

`DOCUMENTED` = Text-/Testprotokoll vorhanden. `DESIGNED_NOT_EXECUTED` = prüfbarer Testfall formuliert, nicht ausgeführt. `VERIFIED_DOCUMENTARY` = unabhängige, reproduzierbare Text-/Hash-Prüfung erfolgreich. `NOT_RUN` = keine Ausführung. `NOT_VERIFIED` = Beweislage unbekannt. `BLOCKED` = notwendige Vorbedingung fehlt. `PASS` = konkret benannter durchgeführter Test hat definierte Oracle erfüllt. `FAIL` = konkreter Test widerspricht der Oracle. `NOT_APPLICABLE` = Fähigkeit wird nicht angeboten oder Test außerhalb des Scopes, nicht als Erfolg zählen.

## 29.4 Audit-Findings und ihre Behandlung

Ein Finding besitzt ID, Quelle mit Pfad/Zitatbereich, beobachtetes Problem, betroffene FWM-/MEM-IDs, Severity, Korrektur, unabhängigen Recheck und Reststatus. Vor einem Dokumentations-Freeze dürfen keine offenen kritischen Widersprüche in den 16 eingefrorenen Methodenentscheidungen verbleiben. Der Auditbericht bleibt von den öffentlichen Dokumenten getrennt, damit private Quellarchive nicht versehentlich veröffentlicht werden.
