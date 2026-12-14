# Handoff Index — model-independent transport template

- Canonical package: from `P07_DOCS_TASK.json` (ID, plan revision, spec digest, work units)
- Creation instruction: `CREATE_IMPLEMENTATION_DOCS.template.md`
- Target models: list from selected profiles, each pointing to a prompt overlay path and exact format revision
- Only **one** canonical set of AGENTS/CONTEXT/ACCEPTANCE; profiles are not alternative business rules
- Export options: copy prompt + attach source files, ZIP file, approved optional external-tool adapter
- Import options: three UTF-8 files, three-section Markdown bundle, ZIP, trusted optional adapter return
- On error: import repair manifest, hand off externally, preserve attempt history
- Do not claim external delivery was acknowledged unless the external connector actually confirms it
