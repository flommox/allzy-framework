# Using the Framework

[Overview](README.md) · [Quickstart](../QUICKSTART.md) · [Adoption](../adoption/README.md)

## Choose your starting situation

| Situation | First action | Evidence before proceeding |
|---|---|---|
| New idea | State desired outcome, users and exclusions; derive only needed technical obligations | Authorized intent and route facts |
| Existing system | Inspect the actual source and accepted contract before changing anything | Exact baseline, affected behavior and dependency closure |
| Bug or maintenance request | Triage the discrepancy between intended and observed behavior | Reproducible finding or explicitly documented unknown; scoped change |
| Multi-agent implementation | Allocate bounded units from a reviewed scope | Non-overlapping writes or explicit dependency coordination; recovery and integration plan |
| Independent verification | Select evidence criteria and examine actual candidate and integration state | Scope-bound observations; no inference of PASS from planned tests |

## Three worked entry paths

**Direct:** use the [Direct starter](../adoption/packages/Direct/README.md) for a resolved low-risk task. Reference the current accepted behavior and targeted oracle; record the actual change and check. If the task changes a shared contract or exposes uncertainty, reclassify the route.

**Compact:** use the [Compact starter](../adoption/packages/Compact/README.md) for a bounded behavior change. Bind intent to technical obligations, expected and prohibited results, failure cases and recovery. Use the same brief manually or in a scoped agent task.

**Full:** use the [Full starter](../adoption/packages/Full/README.md) for material risk, shared behavior or difficult recovery. Establish dependency closure, work allocation, separate candidate review, guarded integration and final acceptance. Apply additional selected native gates without substitution.

The [worked examples](../adoption/examples/README.md) illustrate these paths; their results are not production evidence. For AI-assisted use, [operational prompts](../adoption/prompts/README.md) are optional projections of the same obligations, not alternative authorities.
