# IMPLEMENTATION_DOCS_REPAIR — neutral external-agent assignment

> TEMPLATE ONLY. Do not run in IFA.

Correct **only** the document payloads listed in the attached source-bound repair manifest. Keep every approved P05/P06 input immutable and do not change unrelated already accepted document sections. Use the original attempt and finding IDs as immutable context, create a NEW attempt for the corrected return, provide exact logical paths and reveal any source contradictions as `UNRESOLVED`. No code, no newly invented Work Units, no reinterpreted acceptance criteria, no automatic approval.

## Inputs
- original return bytes + hashes
- current approved source snapshots and original approved work-unit plan
- machine-readable findings with check IDs and precise affected scope
- allowed-change and forbidden-change lists

## Required output
Three canonical Docs in a coherent candidate revision (or explicitly declared partial return for staged repair), plus an outer manifest with references and hashes. DO NOT mark runtime tests as already passed.
