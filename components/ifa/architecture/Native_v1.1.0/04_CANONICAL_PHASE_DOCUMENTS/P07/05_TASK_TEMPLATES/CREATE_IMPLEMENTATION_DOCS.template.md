# IMPLEMENTATION_DOCS_CREATION — neutral external-agent assignment

> TEMPLATE ONLY. Do not execute in IFA. Source files and hashes must be inserted by the trusted P04 renderer from a current approved P05/P06 snapshot.

## Task
Produce the three model-independent canonical implementation documents for exactly the specified existing package: `AGENTS.md`, `CONTEXT.md`, and `ACCEPTANCE.md`. Use ONLY approved attached Yin/Yang/plan inputs. No code execution, no new work units, no invention of product intent, no change to frozen ownership, package, scope, prerequisites, test requirements, or completion signals.

## Inputs
- project/package/source snapshot and P05 plan revision from signed/checksummed task manifest
- complete approved P06 specification (Yin/Yang modes and authorized scope)
- approved package/work-unit plan, contract slices, source manifest and authority rules
- prerequisite handoffs and source-backed acceptance references

## Required outputs
1. `AGENTS.md` — all frozen work units, boundaries, prerequisites, 1-unit coding selection rule
2. `CONTEXT.md` — minimal complete owner/contract slices and source hash manifest, with unresolved sources explicitly shown
3. `ACCEPTANCE.md` — package + each unit's test/signal/DoD checks backed by approved sources; do not claim tests have run

Output as three separate UTF-8 files OR exactly three logical `## FILE:` sections with no fourth canonical payload. External transport manifest may be supplied separately. Preserve source IDs and exact work-unit membership; any missing source or conflict must be reported as a blocker rather than guessed.

## End condition
Return only the three canonical docs and any explicitly requested outer transport manifest. Do not mark Gate B as approved; the importing application and an authorized human reviewer perform that decision.
