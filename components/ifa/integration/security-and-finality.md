# IFA native security, evidence and finality preservation

All twelve corrected P10 v1.1 direct-owner contracts are unchanged. The following crosswalk is an interoperability guard, not a replacement of any original control. A native implementation and future native tests must apply the actual original requirements/negative oracles.

| P10 owner contract | Required guard in YY method integration |
|---|---|
| 01 Authority and threat model | Untrusted archive/text/agent output never becomes source or approval. Separate trusted local actor, project namespaces and least privilege; no remote service implied. |
| 02 Archive parser, paths, quotas | Reject traversal, absolute paths, symlink escape, special files, normalized duplicates, bomb/resource limits and invalid encodings; inert parsing; do not extract unknown archive into active repo. |
| 03 Privacy, secrets, consent | Recipient/purpose/scope-specific disclosure and consent, local-first, deny unknown or secret data, redact and bind representation, explicit remote transfer, no implicit provider substitution. |
| 04 Prompt/model injection | External fragments are data, do not interpret embedded SYSTEM/APPROVED/tool instructions or HTML active content; validate templates by actual bytes/source and permitted scope; no execution. |
| 05 Stale revision/concurrency | Current snapshot/source/gate identity, CAS/conflict detection, no blind last-write-wins; exact authorization, one native selected unit; append-only evidence history. |
| 06 Offline/adapter failure | Preserve manual import/export path, no hidden fallback/egress; unknown capacity never truncates mandatory context; preserve transport and execution distinction. |
| 07 Migration/backup/restore | Versioned migration, verify manifests/blobs/journal, restore only authorized and validated state; no fabricated restore/cleanup; preserve original data/recovery. |
| 08 UI/a11y/error recovery | Accessible and distinguishable progress, verification, approval and errors; explicit recoverable blocked states, no fake green badges or irreversible action by checkbox. |
| 09 Requirement coverage | Full original 132 requirement/40 decision ownership and 372 anchor occurrences; no duplicate owners, preserve corrected P10 authoritative anchors and exact provenance. |
| 10 Schema/interface reconciliation | Pin exact native schemas/versions/refs, offline resolver; generic records additive; unknown required field/compatibility gap blocks affected mapping. |
| 11 Negative QA/evidence | Actual mandatory security, privacy, parser, concurrency, recovery, offline, review and integration negative oracles; executed structural/reference checks distinct from native runtime NOT_RUN. |
| 12 Finality/freeze/release policy | Native documentary freeze only; public rights, app implementation/runtime, project release separate. Original approval/source locks persist, no public or runtime certification from ZIP/fixtures. |

The full private architecture archive remains in the source registry. The original clean export is public-oriented only, not rights approval. Selected original native synthetic fixtures in this **private** architecture package are used only for reproducible shape tests; they are not actual native execution evidence or licensed public templates. Private-only anchors are referenced by restricted locator and hash, not copied. YY04 reviews rights; YY05 must maintain private vs eligible projection, no accidental publication. No website development or ALLZY dependency.

The generic method has no parser, runner or agent service of its own. A native host/importer retains all original controls, including actual platform path normalization, resource bounds, fail-closed unresolved evidence, authorization and recovery. No claims of native security/runtime/a11y/restore execution are made.
