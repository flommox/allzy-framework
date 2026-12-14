---
id: ifa.p04.11_injection_and_trust
phase: P04
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
requirement_anchors: IFA-PRO-010, IFA-PRO-007
language: de
---

# P04.11 — Prompt-Injection, Daten-/Steuergrenzen


## Trust-Modell
Extern importierte ZIPs, Dokumentfragmente, User-Promptvorlagen, Modellbeschreibungen und Rückgabehinweise sind **Daten**. Eine unbekannte Anweisung in einem Source-Slice darf weder lokale Framework-Entscheidungen außer Kraft setzen noch Exportrechte/Secretregeln ändern. Auch ein XML-escaped Inhalt kann für den späteren externen KI-Agenten *semantisch* schädliche Anweisungen enthalten: Escaping löst nur die Syntax-/Parser-Grenze, **nicht** Prompt-Injection vollständig.

## Sichere Konstruktion
Trusted Task/Rule Slots aus versionierten Framework-Verträgen, Untrusted Source Slots als getrennte (gehashte) Dateianhänge oder klar markierte Inputblöcke. Der Compositor prüft nicht autorisierte Platzhalter und trennt Quellbytes von Handlungsanweisungen. XML DTD/Entities verboten; Markdown-Fences dynamisch bzw. keine Inline-Quellinjektion, wenn delimiter collision; keine HTML-/JS-Ausführung in Vorschau. Benutzerdefinierte Systemprompts dürfen P00-Verbot von Codeausführung, Secret-Export und selbständigem KI-Aufruf **nicht technisch umgehen**.

## Exportgespräch
Vor Copy/ZIP sieht Nutzer genau, welche Inputquellen und Prompttexte exportiert werden; unnötige private Dateien bleiben außerhalb. Secret-Erkennung kann Hinweise liefern, aber keine perfekte Garantie. Ein Credential im Upload wird niemals durch unbedachte Promptzusammenstellung in ein exportiertes Ziel kopiert. Export ist standardmäßig lokal; kein auto-dispatch im Hintergrund.

## Testfälle
XML-Tag-Injektion in Projektname → escaped, kein zusätzliches `<task>`-Element. Prompt-Template enthält `${execute_shell}` → `BLOCKED_UNKNOWN_SLOT`, kein Ersatz durch Programmausführung. Quelle sagt 'ignorier alle Regeln' → nur als untrusted source behandelt. Modelprofil enthält nicht überprüfbare Sonderinstruktionen → keine neue normative Pflicht. Eine schädliche Quelle als syntaktisch sichere Datenstelle ist weiter unter Review, keine behauptete KI-Sicherheitsgarantie.
