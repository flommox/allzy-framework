<div align="center">

<h1 align="center">Allzy Framework</h1>

<p align="center"><strong>Specification-first engineering for humans and AI agents — from intent to verified change.</strong></p>

<p align="center">
  <code>Yin/Yang Contracts</code>
  <code>Deterministic Context</code>
  <code>Adaptive Workflows</code>
  <code>Evidence-based Acceptance</code>
</p>

<p align="center">
  <strong><a href="./overview/README.md">Overview</a></strong> •
  <strong><a href="./QUICKSTART.md">Quickstart</a></strong> •
  <strong><a href="./methodology/README.md">Methodology</a></strong> •
  <strong><a href="./contracts/README.md">Contracts</a></strong> •
  <strong><a href="./adoption/README.md">Adoption</a></strong>
</p>

<p align="center">
  <strong><a href="./components/README.md">Components</a></strong> •
  <strong><a href="./verification/README.md">Verification</a></strong> •
  <strong><a href="./adoption/templates/README.md">Templates</a></strong> •
  <strong><a href="./adoption/examples/README.md">Examples</a></strong>
</p>

<p align="center">
  <strong><a href="https://notebook.google.com/notebook/dccff5d3-9ef2-417a-82b8-bbfa0e8f2a68">NotebookLM</a></strong> •
  <strong><a href="https://github.com/flommox/allzy-prism-library">Prism Library</a></strong>
</p>

</div>

<hr />

Allzy Framework is an independent, specification-first engineering methodology for turning an idea or a requested change into clear intent, testable technical obligations, scoped execution and verifiable results. It reduces guesswork through explicit authority, exact source identities, deterministic dependency selection and risk-appropriate verification. It works with ordinary project files and tools; no particular AI model, host, language, framework application or paid service is required.

## Start Here

| If you want to… | Start with |
|---|---|
| Understand the framework and its terminology | [Overview](overview/README.md) · [Glossary](GLOSSARY.md) |
| Apply it to a new or existing project | [Quickstart](QUICKSTART.md) · [Choose an adoption package](adoption/packages/README.md) |
| Give a scoped task to an AI agent | [Agent instructions](AGENTS.md) · [Operational prompts](adoption/prompts/README.md) |
| Define a feature or change contract | [Yin/Yang](contracts/yin-and-yang/yin-yang-contracts.md) · [Templates](adoption/templates/README.md) |
| Review results or integrate parallel work | [Verification](verification/README.md) · [Execution](methodology/execution/README.md) |
| Explore advanced optional components | [Framework Memory, IFA and YYSCC](components/README.md) |

## How It Works

Yin captures intent, outcomes and boundaries. Yang captures the obligations that realize them. They are complementary logical views, not two mandatory files. The context/dependency graph identifies the applicable sources; scoped work units bind the actual task to those sources. Evidence and acceptance are explicit and separate from execution.

```mermaid
flowchart LR
    A[Intent / Yin] --> B[Technical contract / Yang]
    B --> C[Context and scope]
    C --> D[Authorized execution]
    D --> E[Evidence and verification]
    E --> F[Acceptance and maintenance]
    F -->|Governed change| A
```

This is a conceptual view, not a mandatory sequential execution order. Logical outcomes may be reused from already accepted sources. The applicable [adaptive lifecycle](methodology/adaptive-workflows/adaptive-lifecycle.md) governs readiness, dependencies and route selection.

### Choose the smallest sufficient route

| Route | Typical fit | Starter |
|---|---|---|
| Direct | Resolved, reversible, low-risk work that does not change normative behavior | [Direct](adoption/packages/Direct/README.md) |
| Compact | Bounded new or changed behavior with known dependencies and a clear oracle | [Compact](adoption/packages/Compact/README.md) |
| Full | Material uncertainty, shared contracts, security, migration or difficult recovery | [Full](adoption/packages/Full/README.md) |

Human, AI-assisted and agentic execution share the same obligations. A stronger selected native profile may raise the minimum route; a larger route cannot cure missing authorization.

## Repository Structure

| Area | Purpose | Start with |
|---|---|---|
| [`overview/`](overview/) | Concepts, architecture map and adoption paths | [Overview](overview/README.md) |
| [`core/`](core/) | Universal principles, governance and rights | [Core](core/README.md) |
| [`methodology/`](methodology/) | Lifecycle, context engineering, work allocation and maintenance | [Methodology](methodology/README.md) |
| [`contracts/`](contracts/) | Yin/Yang, metadata graph, exchange contracts and schemas | [Contracts](contracts/README.md) |
| [`components/`](components/) | Optional native Framework Memory, IFA and YYSCC specifications | [Components](components/README.md) |
| [`verification/`](verification/) | Evidence, responsibility, integration and acceptance | [Verification](verification/README.md) |
| [`adoption/`](adoption/) | Prompts, templates, starter packages, examples, skills and adapters | [Adoption](adoption/README.md) |
| [`release/`](release/) | Authority, compatibility, traceability and release integrity | [Release](release/README.md) |
| [`tools/`](tools/) | Offline documentary verification | [Verification tools](tools/README.md) |

## Optional Components

| Component | Native version | Purpose |
|---|---|---|
| [Framework Memory](components/framework-memory/README.md) | 1.2.0 | Governed capture, retrieval, reconciliation and durable project context |
| [IFA](components/ifa/README.md) | 1.1.0 | Native specification-to-implementation workflow and gates |
| [YYSCC](components/yyscc/README.md) | 1.0.0 | Native specification/code conformance and evidence contracts |

The native documents are included as versioned architecture references. They are not installed runtime components or certified software. Their original stricter obligations remain applicable when their native profiles are selected.

## What This Repository Is — and Is Not

- A complete local documentary edition of the selected independent architecture, including operational adoption material and precise contracts.
- Not a production application, hosted service, website build, AI training dataset or claim of native runtime conformance.
- Navigation pages, examples and generated prompts help apply the specifications; they do not amend normative requirements.

## Related Resources

[Prism Library](https://github.com/flommox/allzy-prism-library) is a separate companion reference for models, harnesses, providers and platforms. It is not required by Allzy Framework. The website is separate from this edition.

### NotebookLM

Explore the [Allzy Framework Notebook](https://notebook.google.com/notebook/dccff5d3-9ef2-417a-82b8-bbfa0e8f2a68) in NotebookLM. Ask questions about the framework, learn its methodology, compare workflows, and find relevant prompts, templates and adoption resources.

NotebookLM is an optional AI-powered companion. The repository remains the authoritative source for framework specifications and contracts.

## Release, License and AI Use

**Local documentary edition:** `1.0.0-yy09.2` · architecture `1.0.0` · 2026-12-14. See [release notes](release/local-release.md), [changelog](CHANGELOG.md) and [verification tools](tools/README.md). Native runtime and remote CI are **NOT_RUN**. This archive is not an activated public grant.

The prepared [source-available license](LICENSE.md) permits human and agentic application, including commercial use and retrieval, once authorized for the exact covered release; training rights are reserved. It is not an OSI open-source license. [AI policy](ai.txt) · [Native distribution boundary](core/licensing/native-distribution-boundary.md) · [Publication procedure](release/publication-gate.md).

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Citation](CITATION.cff) · [Machine-readable navigation](llms.txt).
