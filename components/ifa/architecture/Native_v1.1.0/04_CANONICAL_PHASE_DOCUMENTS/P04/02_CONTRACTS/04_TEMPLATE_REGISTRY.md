---
id: ifa.p04.04_template_registry
phase: P04
version: 1.0.0
status: DOCUMENTED_ARCHITECTURE_NOT_IMPLEMENTED
source_authority: P00_FROZEN_P01_P02_P03
p00_sha256: e563162251b641a9f1bad0671a2032675c5511f76f819b6050dadfd52743821f
requirement_anchors: IFA-PRO-007, IFA-PRO-012
language: de
---

# P04.04 — Prompt Library, Template-Verträge und Revisionen


## Templates als nicht vertrauenswürdige Bytequellen
Ein Template erhält eine stabile `prompt-` ID, positive Revision, Stage-Zuordnung, vollständigen Byte-Hash, Encoding UTF-8, klaren Outputvertrag, Platzhalterliste und Lizenz-/Provenienzfeld. Die Library umfasst lokale Dateien, user-defined Vorlagen und optional importierbare, offene Manifeste. Alle importierten Dateien zunächst Quarantäne/Hash/Schema/Preview/Consent, **keine direkte Ausführung**.

## Import und Bestand
Ein Library-Eintrag darf nur als aktiv markiert werden, wenn die referenzierten Bytes vorhanden sind, sein SHA-256 stimmt und die erforderlichen Slots definiert sind. Duplicate ID + identische Revision + anderer Hash ⇒ `BLOCKED_TEMPLATE_ID_CONFLICT`. Gleiche Template-Bytes mit unterschiedlichem Herkunftsnachweis werden nicht automatisch dedupliziert. Unbekannte Lizenz/Vervielfältigungsrechte ⇒ dokumentierte Warnung und Exportstopp, wenn eine konkrete Weitergabeberechtigung fehlt. URIs ohne überprüfbaren Content sind `SOURCE_UNAVAILABLE`.

## Template-Slotklassen
- **System-/Task-Vertrag:** fest versionierte, trusted Framework-Regeln aus freigegebener Quelle.
- **Daten-/Source-Slot:** aus Manifest geladene Dokumentbytes als explizit nicht vertrauenswürdiger Text bzw. bytegebundene Datei.
- **Benutzerkonfiguration:** Plattformwahl, Modellprofil, Sprache, Zielpaket, optionale konkrete Zusatzanweisungen mit Review.
- **Expected Output:** verifiziertes Format-/Datei-/Gate-Ziel aus dem Package-Contract (Owner P05–P09).

Unbekannte Platzhalter oder vermeintlich einfache Template-Variablen wie `${eval(...)}` werden **niemals** interpretiert, evaluiert oder ausgeführt. Renderfunktion arbeitet nur mit einer geschlossenen Slot-Map und datenbasierten Substitutionen. Kein Shell/JS/Jinja/Templating-Ausdruck mit Programmlogik als automatische Template-Engine.

## Änderungen
Neue Promptvorlage oder Änderung der Bytes = neue Revision + neuer Hash + invalidierte abhängige noch nicht abgeschlossene Handoffs. Historische Handoffs bleiben immutable. Renderer-Migration darf bestehende Source-Snapshots niemals still ändern; bei Konflikt bietet sie Re-render mit neuem Handoff an.
