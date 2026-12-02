# UX-Regressionen

Nur bei Tooländerung oder ausdrücklicher Regression lesen.

```sh
PYTHONDONTWRITEBYTECODE=1 tools/validation/.venv/bin/python -m unittest discover -s tools/libraries -p test_check.py
PYTHONDONTWRITEBYTECODE=1 tools/validation/.venv/bin/python -m unittest discover -s tools/ux -p test_ux.py
# Originalengine-Integration nur mit explizit eingerichteter Runtime:
UX_RULE_RUNTIME=/pfad/runtime tools/validation/.venv/bin/python -m unittest discover -s tools/ux -p test_dmn.py
```

Ohne Runtime werden die Integrationsfälle ausdrücklich übersprungen, nicht als bestandener Engine-Nachweis gezählt. Die anderen Fälle prüfen unter anderem falsche Suchbehauptung, falsches Profil, entfernten Membership-Guard bei ehrlich erneuerten Hashes, fremde Bibliotheksfakten, unvollständige Fakten und manipulierte Engine-JARs.

[UX-Leitlinie](../../docs/ux/AUTOCOMPLETE.md) · [Übernahme und neue Belege](../../docs/research/analyses/ACTIVE-UX-2026-10-31/README.md).
