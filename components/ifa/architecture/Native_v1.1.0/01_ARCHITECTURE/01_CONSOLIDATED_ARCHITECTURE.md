# Integrated Framework Application — konsolidierte Gesamtarchitektur v1.1.0

**Status:** DOCUMENTATION-ONLY ARCHITECTURE FREEZE. **Geltungsbereich:** die fachlichen und technischen Verträge der unabhängigen Framework Application, **nicht** fertige Software, rechtliche Public-Distribution oder ein reales Implementierungsprojekt. **Stand:** 14. November 2026. **Autorität:** der unveränderliche P00–P10 Source-Lock plus die im Freeze-Paket belegten, ausdrücklich korrigierten normativen Nachträge. Bei Konflikt ist nur der konkret dokumentierte Korrekturbereich vorrangig; es gibt keine generelle Erlaubnis, alte Owner-Verträge umzuschreiben.

## 1. Ziel, Nutzen und Grenze

Die Anwendung löst ein genau abgegrenztes Problem: mehrstufige KI-gestützte Entwicklung erzeugt spezifizierte Aufgaben, Modelle, Prompts, zahlreiche Dateien, ZIP-Pakete, Prüfberichte und Korrekturschleifen. Die Anwendung koordiniert diese Artefakte, statt Inhalte zu erzeugen oder KI-Arbeiten selbst auszuführen. Endnutzer erhalten einen nachvollziehbaren, reproduzierbaren Weg von **extern erzeugter Genesis** über externe Segmentation/Modularization, geprüfte Yin/Yang-Spezifikationen und geprüfte Implementation Docs bis zu extern implementiertem und nachweisbasiert geprüftem Code. Ohne App bleibt das Framework vollständig verwendbar.

### Muss

- Offen und unabhängig von einzelnen Personen, Unternehmen, KI-Modellen, Backend-Anbietern und proprietären Produkten. Kein Pflichtservice, Pflichtaccount oder versteckter Ökosystem-Adapter.
- Local-first: der manuelle Modus funktioniert ohne Cloud, ohne API-Key, ohne Netzwerkverbindung und ohne direkte Agentenintegration.
- Externe Inhalte sind niemals allein aufgrund von Dateinamen, ZIP-Zugehörigkeit, JSON-Statusfeldern oder Modellbehauptungen autoritativ.
- Die App konfiguriert, verpackt, zeigt an, importiert, validiert, versioniert, protokolliert und koordiniert; sie **erzeugt keine fachlichen Spezifikationen**, **ruft keine KI selbst zur Inferenz auf**, **führt keine Agenten/Quellcode/Build/Test-Skripte aus** und **simuliert keine technische Freigabe**.
- Bei einem nicht verifizierten Punkt ergibt sich `BLOCKED`, `UNVERIFIED`, `NOT_RUN` oder `NEEDS_REVIEW`, niemals stillschweigendes PASS. Ein Green-Status muss seinen eigenen Evidenztyp benennen.

### Ausdrücklich nicht

IDE-Ersatz, Genesis-Editor, Agenten-Harness, Browser-Automation, eigener Modell-Provider, proprietäre Prompt-Plattform, automatischer semantischer Dokumentenschreiber, universelles Projektmanagementsystem, Cloud-Zwang, Abrechnungs-/Commercialmodul oder doppelte Dokumenten-/Fragmentverarbeitungsengine. Optionale externe Tools besitzen ihre eigene Funktionalität.

## 2. Architekturgrenzen und Schichten

Die **Methodik** legt Genesis → Segmentation → Modularization → Specification (Yin/Yang) → Execution fest. Die **Framework-Contracts** besitzen ihre Schemata, autoritativen Vorlagen und Akzeptanzregeln. Die **Application** ist eine separate, austauschbare Benutzerschicht über deterministischen Utilities. Die **externen Tools** übernehmen tatsächliche generative oder ausführende Arbeiten; auch ein Agent mit integrierten Dokumentenutilities bleibt ein externer Ausführer.

| Schicht | Eigene Verantwortung | Darf nicht |
|---|---|---|
| Framework Core | Methodik, normative Verträge, Quelldefinitionen, Prüfungskategorien | ein spezifisches proprietäres Produkt voraussetzen |
| IFA Local Control | Projektkonfiguration, Version/ID, Ledger, Zustände, Source-Locks, Gate-A/B/C-Metadaten | fachliche Autorität oder Source-Content erfinden |
| Prompt Profiles | registrierte eigene Provider, Modelle, Formattemplates, Limits und Default-Auflösung | Modellspezifika in kanonische Yin/Yang-/Docs-Inhalte einschreiben |
| Packager / Validator | deterministische ZIP-/Datei-/Prompt-Komposition, Hashes, Struktur/Referenzprüfungen | KI-Inferenz, Programm- oder Testcode ausführen |
| External Handoff Port | Copy/Paste, Datei-/ZIP-Export/Import, optionale Tool-Adapter | Consent umgehen oder Antwort als automatisch trusted einstufen |
| Evidence Gate | formal prüfbare Nachweise + menschliche Review-Entscheidungen | falsche PASS-Zustände aus Transport-/Checkbox-/Agentenclaims ableiten |

