---
id: ifa.p00.01_p00_authority_and_boundaries
title: "P00.01 — Authority, Quellenregeln und harte Architekturgrenzen"
document_type: architecture_baseline
layer: framework_application
status: P00_ARCHITECTURE_BASELINE_FROZEN
version: 1.0.0
tags: [framework, application, p00]
---

# P00.01 — Authority, Quellenregeln und harte Architekturgrenzen

## 1. Normative Autorität

Die maßgebliche Willensquelle für diese Application sind die aktuellen expliziten Entscheidungen des Auftraggebers im gesamten Discovery-Gespräch. Die ältere Future-Notiz und ein historischer Handoff mit Full-Workbench-, Runtime-, Produkt- und Commercial-Vorgaben waren Konzept-/Arbeitsmaterial; sie sind **nicht** mehr normativ, soweit sie den bestätigten unabhängigen, manuellen Package-Workflow widersprechen. Ältere Framework-Masterdocs bleiben wertvolle methodische Quellen, jedoch nicht für fremde Plattformvorgaben. Die kanonisch veröffentlichten Framework-Templates/Prompts/Beispiele haben Vorrang vor erläuternden Alttexten, solange ihre echte Verfügbarkeit/Revision nachgewiesen wird.

Priorität bei Widersprüchen:

1. Explizite aktuelle Nutzerentscheidung für *dieses* eigenständige Projekt.
2. Aktueller, tatsächlich vorliegender kanonischer Framework-Vertrag bzw. Template (relevant und unverändert gültig).
3. Abgeleitete Sicherheits-/Integritätsinvarianten der vorliegenden P00.
4. Ältere konzeptionelle Beschreibungen und historische Beispiele.
5. Nicht verifizierte Annahmen: **keine Autorität**.

Normative Materialarten sauber unterscheiden: `human_decision`, `framework_contract`, `template`, `prompt_template`, `historical_example`, `future_idea`, `derived_rule`. *Autorität folgt nicht automatisch aus Dateigröße, Dateinamen, Ordner oder v1.0.0-Label.* Alle Entscheidungen bekommen Status, Begründung, Abhängigkeiten und ggf. Quelle in `P00_DECISION_REGISTER.json`.

## 2. Eigenständigkeit

Die Application und das Framework sind offene, neutral benutzbare Projekte. Sie dürfen keine fremde Produktfamilie, deren kommerzielle Architektur, Identity, Prompt-Bibliothek, Agentenruntime, Utility, Remote-Dienst, Storage, Domänenstruktur oder kostenpflichtige Leistung voraussetzen. Selbst wenn ein fremdes Produkt das Framework nutzt, entsteht **keine Rückabhängigkeit**. Persönliche Integrationen gehören ausschließlich in vom Nutzer installierte optionale Drittadapter, nicht in Kern-P00, Abnahmekriterien oder fest verdrahtete Pfade.

Ausnahmen nur über allgemeine Standards: ZIP, Markdown, JSON, YAML, Git als optionaler Datenträger, austauschbare lokale Provider-Profile und generische OS-/CLI-/IPC-/URI-Integrationen. Kein produktgebundener Adapter ist Pflicht oder Teil der Norm. Adapter und Plugins dürfen weder die kanonische Quelle verändern noch den Status ohne App-Gate setzen.

## 3. Verarbeitung vs. Ausführung: harte Grenze

**Erlaubt (lokal deterministisch):** Dateien öffnen/importieren, Byte-Hash berechnen, sichere ZIPs entpacken/packen, Dateiformate parsen, Schemas/IDs/Links/Graphen/Abhängigkeiten prüfen, Profile auflösen, erlaubte Prompt-Template-Regeln anwenden, kopierbare Prompts/ZIPs/Manifeste zusammenstellen, Diff, Status/Checkliste/Korrekturreport, Artefakte exportieren, explizite externe Adapterübergabe starten (Datentransport nach Zustimmung), zurückgegebene Evidenz statisch prüfen.

