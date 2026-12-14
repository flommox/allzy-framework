---
id: ifa.p00.13_ui_ux_onboarding
title: "P00.13 — UI/UX, Onboarding, Navigation, Zugänglichkeit"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.13 — UI/UX, Onboarding, Navigation, Zugänglichkeit

## UX-Prinzipien

Die Oberfläche ist ein **geführter, kontrollierter Handoff-/Prüf-Workflow**, keine zusätzliche generische IDE und kein Ersatz für Dokumentenprozessor oder Agenten. Der Nutzer muss jederzeit verstehen: Was wird gerade vorbereitet? Welche Quelle ist maßgeblich? Welcher KI-Agent oder welches Modell wurde ausgewählt? Was muss außerhalb der App erledigt werden? Was kommt als Datei zurück? Welche Checks sind gesichert und was wartet noch auf Review? Im manuellen Modus sind sämtliche Schritte über Copy/Export/Import machbar.

## Onboarding-Journey, nicht als großer Pflichtfragebogen

**Screen O1 – Projekt erstellen:** Projektname verpflichtend, Speicherort (oder sichere lokale Vorgabe), optional Projektbeschreibung/Genesis-Quellen; Zielplattformen **Mehrfachauswahl** mit gruppierten Desktop/Web/Mobile/Server/Other-Kategorien, auch ganz ohne mobile Ziele. Keine Annahme, dass alle Betriebssysteme innerhalb Desktop zutreffen. 

**O2 – Generator-/Kanalpräferenzen:** Genesis-Ausgabe Full/Compact je Risiko, bevorzugter Genesis-Agent und Modell; optional Standardprofile für Segmentierung, Modularisierung, Yin/Yang, Docs, Coding und Repair. Globale Standards dürfen übernommen werden, später pro Phase und Handoff überschreibbar. Benutzerdefinierte Provider/Modelle direkt aus Einstellungen oder Onboarding anlegbar; manuelle Übergabe ohne API-Key.

**O3 – Prompt-/Bibliothekswahl:** neutraler Genesis-Prompt, eigene Prompt-Library oder angepasste Formatvorlage wählen; Preview der tatsächlich einzuschließenden Quellen, Sprache und Ausgabe; Warnungen über fehlende Referenzen/Plattformprofile. XML bei Profilwahl, nicht automatisch bei irgendeinem Provider-Label.

**O4 – Vorschau/Start-Handoff:** generierten Prompt komplett anzeigen, Copy/Datei-/ZIP-Export; Projekt wird angelegt und wartet auf *extern* erstellte Genesis-ZIP. Kein verstecktes „Start AI“-Verhalten.

**O5 – Genesis-ZIP-Rückimport:** Drag/Drop/Dateipicker → Quarantäne-/Prüfbericht → Quellenbestätigung → Fortschrittsübersicht. Fehler mit konkreter Reparaturanweisung; importierte Quelle bleibt unverändert nachvollziehbar.

## Zentrale Screens (Mindestkatalog)

- **Projektliste und Projekt-Start**: Name, last edited, aktuelle Pipelinephase, Gate-Badges nur bei echten Zuständen, offene Blocker, Export/Restore.
- **Projektboard/Pipeline-Timeline**: fünf Methodikphasen + Handoff/Gates, aktuelle und kommende Aktion, Abhängigkeiten, Status pro Package/Unit, Undo/Retry bei zulässigen Transitionen.
- **Genesis-Einstieg**: Startprompt und Copy/Export, erwartete Genesis-Outputformen, manuelle Erfolg-/Rückgabeanweisung.
- **Import-Review**: Dateiliste, Quelle/Revision, Konflikte, Sicherheitswarnung, Full/Partial, Quarantine und Importentscheidung.
- **Segmentation/Modularization-Review**: Graph/Tree der gelieferten Blocks/Module/Ownership, nachvollziehbare unzugeordnete Requirements, nicht als vollwertiger grafischer Autoreneditor.
- **Specification-Übersicht**: Yin/Yang-Paare, Missing Links, Template- und Sprach-/Contractstatus, Gate-A-Berichte; optional Side-by-Side nur read-only/Review, kein Pflicht-Dual-Pane-Editor.
- **Package-Katalog**: Scope, Work Units, Source-Slices, Prerequisites, Revisions- und Gate-A/B/C-Status.
- **Handoff Builder**: Phase, Package/Unit, Prompt-Template, Modellprofile (ein/multi), Plattformprofil, Zieltool, Preview, Context-Budget, Exporttyp.
- **Handoff History und Rückgabe**: transportiert/noch nicht bestätigt/erwartet, Datei-Import, result identity, semantische Zuordnung, Korrekturschleife.
- **Validation Center**: Prüfgruppen, deterministische Fakten und offene Semantik sauber getrennt, Source-Diff, Evidence, `PASS/FAIL/BLOCKED/NEEDS_REVIEW`, Freigabeberechtigung.
- **Provider/Model Settings**: beliebige Modelle/Provider, freie Namen, globale/per-phase Defaults, eigene Promptformate, Token-Kontextgrenzen optional, Entfernen mit Revisions-/Referenzschutz.
- **Prompt Library & Tool Adapter Settings**: Vorlagen und deren Versionen, lokale Integrationsprofile, Test der Capability-Verfügbarkeit ohne Agentenausführung, Datenschutz/Consent.
- **Audit/Export/Recovery**: chronologische Historie, Reportdownload, Projekt-Backup, Revisionsvergleich, Stale-Invalidationshinweise.

## Zustände in jeder relevanten Ansicht

Loading (bei lokalen großen ZIPs mit abbrechbarem Fortschritt), Empty (klare nächste Aktion), Valid (benannte Prüfung), Partial (fehlende Dateien), Blocked (konkreter fehlender Input), Failed (Korrektur), Needs Review (nicht automatisch lösbar), Stale (geänderte Quelle), Offline (kein lokaler Blocker), Adapter unavailable (Copy/ZIP), External Agent Pending (keine vorgespiegelte Live-Ausführung), Restored/Conflict (alte Version). Kein „Erfolg“-Badge allein für Copy/Download.

## Benutzersteuerung und Accessibility

Kernfunktion per Tastatur und Bildschirmleser erreichbar; sichtbarer Fokus, verständliche Step-/Statuslabels, kein Farbe-allein-Prinzip, Zoom/Reflow, ausreichend Kontrast, lange Dateinamen kopier-/voll lesbar, Dateipicker und DnD gleichermaßen. Barrierefreiheitsziel WCAG 2.2 AA als Anforderungen an Phase P02/P10, Testmethoden und konkrete Technologie-Entscheidung dort. Mehrsprachige UI ist optionales späteres Detail und darf Yang-English-Regel nicht verändern. Sensible Quellinhalte in Preview standardmäßig minimiert; vollständige Nutzlast nur nach Nutzeraktion.

## Drei unverzichtbare UI-Aktionen pro Package

**Handoff ansehen/Exportieren**, **Ergebnis importieren**, **Prüfbericht/Status ansehen**. Zusätzliche Ansichten nur, wenn sie diese Aktionen unterstützen. Benutzer kann jeden manuellen Schritt abhaken, doch der visuelle Checkboxzustand darf technische Abnahme nicht fälschen. Vollständiges Arbeiten ohne Adapter bleibt ein Abnahmekriterium.
