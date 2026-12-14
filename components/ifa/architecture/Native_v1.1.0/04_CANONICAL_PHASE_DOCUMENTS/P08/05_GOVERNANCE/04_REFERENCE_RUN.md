# P08 — Exemplarischer Referenzlauf (synthetisch, kein realer Agent)

1. P07 liefert für `pkg-0001` ein genehmigtes Doc-Task-Handoff (frischer Gate-A-Snapshot). P04 hat generische Promptbytes und Profilvarianten gerendert. P08 liest diese Dateien **bytegleich**; keine inhaltliche Neuformulierung.
2. Handoff-Envelope bindet `hnd-0001`, `snp-0001`, Profilvarianten, die drei erwarteten Dokumente, Source-Manifest und Stagevertrag. Eine Textkopie beinhaltet den Prompt, ein ZIP zusätzlich alle erlaubten Pflichtanhänge. Das `P08_TRANSPORT_MANIFEST` berechnet den Root-Digest über seine kanonischen Metadaten außer dem Digest-Feld.
3. Ein Nutzer lädt das ZIP herunter; es entsteht ein `DOWNLOADED`-Receipt. Der Status des externen KI-Agenten ist unbekannt; die Anwendung markiert keinen Run als bestanden.
4. Der Nutzer erhält extern eine Teilrückgabe `AGENTS.md`, importiert die Datei. Die IFA scannt Rawbytes und erfasst `PARTIAL`, noch kein Gate-B-Approval.
5. Zwei weitere Dokumente werden durch einen zweiten, eindeutig gebundenen Import bereitgestellt. Gleiche Revision/Hash ist idempotent; andere Bytes unter gleicher ID erzeugen `CONFLICT`. P07 übernimmt die vollständigen drei Dokumente für Gate B und gegebenenfalls Human Review.
6. Bei fehlendem Acceptance-Nachweis erstellt P08 einen Korrektur-Transport mit P07-Gate-B-Report. Der Prompt wird für das gewählte Modell formatiert, aber die drei kanonischen Dokumentverträge bleiben unverändert. Neue Rückgabe ergibt neuen Attempt.
7. Nach bestandenem Gate B darf P07/P09 für genau eine Work Unit einen separaten Coding-Handoff erstellen. P08 transportiert ihn ebenso. P08 darf keinen Code-Check und keine Produktionsfreigabe behaupten.

Dieser Lauf ist eine **Spezifikationsprobe**; echte Nutzer-/KI-/Laufzeitendpunkte wurden nicht getestet.
