# shadcn reference checks

Library: `shadcn`. Run from the repository root with `tools/validation/.venv/bin/python`.

- `node tools/shadcn/check-reference.mjs`: normal 51 semantic-gate counterexamples, 41 completeness tests, family-specific SCXML/HTML cases and actual pinned React SSR checks.
- `python tools/shadcn/check-semantic-batch.py`: normal component gate for every migrated family. It records deliberate current coverage bindings and preserves replaced records; use the virtualenv interpreter.
- `python tools/shadcn/audit-completion.py`: independent frozen-source/API/native/semantic/runtime evidence acceptance. It also runs `audit-semantic-completion.py`.
- `python tools/shadcn/audit-semantic-completion.py`: all69 canonical part/fixture/token/import owners and exact final browser-input receipt. A normal rerun verifies hashes and never fabricates a browser execution.
- `python tools/shadcn/audit-domain-coupling.py`: narrow known source-identity scan. Zero findings alone is insufficient for semantic acceptance.

`semantic-*-browser.js` runs through BrowserOS neo using native actions and read-only actual layout/semantics. Larger groups can use their documented `requestedFamilies` selection so the same cases fit the tool time limit. ContextMenu first uses `semantic-menu-context-setup.js` and an actual native right-click. The final all69 replay and exact input receipt are in `libraries/shadcn/validation/semantic-final-runtime-{replay,bindings}.json`. `--capture-runtime` is an explicit, one-time receipt after real replay; it is not a validation shortcut or normal rerun option.

Author helpers preserve original specimens under `figma/`, require explicit revision of complete components and write readable leading domain artifacts. Original Figma files, screenshots and source snapshots are evidence; they are not runtime part identities. Shared helpers avoid per-component copies of import/export logic. A completed bounded reference keeps `release:false`.

## Lebenszyklus und Schreibwirkung

- **Normale Prüfer:** `check-reference.mjs`, `audit-*.py` und die aktuellen Browserfallskripte. Sie belegen jeweils ihren benannten Umfang; vor einem Lauf Ausgabe-/Receiptpfade prüfen.
- **Autorenhelfer:** `author-semantic-*.py`, `semantic_author.py`, `coverage.py`, Projektions-/React-Lab-Generatoren und ihre internen Module. Sie erzeugen oder ändern Bibliotheks-/Appdateien und sind kein allgemeiner Consumer-Einstieg. Nur für den konkret beauftragten Bereich ausführen.
- **Verbleibende Migrationshelfer:** `promote-semantic.py`, `extend-semantic-*.py`, `pin-supplementary-primitives.py` und `archive-semantic-reviews.py`. Nur für einen belegten aktuellen Zweck verwenden, nicht allein zur Wiederholung alter Transformationen.
- **`check-semantic-batch.py`:** trotz Checknamen schreibt er bewusst aktuelle Coveragebindungen und archiviert ersetzte Records. Keine rein lesende Schnellprüfung.

Für eine Migration zuerst Aufrufer, betroffene Manifeste, historische Werkzeughashes und Wiederherstellung prüfen. Fehlende Erwähnung im README beweist nicht, dass eine Datei ungenutzt ist. [Werkzeugkatalog](../README.md).

Die 13 nicht-semantischen Autoren, ihr alter Helper `specific.py` und zwei abgeschlossene Einmalmigrationen wurden nach unabhängiger Prüfung und isolierter Referenz-/Abschlussprüfung entfernt. `coverage.py` bleibt aktive gemeinsame Infrastruktur. [Entfernungsgründe](../../archives/RETENTION.md).

## Zusätzlicher Originalquellenabgleich

- `node tools/shadcn/audit-figma-source.mjs --output NEUER_BELEG.json`: Originalexport neu lesen; Masterinventar, Musterreferenzen, Beobachtungsfelder und strukturierte Trace-Messungen pro Familie prüfen. Vorhandene Belege und Bibliotheksdateien werden nicht überschrieben.
- `python3 tools/shadcn/audit-website-source.py --captures CAPTURE_ORDNER --figma-receipt NEUER_BELEG.json --output NEUER_VERGLEICH.json`: zuvor über BrowserOS erfasste Seiten einzeln gegen gepinnte Dokumentation und öffentliche Familienimports abgleichen. Kein Download und kein universeller Semantikvalidator.
- [Ausgeführter 69-Familien-Abgleich mit Methode, Einzelblättern und Grenzen](../../docs/research/analyses/SHADCN-SOURCE-CHECK-2026-12-02/README.md). Die neuen `test-source-*`-Gegenfälle gehören durch den vorhandenen Test-Glob auch zu `check-reference.mjs`.
