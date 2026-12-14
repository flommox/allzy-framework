# External Code Return README

- Project / package / single Work Unit: `<project_id>` / `<package_id>` / `<work_unit_id>`
- Original handoff and attempt: `<handoff_id>` / `<attempt_id>`
- Source Snapshot and Code Revision: `<source_snapshot_id>` / `<implementation_revision>`
- Changed files: relative paths, create/modify/delete, baseline and target hashes, exact bytes included
- Fulfilled acceptance IDs: `<ids>`; known deviations: `<deviations>`; unresolved questions: `<questions>`
- Test evidence: actual external tool name, command, environment, source revision, exit status, timestamp, raw log/report and SHA-256
- **Truthful status:** `TEST_NOT_RUN` for unexecuted tests, not `PASS` by assertion

The IFA will import and check the submitted data only. It never executes your code or tests; the import receipt alone is never Gate C.
