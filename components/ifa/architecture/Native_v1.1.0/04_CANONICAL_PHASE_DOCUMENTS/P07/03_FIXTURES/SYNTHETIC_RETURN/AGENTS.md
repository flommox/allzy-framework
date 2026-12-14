# AGENTS.md — Synthetic package-access

## Package Identity
package-access · project-demo · snapshot-genesis

## Execution Boundary
Primary: slice-permission. Supporting: none. Guard: none. Must Not Change: source authorization boundary.

## Package Prerequisites
None according to approved example.

## Work Unit Manifest
unit-access — Authorization policy. Consumes: none. Provides: none. Completion signal: signal-access. Required test: test-access.

## Work Unit Selection Rule
Implement exactly one explicitly selected work unit per coding invocation; no implicit execution of other units.

## Source / Authority Rule
Source snapshot snapshot-genesis; P05/P06 approved input required.

## Package Completion Rule
The package is complete only after required tests and signal evidence are available.
