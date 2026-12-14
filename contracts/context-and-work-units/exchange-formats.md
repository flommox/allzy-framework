# Execution exchanges — v1.0.2
The nine active optional YY02 execution schemas in the [YY02 schema bundle](../schemas/YY02/README.md) are byte-identical to the published YY02 v1.0.1 family `urn:yy:execution:1.0.1:*`. The six active YY01 v1.0.1 schemas in the [YY01 schema bundle](../schemas/YY01/README.md) remain unchanged. The six old YY01 schemas and original YY02 v1.0.0 wire family are historical only. Do not select by filename alone. No implicit cast or unreviewed same-ID edit.

| Active schema | Responsibility |
|---|---|
| context-package | closure, provenance, source/delivery identities and disclosure |
| work-plan | work-unit revisions, obligations, coverage, dependencies |
| allocation-decision | qualified executor and bounded selection |
| instruction-bundle | derived instructions and native profile guards |
| execution-return | candidate and actual result/evidence references |
| integration-receipt | transaction, pre/postimage and acceptance/replay |
| checkpoint | resumable derived state and actual effects |
| memory-decision | lifecycle, review and native evidence refs |
| measurement-record | comparable actual observations |

The historical `Reference/Schemas` source bundle contains eight supplemental synthetic fixture models (`urn:yy:exec:schema:*:v1`), **not active exchange contracts**. Their respective purposes map to the above context-package, allocation-decision, instruction-bundle, execution-return, checkpoint, integration-receipt, memory-decision, measurement-record; work-plan remains independently required as applicable. Their additional illustrative fields are semantic obligations or references, not required wire additions. Any adapter must retain exact native payload and original schema identity, map explicitly, validate the active shape and actual semantic predicates, and preserve nonmapped evidence. No claim of lossless conversion. Schema validity cannot authorize or prove execution. Generic manual representation is valid; native component formats and stricter gates prevail. Resolve local schema registry only; reject duplicate JSON keys/ambiguous encoding, unsupported required extensions and stale pins. Deterministic reference serialization is not a substitute for native YYSCC JCS.

Read the [revision reconciliation](../../release/change-history/yy02-revision-reconciliation.md), [execution guide](../../methodology/execution/README.md) and [Memory integration](../../components/framework-memory/integration/README.md) before adopting any format.
