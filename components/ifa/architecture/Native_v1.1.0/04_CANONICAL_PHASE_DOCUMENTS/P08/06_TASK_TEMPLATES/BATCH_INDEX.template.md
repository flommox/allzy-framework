# Batch Handoff (Template)

Batch `{batch_id}` from project `{project_id}`. Every item retains independent handoff_id, source_snapshot_id, output contract, target profile, attempt and status.

Items: `{item_manifest_refs}`  Dependencies: `{dependency_edges}`. Use ONLY eligible independent items; for coding choose exactly one Work Unit per separate handoff.

Return each item with its own manifest/IDs. Partial return is never an automatic acceptance.
