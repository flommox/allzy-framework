# CONTEXT.md — Synthetic package-access

## Authority and Phase Boundary
Source: snapshot-genesis; P05 plan revision 1.

## Package Context
package-access owns slice-permission; all other scopes are consumption-only.

## Canonical Invariants
Permission checks are mandatory for owned resources.

## Primary Contracts
slice-permission — synthetic authorization requirement; source digest sha256 placeholder appears only in fixture metadata.

## Supporting Contracts
None.

## Work Unit Context Map
unit-access → slice-permission; Completion signal: signal-access; Test: test-access.

## Source Manifest
project-demo / snapshot-genesis / slice-permission / P05 revision 1.
