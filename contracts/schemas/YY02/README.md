# YY02 exchange envelopes v1.0.0

Optional JSON Schema Draft 2020-12 serialization. These nine envelopes extend, not supersede, the six exact YY01 schemas in the adjacent [YY01 schema bundle](../YY01/README.md). `work-plan` embeds the native YY01 work-unit and `execution-return` embeds YY01 evidence-record through their exact URN identifiers. Register both schema families locally; no network fetch is necessary. A semantic/version change requires an explicit migration. An unknown required property is rejected, not silently ignored.

| Envelope | Owner and meaning |
|---|---|
| context-package | YY-E01; selected recipient-specific derived view |
| work-plan | YY-E02/E04; approved unit inventory, coverage and prerequisite ordering |
| allocation-decision | YY-E02; capability/permission gate before cost |
| instruction-bundle | YY-E03; content and authority pins, not host activation |
| execution-return | YY-E04; actual candidate outputs and observed evidence |
| integration-receipt | YY-E04; guarded acceptance and replay |
| checkpoint | YY-E05; derived in-flight state, no authority or memory promotion |
| memory-decision | YY-MEM02; logical authorization/review evidence, no storage API |
| measurement-record | YY-E05; optional observation or explicitly labeled estimate |

Shape checks alone do not prove source truth, sufficient context, review authorization, actual host permissions, real evidence or native gate acceptance. All fields with a pin are exact ID/revision/SHA-256 references verified against authorized actual bytes. Nullable fields mean unknown/absent (not zero, not success). `READY`, `ALLOW`, `ACCEPTED` and similar values require the respective normative predicates; reference fixtures are synthetic and not security enforcement. Do not equate any envelope with a native IFA/YYSCC/Memory schema or replace the original component statuses. Native one-unit invocation, gates, activation and tests remain separately governed.

The native IFA projection branch structurally enforces external AI authorship, exactly three ordered logical files and at least two gate references. It does not authenticate the actor, actual Gate A/B reports or transport bytes; native verification is mandatory. The YY02 serialization is not a JCS implementation and cannot replace YYSCC's RFC 8785 lock.

YY02 v1.0.2 carries these nine schemas byte-identically. See [exchange formats](../../context-and-work-units/exchange-formats.md) and [YY02 reconciliation](../../../release/change-history/yy02-revision-reconciliation.md). The historical Reference/Schemas bundle is not an alternative active wire family.
