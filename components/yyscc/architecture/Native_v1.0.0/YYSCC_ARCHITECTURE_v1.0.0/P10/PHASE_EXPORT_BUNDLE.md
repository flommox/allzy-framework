---
phase: P10
version: 1.0.0
status: ARCHITECTURE_FINAL_FROZEN
artifact_type: architecture_documentation
normative_scope: normative_architecture_contract
---


# P10 – Portable offline export bundle (YYSCC-INT-011)

## Contract P10-INT-011
Der YYSCC kann ein **transport- und vendor-neutrales Bündel** aus Versionen, prüfbaren Quellartefakten, abgeleiteten Views und expliziten Nicht-Entscheidbarkeiten ausgeben. Die P08-Detached-Audit-Garantien werden nicht durch ein zweites P10-Auditregime ersetzt; P10 archiviert/transportiert die unveränderten P08-Refs und referenziert gegebenenfalls den P08-Offline-Verifier.

### Pflichtinventar
- `export-bundle.json` mit Schema-Version, Bundle-ID, Erzeugungszeit, Source-Report-Ref/sha256, P04 GateDecision-Ref, P08 Evidence-Batch-Ref, P09 Handoff-Refs (optional), Scope/Run/Baseline, Manifest-Ref, `artifacts[]`, `losses[]`, `redaction_policy`, `completeness_state`, `verify_instructions`, `valid_at`, `revalidation_required_at`.
- Artifacts mit `path`, `media_type`, `size_bytes`, `sha256`, `role`, `is_authoritative`, `privacy_classification`. Alle Manifestpfade relativ, normalisiert und ohne `..`, absolute Pfade, Symlinks oder doppelte Zielnamen; Bytes-Hashes werden nach Export erneut berechnet.
- Original JSON Report / Gate Decision / Evidence Manifest nur wenn Zugang/Richtlinie erlaubt; falls Proof nicht exportiert werden darf, Referenz mit klarer `INCOMPLETE_EVIDENCE`-Markierung, niemals falsches Offline-PASS-Siegel.
- Format-Projektionen (JSON, SARIF, JUnit, MD, HTML) enthalten Companion-Refs, Source-Digests und deklarierte Verluste; bei fehlenden Formaten `losses` dokumentieren, keine stillen Auslassungen.
- Offline-Verifier mit semantisch festgelegter Interface-Version, Bedarf an Trust-Roots, Revocation-Zeitpunkt und Clock-Assurance. Reproduzierbarkeit der Manifest-/Hash-Prüfung bedeutet **nicht**, dass eine alte Signatur später gültig bleibt.

### Atomic export
Erstellung in geschütztem temporärem Root, vollständiges Inventar und Redaction validieren, checksummenbinden, atomare Veröffentlichung (sofern Host FS unterstützt); Crash/Disk-full ⇒ kein halbfertiges Paket als `COMPLETE` anbieten. Kein automatisches öffentliches Hochladen.

### Portability matrix
Filesystem/stdout muss ohne API funktionieren; optionale ZIP/TAR oder beliebige Transport-Applikationen sind nur Containerformate. Export ist nicht an eine proprietäre Dateiendung, sign-in, Third-Party Viewer oder Storage-Backend gebunden. Universelle UTF-8/JSON-Schemas und Report-Refs sind unverzichtbar.

### Negative cases
Bundle meldet Complete obwohl Evidence ausgelassen, absolute Pfade, Case-folding-Kollision, path traversal, falscher Artefakt-Digest, verschwiegenes Redaction, fehlende Trust-Frischeinformation, nur Vendor-URL ohne lokale Prüfgrundlage.
