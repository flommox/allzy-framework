# P02 — UI Acceptance & Teststrategie

## Scope
P02 spezifiziert Verhalten und manuelle Prüf-Oracles, behauptet aber keinen ausgeführten App-/Accessibility-Test. Dokumentations-/Hash-Audits sind zulässig; produktbezogene UI-Checks bleiben `DEFINED_NOT_RUN`. Das angefügte JSON-Register ist der maßgebliche Szenariokatalog. Jeder Scenario-ID ist einer P00-Requirement-ID und einer konkreten P02-Normdatei zugeordnet. P03–P10 implementieren und verifizieren sie später nach Zuständigkeit.

## Abnahmeklassen
1. **Document conformance:** Alle zehn `IFA-ONB-*`-Requirements explizit abgedeckt; alle P00-Entscheidungen D020/D025 erhalten; Quellversionen byteidentisch.
2. **Navigation & affordance:** Ein Projekt kann von der Anlage bis zum Import und zu allen drei Gates ohne optionalen Adapter navigiert werden; alle primären Schritte haben sichtbare nächste Aktionen und Blocker.
3. **Truth & state:** Work-, Verification-, Approval-, Freshness- und Delivery-Achsen getrennt; keine falsa positive/negative Freigabe; Quellen- und Evidenzbindung.
4. **Accessibility:** Voller Tastaturpfad, Filepicker-Fallback, Screenreaderstatus und Zoom/Reflow nach WCAG 2.2 AA als später durchzuführende Checks.
5. **Security & privacy:** Import vor der Anzeige sicher validiert, user-controlled Source-Preview, keine blind registrierten Adapter oder Secret-Exporte.
6. **Model/provider independence:** freie Modelle und Multi-Targets, universal fallback nur bewusst, kein Credential-Zwang.

## Testtaktik
Für Szenarien mit ZIP/Dateien werden später Testfixtures mit sicheren/unsicheren ZIP-Namen, partiellen Returns, mismatched IDs, stale Source-Hashes, langen Dateinamen, fremden Prompt-Instructions und großen Batches benötigt. Für Barrierefreiheit Testmatrix mit realen Assistive Technologies auf unterstützten Runtime-Plattformen, sobald P10 diese benannt hat. Simulierte Zustandsanzeigen sind kein Ersatz für Persistenz-/Security-/Runtime-Checks.

## Exit-Kriterium P02
Einzige erwartete P02-Abnahme: vollständige **dokumentarische** Screen- und Interaktionsspezifikation, source- und ownergebundenes Requirement Mapping sowie reproduzierbare Dokumentations- und Archivintegritätsprüfung. Es ist ausdrücklich **kein** bereits ausgelieferter UI-Code; `app_tests_performed=false`, `accessibility_tests_performed=false`.
