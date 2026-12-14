# Compact adoption template

**Template, not authority.** Use for bounded new/changed behavior within a known responsibility and risk floor. Add a concise Yin: actor, objective, motivation, workflow, boundary; Yang: input/output, expected behavior, error/edge cases, invariants and integration restrictions. Identify changed and retained clauses, affected dependency refs, one or more bounded work units with exact per-unit write scope. Review interface impact; material security/shared contract or irreversible effects require Full. State test cases and recovery for each changed obligation.

## Identity and current authority
- Project/scope ID: [stable identity]; work ID/revision: [ID/revision]; authority/decision: [exact source + digest + reviewer]; current spec/graph and code baseline: [exact IDs/digests or explicit NEW record]; applicable policy/profile and profile floor: [pins].
- Recipient/executor: [human/tool/agent, version where applicable]; actions, read/write path/resource scope, egress and allowed tool use: [explicit grants]; non-goals/prohibited actions: [list]; recovery: [restore/discard only scoped isolated candidate].
- Route facts: [authority resolved, conflicts, scope/dependency certainty, accepted intent, behavior change, reversibility, targeted evidence, security/privacy, shared owners, external state, performance/concurrency, recovery and major uncertainty]; decision/reasons: [pin]. Unknown or incompatible material authority stops affected scope; escalate if required.

## Logical obligations
| Stage | Reused/new outcome and exact witness | Remaining gap |
|---|---|---|
| Genesis | [intent, outcomes, boundaries] | [none or explicit stop] |
| Segmentation | [affected system/feature responsibility] | [gap] |
| Modularization | [stable module/submodule, dependency boundary, work slice] | [gap] |
| Specification | [Yin and Yang clauses, invariants, verification criteria] | [gap] |
| Execution | [pending until observed evidence/acceptance] | NOT_RUN until actual work |

## Required context and work authorization
- Normative refs: [exact revision and digest for intent, behavior, invariants, policy, dependency and verification]; supporting refs: [why needed, separate from authority].
- Dependency closure: [graph ID/digest, prerequisites and conflicts]; context selection/gaps/exclusions: [required authorized bytes, no secret egress, budget/overflow]; recompile on drift; no automatic memory promotion.
- Scope and permissions: [read/write/action grants; exact target/preimage; external-resource restrictions; stop on drift/conflict/denial]; non-goals: [list].
- Allocation: [qualified human/tool/model or manual equivalent; evidence of fitness, constraints, attempts and time/cost/verification reserve when used]; optional metrics only, no mandatory telemetry.

## Acceptance and return
| Criterion ID | Oracle and scope | Required evidence | Actual status |
|---|---|---|---|
| [stable criterion] | [test/review with preconditions, expected output and negative case] | [artifact/method/environment/baseline pins] | NOT_RUN |
- Actual return: [diff, pre/postimage, commands/actions actually taken, observations, deviations and gaps, checkpoint, recovery, exact evidence references]. Never claim tests from plans.
- Staged candidate and pre-commit approval: [combined candidate and independent owner/authority]; guarded integration: [transaction identity, base, CAS-equivalent guard, replay/conflict]; post-commit verification: [actual integrated state]; final acceptance: [current independent decision]. Leave unexecuted states NOT_RUN/pending in the illustrative template, not PASS.
- Native profiles: [if selected, exact original gates, source order, native record statuses and additional checks]; generic method cannot waive native requirements. Rights and private evidence remain separately qualified.
