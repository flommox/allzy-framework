# Architecture

**A portable method, not a prescribed application architecture.**

[Overview](README.md) · [Core](../core/README.md) · [Contracts](../contracts/README.md)

## Responsibility map

```mermaid
flowchart TD
  A[Authorized project intent] --> Y[Yin: intent and boundaries]
  Y --> Z[Yang: technical obligations]
  Y --> G[Applicable dependency graph]
  Z --> G
  G --> W[Scoped work unit]
  W --> X[Qualified executor]
  X --> E[Observed evidence]
  E --> V[Verification and acceptance]
  V --> M[Accepted source and maintenance]
  M --> G
```

The diagram is explanatory: the five logical outcomes (Genesis, Segmentation, Modularization, Specification, Execution including verification and maintenance) may reuse accepted prior witnesses. It does not impose a new sequence or a required document per outcome.

| Concern | Contract owner | What must remain distinct |
|---|---|---|
| Intent and boundaries | [Yin/Yang](../contracts/yin-and-yang/yin-yang-contracts.md) | Proposed vs accepted intent |
| Applicable context | [Metadata graph](../contracts/metadata-graph/metadata-and-dependency-graph.md) | Actual source vs normative truth |
| Work and authority | [Work units](../methodology/segmentation-and-modularization/responsibility-and-work-units.md) | Stable module vs bounded change; grant vs instruction |
| Execution | [Execution](../methodology/execution/README.md) | Candidate vs integrated state |
| Evidence | [Verification](../verification/README.md) | Observation vs claim; integration vs acceptance |
| Continuity | [Maintenance](../methodology/maintenance/README.md) | History vs current accepted truth |

## Native profiles

Framework Memory, IFA and YYSCC are optional separately versioned reference architectures. Use their [component entry points](../components/README.md) and integration bridges. The generic method does not reduce stronger native obligations, and portable adoption packages are not replacements for native gates.

## Trust boundary

A digest binds bytes, not authority. A prompt does not grant tool permissions. Observed code is evidence of behavior, not proof of intended behavior. Model output, historical examples, and recalled memory do not become normative without the applicable acceptance process. See the [universal core](../core/principles/universal-core.md) and [governance](../core/governance/governance.md).
