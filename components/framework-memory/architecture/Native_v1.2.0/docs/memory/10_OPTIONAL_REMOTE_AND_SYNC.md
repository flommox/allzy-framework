# 10 — Remote, Synchronisation und Portabilität als Erweiterungsoptionen

Remote-/MCP-Zugriff und Sync waren Gegenstand historischer Teilprojekte. Im **universellen Framework** sind sie **optionale, voneinander trennbare Betriebsrezepte**, keine notwendige Funktion zum Befolgen der AI-Entwicklungsmethode.

## Remote-Zugriff

Ein Nutzer muss explizit festlegen können, wer von welchem Client auf welche Datenklassen in welchem Projekt zugreifen darf. Authentifizierung weist die Identität nach, Autorisierung bestimmt die konkrete Operation, eine Disclosure-Prüfung entscheidet zusätzlich über Weitergabe an externe Empfänger. Alle drei sind notwendig; ihr Fehlen muss einen Request sperren. Das Framework schreibt kein bestimmtes Identitätssystem vor.

## Optionaler MCP-Zugang

Ein MCP-Server wäre ein Adapter eines vom Nutzer gewählten Memory-Anbieters, nicht der Kern des Frameworks. Betrieb ohne MCP muss möglich sein. Capability Discovery darf keine privaten Objektexistenzen verraten. Neue Protokollversionen erfordern neue Kompatibilitätsnachweise; alte Hosts werden getrennt behandelt.

## Optionaler Sync

Wer Sync anbietet, muss mindestens dokumentieren: Repository-/Projektidentität; Gerätefreigabe und -entzug; erlaubte Datenklassen; Version/Conflict-Handling; Offline-Queue; Revocation; sichere Löschweitergabe gegen Wiederauftauchen aus alten Kopien; Datenschutz für Transport, Storage und Schlüssel. Diese Pflichten **gelten nur, wenn Sync angeboten wird**. Ein lokaler Handoff, ein ZIP-Export und eine sichere Mehrgeräte-Synchronisation sind technisch unterschiedliche Lösungen.

## Export/Restore

Ein übertragbares Bundle braucht ein Manifest, Versions-/Integritätsprüfungen, Scope-Warnungen, Datenschutzkontrolle und **Preview vor Import mit Konfliktprüfung**. Ein Markdown-Handoff ist keine vollständige Datensicherung, ein Transcript ist keine bestätigte Knowledge Base. Ein Restore darf eine bestätigte Löschung nicht still rückgängig machen.

## Keine Anbieterbindung

Ob Dateisystem, lokale DB, eigenes Hosting, Cloud, Git, serverlose Dienste oder manuelle Übergabe: Die Wahl bleibt beim Nutzer. Beispiele mit ALLZY/Ownzy/Harness sind **ausdrücklich nicht normativ**. Es wird keine verpflichtende E2EE-Implementierung behauptet; ein Anbieter, der E2EE verspricht, muss sie real nachweisen.
