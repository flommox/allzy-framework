# AGENTS.md — derived illustrative work brief

Source: 09_Adoption/Examples/Compact/BRIEF.md SHA-256 c81de4f5366cca28333adcd87cfb0c744bb3fbe2de651ec2093fb81b0835e988. Unit: example.yy04.compact.u1 SHA-256 074ba95ded1d8d01933657244433710a293f284dede3d923b7d651159db302b3.
Route: COMPACT; baseline c942169166641717277a919be6ac4c24bac4d598f7288b5d53a70fa1e8dfe54e; graph ae619a5d688003ca216372ad04ff04f1f81fa9c46b9a0252ee3306ab8b16d554.

Synthetic only; no actual access, tool execution, egress, stage approval or acceptance grant.
Candidate write scope: src/title.example.
Read only supplied current contract/baseline and separately authorized context.
Prerequisites: none. Required predecessor acceptance must be real and current before execution.
Non-goals: No external effects, production data, unrelated changes, deployment or privilege escalation.

Acceptance criteria:
- C1: Input "  hello  " returns "hello".
- C2: Whitespace-only input returns invalid-title; no side effects.
- C3: Interior whitespace remains unchanged.

Stop on stale baseline, missing authority, scope conflict or insufficient context. Return actual pre/postimages, observations or NOT_RUN, deviations and recovery. No self-issued final acceptance.
Recovery: Discard isolated candidate; preserve prior unrelated behavior.
Actual execution: NOT_RUN.
