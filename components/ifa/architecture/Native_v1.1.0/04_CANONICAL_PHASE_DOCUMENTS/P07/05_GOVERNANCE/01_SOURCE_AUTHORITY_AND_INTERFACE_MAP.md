# P07 Governance 01 — Quellenautorität, Dateigrenzen und Schnittstellen

## Inputs
- **P00**: `02_CONTRACTS/08_IMPLEMENTATION_DOCUMENTS_AND_GATE_B.md`, Pipeline/Owner/Phaseformat
- **P03**: P03 ledger/status/approval/journal contract — unchanged; no new P03 enum values
- **P04**: prompt composition, profiles, format variants, source/trust boundary
- **P05**: P05_PACKAGE_PLAN + current human-approved plan, frozen scope and unit membership
- **P06**: current approved spec document index, coverage, Gate-A report, current reviewer approval and actual source bytes

## Outputs
- P07_DOCS_TASK -> external Docs agent; three canonical logical files returned
- P07_DOCSET_INDEX + P07_DOC_COVERAGE_MAP + P07_GATE_B_REPORT + P07_GATE_B_APPROVAL
- P07_REPAIR_REQUEST for failed review, no automatic text rewriting
- P07_CODING_HANDOFF_INDEX for P09 (one explicit Unit) after Gate B approval

## Separately owned
P08 (generic handoff batch transport), P09 (Spec-to-Code/actual evidence), P10 (security cross audit and release-claim audit). Ownership remains at P00 registry. `P07_*` schemas are P07-owned envelopes around existing P03/P05/P06 references, not substitutes for upstream schema requirements.

## Trace requirement
Every normative assertion in AGENTS/CONTEXT/ACCEPTANCE must trace to source-backed accepted P05 or P06 authority, and each P07-owner requirement maps to a normative doc and tests. No missing or newly invented 13th Owner requirement.
