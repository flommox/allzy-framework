# AGENTS.md — derived illustrative work brief

Source: 09_Adoption/Examples/Full/BRIEF.md SHA-256 7f44da7f23530d63ccd655522b0dccd7e29e33326896bf575644dea9f4ed3835. Unit: example.yy04.full.u2 SHA-256 88f161cc872d3a6e0a1b4966aaeea9e5900476c82474b65606263398a880e7d7.
Route: FULL; baseline 04c2e8e464fbeb760a88bff872562ad2cba8dfb91925ad4b07177931edc3fe38; graph f375cffbb037e663ca887f77a06d51ac66726d5aed1d053e8284cda33c5c570d.

Synthetic only; no actual access, tool execution, egress, stage approval or acceptance grant.
Candidate write scope: src/export-service.example.
Read only supplied current contract/baseline and separately authorized context.
Prerequisites: U1. Required predecessor acceptance must be real and current before execution.
Non-goals: No external effects, production data, unrelated changes, deployment or privilege escalation.

Acceptance criteria:
- C1: Exact permitted request/recipient/version yields a scoped candidate only.
- C2: Denied, revoked, stale, mismatched and unknown grants disclose no protected data.
- C3: Policy and service version mismatch stops; v1 compatibility or explicit rejection matches accepted migration.

Stop on stale baseline, missing authority, scope conflict or insufficient context. Return actual pre/postimages, observations or NOT_RUN, deviations and recovery. No self-issued final acceptance.
Recovery: Quarantine affected staged result, stop export; rollback only scoped interface/candidate after guard, preserve unrelated changes; reconcile unknown external effects.
Actual execution: NOT_RUN.
