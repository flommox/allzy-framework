# P05 – Master


## Mission und Ergebnis
P05 definiert die **statische Nachweis-Schicht** des unabhängigen Yin/Yang Spec-to-Code Conformance Checkers. Sie prüft ausschließlich nach der Codeerstellung eine revisionsfeste Implementierung gegen die P02/Yang-Baseline. P05 ist Architektur/Dokumentation: keine Implementierung eines universellen Compilers, keine tatsächlich geprüften fremden Repositories, keine Code-Reparatur, kein Release-Gate. Die programmatischen Audit-Skripte in diesem Archiv dienen nur der Konsistenzprüfung der P05-Dokumente und synthetischen Beispiele.

### Vollständiger Funktionsscope
- Code-Snapshot-Index mit eindeutigen Content-Digests, normalisierten Dateipfaden und optionalem Symbolindex.
- Deklarative StaticVerifier-Capability für AST, Parser, Compiler-/Type-Schema-Projektionen, CFG, State/Errors, APIs/IPC, verbotene Pfade und ausdrücklich normative Patterns.
- Statische Prüfjobs werden P02 Contract/Revision, P03 Criterion/Verifier, P04 Run/Task und lockgebundener Evidence-Revisionsidentität zugeordnet.
- Nachweisarten: belegt erfüllt, belegt verletzt, nicht entscheidbar, nicht unterstützt, Analysefehler; keine selbständige Release-Freigabe.
- Explizite Grenzen für nicht unterstützte Sprache, dynamische Binder, Makros, Reflection, Build-Konfigurationen, Abhängigkeiten, unvollständige Pfade und Quelltext-Heuristiken.
- Reproduzierbare Erklärungen, maschinenlesbare Findings, präzise vorhandene Source-Ranges und Querverweise auf übergeordnete P00-Verträge.

### Systemgrenzen
P00 normiert Kernprinzipien; P01 normiert Unabhängigkeit, Rollen und Produktgrenzen; P02 normiert Spec-/Contract-/Version-/Pattern-Quelle; P03 normiert Inventar, Scope, Trace und erforderliche Methoden; P04 normiert Scheduler, Status und Gate. **P05 normiert nur Methoden, Input-/Output- und Beweisverträge für statische Checks.** P06 besitzt ausführungsgestützte Tests, P07 besitzt semantische/Cross-Module-Audits, P08 besitzt Evidence-Vertrauen/Signatur/Freshness, P09 Reparatur, P10 Transport/CLI/Export und P11 übergreifende Security/Ops. Nur P04 darf eine Veröffentlichungspolicy final reduzieren.

### Keine versteckten Dependencies
Keine proprietären SDKs, kein Konto, kein Netzwerkzwang, kein vordefinierter Git-Host, kein zentraler Analyzer-Server, keine verpflichtende KI. Offen deklarierte Parser und Compiler-Integrationen sind optionale austauschbare Adapter; bereits vorhandene Projekt-Konfigurationsdateien werden passiv ausgewertet. Standardmäßige Datenweitergabe an einen externen Anbieter: ausgeschlossen.

### Standardbeispiel: verpflichtendes Feld
Yang verlangt `Account.session_id` als vorhandenen String. Ein verifiziertes Typmodell belegt, dass die spezifizierte Serialisierungsrepräsentation `session_id` als optional herausgibt. Daraus folgt unter passender vollständiger Modellabdeckung ein statischer `CONTRADICTED`-Nachweis und für P04 potentiell `FAIL`. Ist die Serialisierung dynamisch und ohne verifizierten Resolver, folgt `INCONCLUSIVE` (P04 `UNKNOWN`). Ein Name-Match im Quellcode ist kein Nachweis.

### Definition of Done P05
Acht P00-Requirements einzeln und vollständig konkretisiert; acht Norm-Contracts mit Positiv- und Negativtests; verwendbare neutrale Datenschemata; synthetisch verifizierte Fixtures; Boundaries und Contracts mit P00–P04 abgestimmt; byteidentische Vorgängerarchive; nachvollziehbarer lokaler P05-Architekturvalidator; vollständige ZIP-Integritätsprüfung. Keine Aussage, dass ein echter Code-Analyzer fertig ist.
