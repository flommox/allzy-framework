# Gate C – Entscheidungstabelle und Evidenz-Grenzen

| Preconditions / Check | Status | Folgeaktion |
|---|---|---|
| Gate A oder B nicht CURRENT | BLOCKED | Neueste autoritative Normquelle beschaffen, bestehende Freigabe revalidieren |
| P08 Return fehlend/UNBOUND/PARTIAL/QUARANTINED | BLOCKED | Vollständigen sicheren Return importieren und binden |
| Source/Code/File/Report SHA widersprüchlich | FAILED/CONFLICT | Nicht committen, neuen Attempt oder Quell-Rebuild |
| Falscher Work Unit oder out-of-scope File | FAILED | Korrektur oder autorisierter Upstream Change Request |
| Statische Yang-/Acceptance-Pflichten nicht nachweisbar | FAILED oder NEEDS_REVIEW | Nachweis bzw. spezifizierten Reviewer-Report anfordern |
| Pflicht-Test NOT_RUN/Evidence fehlt | BLOCKED/NOT_RUN | Externe Tests durchführen lassen, Primärevidenz importieren |
| Externes Testfile hat Hash und korrekte aktuelle Revision, aber Herkunft unklar | NEEDS_REVIEW | Provenienz/Source-Bezug prüfen |
| Offene Sicherheitsfrage | NEEDS_REVIEW/BLOCKED | Autorisierten Security-Review/Evidence anfordern |
| C01–C10 nachweislich PASSED | Gate C PASSED möglich | Berechtigter Mensch kann Unit Approval erteilen |
| Unit akzeptiert, andere Units fehlen | UNIT_APPROVED / PACKAGE_OPEN | Weitere Units unabhängig bearbeiten |
| Exakt alle Units und alle Package-Level-Pflichten erfüllt | CLOSURE_ELIGIBLE | Separaten berechtigten Package-Approval-Commit anfordern |
| Package ohne Units, ohne Governance-Evidenz | BLOCKED | Null-Unit-Sonderfall mit aktiver Governance-Abnahme |
| Alle Packages akzeptiert, projektweite Tests fehlen | PACKAGE_COMPLETE_PROJECT_OPEN | Projektintegration offen halten |
| Projektintegration belegt | INTEGRATION_VERIFIED_RELEASE_REVIEW_REQUIRED | An P10 übergeben; kein automatischer Produktrelease |

## Beweisklassen und semantische Lücke
Deterministische IFA-Prüfung belegt nur die exakt gemessene Assertion (z.B. Bytehash, Schema-/Referenzkonsistenz). Bereits extern ausgeführte Tests sind erst nach überprüfter Provenienz, Revision und Scope als `PROVIDED_BY_EXTERNAL_TOOL` verwendbar. Ein Agentenbericht mit `PASS` ohne Primärbelege bleibt `UNVERIFIED_ASSERTION`. Menschliche Review betrifft nur dokumentierte semantische Aussagen; sie darf nicht einen fehlenden Unit-Test, Source-Hash oder eine gesetzliche Freigabe fingieren.

**Keine** Check-Summe, Ampel-Statistik oder Mehrheit der Checks darf ein nicht bestandenes obligatorisches C01–C10 überstimmen. Eine positive Arbeitstask-Checkbox darf nie im P03 `verification_status` und `approval_status` mitschreiben.
