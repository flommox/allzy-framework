# AGENTS.md — derived illustrative work brief

Source: 09_Adoption/Examples/Direct/BRIEF.md SHA-256 bb4b0c4f3e0f8e79abfdd987596ae0247595734bb9f004e557a8f6a0236ec13f. Unit: example.yy04.direct.u1 SHA-256 4e4515804e05d511fc39e4851f07c3285d585c925222566f575e02a50a73d870.
Route: DIRECT; baseline e210400c0824ea9c0f82b91f65d4aceba0e975aae9988e929f602d0bb4b4b0f2; graph 90b19786cf10118f1dcf29218f362a7d5032539b43f49bd6c3bde9718a65c8f6.

Synthetic only; no actual access, tool execution, egress, stage approval or acceptance grant.
Candidate write scope: src/help-text.example.
Read only supplied current contract/baseline and separately authorized context.
Prerequisites: none. Required predecessor acceptance must be real and current before execution.
Non-goals: No external effects, production data, unrelated changes, deployment or privilege escalation.

Acceptance criteria:
- C1: The help text equals Usage: report.
- C2: Previously accepted flags, exit behavior and other output remain unchanged.

Stop on stale baseline, missing authority, scope conflict or insufficient context. Return actual pre/postimages, observations or NOT_RUN, deviations and recovery. No self-issued final acceptance.
Recovery: Discard isolated candidate; retain original text and verify prior output.
Actual execution: NOT_RUN.
