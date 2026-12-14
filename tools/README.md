# Verification Tools

Offline static documentary checks; not native implementation tests or public authorization.

[Repository home](../README.md) · [Release](../release/README.md) · [Verification](../verification/README.md)

## Run locally

From the repository root, install the pinned verification dependencies in a dedicated environment, then run:

```sh
python -m venv .venv
# Activate the environment for your shell before continuing.
python -m pip install -r requirements-verification.txt
python tools/verify_repository.py
python tools/verify_public_edition.py
```

The first verifier checks exact native members, requirement and schema identities, references, package consistency and manifest integrity. The second independently checks Markdown anchors, package manifests, AI policy consistency, CI configuration, citation metadata and proposed license coverage. Its public qualification mode requires detached exact-member authorization; a passing static check cannot authenticate legal title.

## Boundaries

Do not change a managed manifest to hide unexpected drift. After authorized edits, regenerate exact scopes and manifests through the release process. The GitHub workflow is read-only and has not been run remotely for this local edition. See [publication procedure](../release/publication-gate.md).
