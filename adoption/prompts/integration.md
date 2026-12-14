# Integration — Operational Prompt

**Review and integrate an exact candidate under guarded authorization.**

[Prompt index](README.md) · [Applicable contract](../../verification/implementation-and-integration/yy02-execution-verification-bridge.md)

## Before Use

Supply the actual authorized scope, applicable source and baseline identities, selected native profile if any, constraints, allowed actions and intended output. Use the procedure as a supporting projection; it never replaces the applicable contract.

## Prompt

```text
Apply Allzy Framework to the following authorized task.
Inspect actual candidate returns, baseline and source pins, allowed writes, required criterion coverage and observed results. Stage the combined candidate, verify conflicts and affected consumers, and obtain the applicable exact precommit decision. Apply only under actual current commit-time authority with preimage checks and recovery. Verify actual postimages, integration and affected regressions before final acceptance. Reconcile partial or unknown effects before retry. A staged check, matching hash or prior PASS is not itself final acceptance.
Use only permitted data and tools; separate observations from assumptions and planned actions. Return actual evidence and limitations. Do not claim unexecuted tests as PASS.
```

## Output

Exact staged candidate and evidence, applicable authorization, actual transaction/postimage, postcommit observations, acceptance disposition and recovery if needed.