**Plattform:** Desktop, Web, PWA oder ein hybrides Produkt dürfen dieselben Verträge implementieren. Das konkrete Runtime-/Storage-Framework wird bewusst nicht normativ erzwungen. Die Offline-/Quell-/Status-/Security-Invarianten sind plattformunabhängig verbindlich. Ein Client ohne sichere lokale Dateirechte muss nicht die Fähigkeiten eines Desktopclients vortäuschen; er stellt verfügbare sichere Import-/Exportmechanismen bereit.

## 3. Projekt-Onboarding und Profilmodell

Ein Projekt besitzt `project_id`, menschenlesbaren Namen, ID/Revision und einen dokumentierten Status. Der Nutzer wählt **mehrere** Zielplattformen (z.B. Web + Desktop ohne Mobile); diese repräsentieren das **zu entwickelnde Projekt**, nicht die KI-Auswahl und nicht zwingend die IFA-Clientplattform. Änderungen erfolgen versioniert, niemals rückwirkend an Snapshotbytes.

KI-Provider sind frei hinzufügbar: Cloud-Modelle, selbst gehostete lokale Modelle, Custom-IDs und beliebige spätere Anbieter. Ein Modellprofil hat `provider_profile_id`, `model_identifier`, `format_profile_id`, Revision, optionale bekannte Kontextgrenzen und frei konfigurierbare Prompt-Defaults. Unbekannte Eigenschaften bleiben als unbestätigte Konfiguration gekennzeichnet. Globale Defaults können pro Projekt, Phase, Package und Handoff überschrieben werden. Für Genesis, Specification, Docs und Coding sind **unterschiedliche** Provider/Modelle erlaubt. In einem Projekt können mehrere Implementierungsmodelle aktiviert sein.

**Promptprofile:** kanonische Quelltexte bleiben modellunabhängig. Nur die Handoff-Darstellung nutzt modellgeeignete Formate: XML-Struktur für ein entsprechend konfiguriertes Modell, Markdown-/Text-/eigene Templates für andere. Die Prompt Library darf aus einer nutzereigenen Datei, dem lokalen Register oder einem optionalen externen Tool stammen. Die IFA kennt eine generische Port-Schnittstelle, keinen verpflichtenden Produktnamen. Eine neue Providerdefinition erfordert keinen Neubau fachlicher Dokumente.

**Default Resolution:** explizite Handoff-Einstellung > Package-Override > Phase-Override > Projekt-Default > globaler Default; bei gleicher Präzedenz ausschließlich kanonische Revision oder explizite Nutzerentscheidung, nie zufällige Auswahl. Kein Profil bedeutet `NEEDS_PROFILE`, nicht automatischer Wechsel zum bekannteren Provider. Template/Source/Profile werden beim Export fest mit SHA-256 gebunden.

## 4. Persistenz, Eigentum und Ledger

Das kanonische logische Modell besteht aus Project, TargetPlatform, ProviderProfile, ModelProfile, PromptProfile, ToolAdapter, Actor, SourceArtifact, SourceSnapshot, RequirementRef, SegmentationBlock, Module/Submodule, Package, WorkUnit, Specification, ImplementationDocuments, Handoff, HandoffReturn, ValidationReport, Evidence, Approval, Decision/OpenIssue, AuditEvent, GraphEdge und Attempt/Fragment. Die vollständigen Feldverträge liegen in den mitgelieferten P03-Normdokumenten. Sie werden durch diese konsolidierte Sicht **nicht ersetzt**.