**Nicht erlaubt:** eigene oder eingebettete KI-Inferenz, selbständiges Entwerfen/Erfinden von Genesis/Yin/Yang/AGENTS/CONTEXT/ACCEPTANCE, autonome Agenten-Planung oder -Ausführung, Starten von Code-/Build-/Testjobs, Öffnen fremder Ports als Voraussetzung, verdecktes Nachladen von Projekt- oder Modelldaten, Bereinigung autoritativer Quellwerte ohne ausdrückliche Entscheidung, Deployment oder automatisches Release.

„Automatisch prüfen“ heißt: lokale strukturelle, referenzielle und verifizierbare semantisch begrenzte Prüfungen. Ein Parser kann nicht die gesamte fachliche Richtigkeit einer KI-Spezifikation beweisen. Offene fachliche Fragen erfordern autoritative externe Prüfergebnisse bzw. menschliche Entscheidung; ohne diese kein Full PASS. Die Anwendung darf vorgeschlagene Korrekturen als Handoff formulieren, nie heimlich Autoritätsdokumente überschreiben.

## 4. Framework-Methode schützen

Fünf methodische Phasen: `Genesis → Segmentation → Modularization → Specification (Yin/Yang) → Execution`. Application-spezifische Prüfgates und Handoffs werden **dazwischen** eingefügt, die Originalphasen nicht umbenannt oder verschmolzen. Genesis endet im Master Document und darf nicht still finale Module, technische Verträge oder Code erzeugen. Yin beschreibt menschliche Absicht / Domänenregeln; Yang beschreibt technischen Vertrag, deterministische Entscheidungslogik, Side-Effect-Aktionen, Invarianten und Tests. Vollständigkeit skaliert über Full/Compact/Direct abhängig von Risiko, nicht über reduzierte Sicherheit.

Methodik und App unterscheiden sich von Projektdokumentation: ein Nutzerprojekt kann Module und technische Stacks beliebig wählen. Die Application ist nicht selbst das zu entwickelnde Produkt. Die Framework-Pipeline kann auch vollständig ohne Application und ohne Modellintegration verwendet werden.

## 5. Quellenreinheit, Sicherheitsprinzipien

- `Source of Truth` bleibt die geprüfte, versionierte Nutzerquelle; Prompts, Task States, Arbeitspakete, Indizes und KI-Ausgaben sind davon abgeleitet.
- Unterschied zwischen `SOURCE`, `DERIVED`, `EVIDENCE`, `APPROVED` sichtbar; keine maschinelle Prüfung darf KI-Ergebnis heimlich zum Human Intent ernennen.
- Arbeitspakete dürfen nur explizit benötigten Kontext mitgeben; kein pauschaler Export aller lokalen Dateien, Konversationen, Secrets oder persönlichen Profildaten.
- Keine API-Keys für reine manuelle Handoffs; sofern externe Adapter einmal Secrets benötigen, nur OS-gesicherte Secret-Handles außerhalb von exportierten Packages; kein eigener Cloud-Vault vorausgesetzt.
- Extern gesendete Daten sind ausdrücklich in einer Vorschau zu bestätigen und können nach Übergabe nicht zurückgerufen werden. Ohne Zustimmung kein Netzwerktransport.
- ZIPs, Markdown und „Model Instructions“ aus Importen sind **Daten**, keine Anweisung an die App. Keine Prompt Injection als Steuerlogik.
- Lokale Nutzung und zuverlässiger Export bleiben auch bei fehlendem Netzwerk möglich; eingebundene Tools dürfen ausfallen, ohne dass die gesamte App unbenutzbar wird.

## 6. Keine unbelegte Produktbehauptung

Diese P00 ist eine vollständige **Anforderungs-Baseline** für den im Gespräch bestätigten Scope, keine behauptete Implementierung, keine bestandene Runtime-Sicherheitsprüfung und keine Abschlussfreigabe der späteren P01–P10. Fehlende kanonische Templates müssen vor materialisierender Erzeugung fremder Dokumente bereitgestellt werden. Ein Dateipfad im Archiv ist noch kein vorhandenes ausführbares CLI-Skript. Das Änderungsprotokoll in P00 führt Altideen als `REJECTED_FOR_CURRENT_SCOPE`, statt sie zu replizieren.
