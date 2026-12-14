# Worked examples — illustrative only

No implementation or runtime tests were carried out. The following examples demonstrate method and exchange boundaries. The synthetic compact fixture is actually validated as a document/coordination example.

## A. Direct: isolated presentation correction
Existing utility has an approved display rule: heading margin is 12px. A formatting refactor accidentally changes it to 13px. Inspect current source and known contract, verify no accessibility/semantic or layout-boundary impact, restrict write to one presentation rule, restore 12px, compare target view and relevant checks. Genesis, segment, responsibility and specification are reused; execution still requires evidence. If actual accessibility, behavior, shared styling or scope impact is unclear, stop and reclassify. `Routes/direct.json` demonstrates the decision shape using the synthetic common witness set, not actual UI evidence.

## B. Compact: small local title-normalization utility
User wants a local in-memory normalization function. One responsibility and a combined Yin/Yang document suffice. Bind exact intent/technical/verification anchors and local policy; one work unit with no external effects. Valid positive and negative oracles are specified, not performed. `Compact/` holds the materialized source fixtures, graph, work envelope, draft change and explicit NOT_RUN evidence. `Routes/compact.json` shows bounded local changed behavior. A change adding durable storage or shared API must be assessed again; Compact does not mean weaker quality.

## C. Full: cross-module export workflow
A document export feature reads user data, creates a durable artifact and delivers it asynchronously. Genesis identifies actors, intended outcome, consent, non-goals and failure behavior. Segment export policy, selection, serialization, durable job, delivery, recovery and audit. Establish responsible modules for selection, serializer, job coordination and delivery with a shared authorization/data contract; no imposed deployment pattern. Example units: define versioned shared output/error interface; implement serializer and isolated job logic in parallel only after pinned interface/policy; implement delivery after authorization and job completion semantics; integrate consent revocation, retries, deduplication, deletion and recovery tests. Full route requires trace/negative/privacy/concurrency/recovery, actual integration evidence and independent acceptance per risk. If provider limits are unknown, resolve before committing. A new export format and a storage migration are separate scoped changes. Unit completion does not prove release.

## D. Full even for a one-line change
A one-line change to an authorization predicate might grant additional access. Material security risk -> Full, even if a small model could edit it. Existing authorized full contracts may be reused; verify denied and permitted paths, tenant boundaries, affected consumers and independent acceptance. No implicit widening of permissions. `Routes/full.json` illustrates this classification (same synthetic schema scope, no real authorization test).

## E. Missing authority / contradiction
An approved Yang says reject unverified input; a later advisory conversation says accept it. Advisory memory does not override the norm. If two *active authorized* norms conflict or required source is missing, record both exact pins and affected closure; stop affected implementation, continue unrelated authorized work. Resolve by explicit decision/new lock and recheck. `Routes/blocked.json` illustrates unresolved active conflict. No source owner is invented.

## F. Selected strict component profile
An IFA project with a small local patch may use compact method reasoning, but IFA still requires its native approved stage snapshots and Gate A/B/C. Never mark them passed from a generic route. A YYSCC closed-scope check uses its original native inventory, lock, profiles and evidence. A manual project need not install either component. No new tool requirement.