- Eindeutige stabile `id`; `(id, revision)` ist immutable; `current` ist eine Projektion.
- Content-Digests aus expliziter kanonischer Byte-Serialisierung, kein Hash von nur Dateinamen, Zeitstempeln oder frei variabler ZIP-Reihenfolge.
- Raw Source immutable speichern; SourceSnapshot besteht aus eindeutigen, sortierten SourceID+Revision+Hash-Bindungen.
- Lokaler, atomarer Ledger-Commit mit compare-and-swap bei konkurrierenden Änderungen; append-only Audit-Journal verknüpft mit dem gesamten relevanten Zustand.
- Referenzielle Integrität über Source/Requirement/Module/Package/WorkUnit/Spec/Evidence-IDs. Unaufgelöste Referenzen offen zeigen, nicht als vollständig darstellen.
- Stale-Propagation: jede Änderung einer normativ konsumierten Quelle, Package-Grenze, Work Unit, Gate-A-Spec oder Gate-B-Docs-Revision invalidiert nur die tatsächlich betroffenen downstream-Artefakte; bestehende historische Abnahmen werden **nicht** rückwirkend gelöscht.
- Backup/Restore und Migrationen müssen Ledger, Blobs, Hashes, Orphan-Status, Historie und CAS-Grenzen erhalten. Die spätere konkrete DB ist austauschbar; die Norm ist vollständig unabhängig vom Treiber.

## 5. Definition der fachlichen Grenzen

**Genesis:** wird extern durch einen frei gewählten Agenten geschrieben. Die IFA bietet lediglich den passenden Startprompt und die anschließende Import-/Quellen-/Reviewführung. Full und Compact sind kontrollierte Varianten; fehlende Intention wird nicht erfunden.

**Segmentation:** wird extern erstellt. SegmentationBlocks behalten Genesis-Quellslices, IDs, Abdeckung und als offen markierte Zweifelsfälle. Keine stille `Source → Block`-Erfindung durch IFA.

**Modularization:** wird extern erstellt. Module/Submodule erhalten eindeutige normative Ownership, Dependencies, Guards und Supporting Scopes. Package-/Work-Unit-Planung ist ein eigener Unterauftrag dieses externen Modularisierungsprozesses und erfindet keinen weiteren P03-State.

**Yin/Yang:** wird extern erzeugt. Yin repräsentiert die Menschen-/Produktabsicht, Yang technische Verträge und Freiheitsgrade. Paare referenzieren Quellen und Anforderungen; ein nicht belegter Vertrag ist kein validierter Vertrag. Validierungsmodi und Sprache folgen P06, nicht einem einzelnen KI-Modell.

**Implementation Documents:** ein externer Agent erstellt je Package exakt `AGENTS.md`, `CONTEXT.md`, `ACCEPTANCE.md`, entweder als getrennte Dateien oder in einem getrennt extrahierbaren Bundle. `AGENTS.md` bindet Ownership, Guardrails, WorkUnit-Manifest und Ausführungsgrenzen. `CONTEXT.md` bindet minimale vollständige Source-/Contract-Slices, inklusive Supporting-Only-Material. `ACCEPTANCE.md` bildet source-backed Tests, Completion Signals und den Package-DoD ab. Diese drei sind **kanonisch modellneutral**. Modellvarianten leben ausschließlich in Execution-Prompts/Handoff-Index.

**Code:** wird außerhalb der IFA implementiert. Jeder Coding-Handoff benennt **exakt eine** Work Unit und ihren geprüften Gate-B-Dokumentensatz; parallele Units sind nur bei nachgewiesener Unabhängigkeit zulässig. Null-Unit-Governance-Packages erhalten **keinen** erfundenen Coding-Auftrag und keinen automatischen Package-PASS.

## 6. Freeze-Geltung und Software-Fertigstellung

Die Edition friert dokumentarische Systemgrenzen und Verträge ein. Sie ist deshalb als **fertiges Architektur-Dokumentationspaket** nutzbar, auch wenn kein IFA-Client implementiert ist. Die Software selbst ist nicht fertig. Die Unterscheidung ist ein fachlicher Sicherheitsmechanismus: Schema-/Hash-Tests beweisen kein fachlich fehlerfreies Programm, ein offener Lizenzentscheid ist keine fehlende Daten- oder Handoff-Architektur und ein Owner-Signoff kann nicht synthetisch erzeugt werden.

## 7. Normative Anker

- Vollständige 132-Requirement-Traceability: `02_REGISTERS/ALL_132_REQUIREMENTS_WITH_DIRECT_NORMATIVE_ANCHORS.json`.
- Volle 40-Decision-Abdeckung: `02_REGISTERS/ALL_40_DECISIONS.json`.
- Originale P00–P10-Docs und Schemas, **ohne historische Vorlagen/Baseline-ZIP-Duplikate**: `04_CANONICAL_PHASE_DOCUMENTS/P00` … `P10`.
- Spezifische Korrekturen: `03_CORRECTIONS` mit signiertem Quell-/Member-Lock über SHA-256 im Abschlussmanifest.
- Phasen- und Schnittstellen-Gates: `01_ARCHITECTURE/02_WORKFLOW_AND_HANDOFFS.md` und `03_SECURITY_AND_EVIDENCE.md`.
