# shadcn reference checks

Library: `shadcn`. Run from the repository root with `tools/validation/.venv/bin/python`.

- `node tools/shadcn/check-reference.mjs`: normal 51 semantic-gate counterexamples, 41 completeness tests, family-specific SCXML/HTML cases and actual pinned React SSR checks.
- `python tools/shadcn/check-semantic-batch.py`: normal component gate for every migrated family. It records deliberate current coverage bindings and preserves replaced records; use the virtualenv interpreter.
- `python tools/shadcn/audit-completion.py`: independent frozen-source/API/native/semantic/runtime evidence acceptance. It also runs `audit-semantic-completion.py`.
- `python tools/shadcn/audit-semantic-completion.py`: all69 canonical part/fixture/token/import owners and exact final browser-input receipt. A normal rerun verifies hashes and never fabricates a browser execution.
- `python tools/shadcn/audit-domain-coupling.py`: narrow known source-identity scan. Zero findings alone is insufficient for semantic acceptance.

`semantic-*-browser.js` runs through BrowserOS neo using native actions and read-only actual layout/semantics. Larger groups can use their documented `requestedFamilies` selection so the same cases fit the tool time limit. ContextMenu first uses `semantic-menu-context-setup.js` and an actual native right-click. The final all69 replay and exact input receipt are in `libraries/shadcn/validation/semantic-final-runtime-{replay,bindings}.json`. `--capture-runtime` is an explicit, one-time receipt after real replay; it is not a validation shortcut or normal rerun option.

Author helpers preserve original specimens under `figma/`, require explicit revision of complete components and write readable leading domain artifacts. Original Figma files, screenshots and source snapshots are evidence; they are not runtime part identities. Shared helpers avoid per-component copies of import/export logic. A completed bounded reference keeps `release:false`.
