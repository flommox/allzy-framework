---
phase: P07
artifact_type: architecture_documentation
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
owner_scope: SEMANTIC_CROSS
---

# Producer–Consumer Cross-Contract Interface Parity

## Vergleichspflicht
Die von P03 als obligatorisch benannten Relation-Edges bilden den einzigen normativen Prüfumfang. Für jede Edge existieren zwei materialisierte, revisionsgebundene Seitenprofile. Kein Modulname, Dateiname oder Port genügt als semantische Schnittstellenidentität. Fehlender Producer oder Consumer erzeugt Coverage-/Spec-Gap und darf nicht aus der Liste entfernt werden.

## Typ-/Datenkompatibilität
Consumer-Requests müssen ein zulässiger Teilbereich der Producer-akzeptierten Requests sein; Producer-Responses müssen vollständig im Consumer-erwarteten Responsebereich liegen. Nullable, Optional/Required, Zusatzfelder, Numeric ranges, Format, Fehler-Taxonomie, Units, Serialisierung, Encoding und notwendige Identity-/AuthZ-Attribute sind entlang der Richtung zu vergleichen. Gleicher Schema-Hash kann die Prüfung vereinfachen, ersetzt keine Scope-/Fehler-/Policy-Kompatibilität.

## Protokoll-/Versionskompatibilität
Transportvertrag inklusive Nachrichtengrenzen, Ordering, Idempotenz, Retry, Timeout, Backpressure, Fehlerbehandlung und Versionsfenstern ist verbindlich. Eine in der Spec deklarierte Breaking Change hat bei kollidierenden gültigen Modulfassungen `INCOMPATIBLE`; eine fehlende Version oder ein unbekannter Parser ergibt `UNKNOWN`, nicht Compatible. `COMPATIBLE_CANDIDATE` bedeutet nicht qualifiziertes Gate-PASS; P08 muss entsprechende Witnessreferenzen kontrollieren.

## Algorithmus
Join P03 required edges by stable relation ID; resolve both interfaces on same baseline and permitted revisions; compare fields with declared variance and policies; accumulate per-dimension result. Einer der Dimensionschecks `UNKNOWN` ⇒ Gesamtstatus UNKNOWN. Ein bewiesener inkompatibler Pflichtbereich ⇒ INCOMPATIBLE mit witness. Nur wenn alle obligatorischen Dimensionen geschlossen und belegt, kompatibel Kandidat, nicht Gate-PASS. P03 entscheidet Denominator und Geltung; P07 darf fehlende Edges nicht stillschweigend herausfiltern.

## Negative Cases
Gleiche Methodennamen, aber verschiedene Authscopes; producer gibt unzulässige Fehlercodes; consumer verlangt stärkere Retry-Idempotenz als producer garantiert; timeout kleiner als deklarierter Required-Response; inkompatible Version; Streaming vs unary; unmodellierte Defaults. Alle führen zu Rejection oder UNKNOWN, nicht zu künstlicher Übereinstimmung.
