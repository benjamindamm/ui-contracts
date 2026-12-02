# Vorhandene Komponenten auswählen

**Bibliothek und fachliche Fakten übergeben; der Prüfer liefert eine aktuelle, begrenzte Auswahl.** Keine UI-/Browserfreigabe. Keine allgemeine Optionsgrenze: die Policy der gewählten Bibliothek führt.

## Normaler Aufruf

```sh
tools/validation/.venv/bin/python tools/ux/choose.py \
  --library ID --context KONTEXT.json --output .runtime/NEUER_LAUF/selection.json
```

`ID` und Pfade ersetzen. Kontext: ausdrücklich dieselbe Bibliothek, tatsächliche Optionen mit eindeutigen Schlüsseln/Labels und die Fakten `fixedValuesRequired`, `queryEditingAllowed`, `selectedLabelEditingAllowed`, `filteringProviderAvailable`; `searchExplicitlyRequired` darf unbekannt/null sein. Fehlende Fakten bleiben unbekannt.

Der neue Vollbericht liegt separat; seine SHA-256 steht in der kurzen Konsolenausgabe. Dort stehen bereits tatsächliche Policyinputs, Originalentscheidung samt Kandidatenbefunden, Nachweisstatus, Quellbindungen und Prüfgrenzen. Zunächst diese Kurzansicht verwenden. Vollbericht oder minifizierte DMN-Datei nur bei konkreter Beleg-/Konfliktfrage nachladen. Die Kurzansicht projiziert Ergebnisse, sie entscheidet nicht selbst.

Nur neue Berichtspfade unter `.runtime/` oder einem temporären Arbeitsordner nutzen. Quellen und `docs/research/` sind für `--output` geschützt; fertige Studienbelege erst danach archivieren. Bestehende Dateien werden nicht überschrieben.

`release:false` und `targetValidationRequired:true` bleiben sichtbar. `verified-limited` gilt nur für die ausgeführten Quell-/Contractfälle. Browser, Fokus, Scrollen und reale Assistenzbedienung bleiben separat. Fehler sind keine Empfehlung; fehlende Runtime ist blockiert.

## Nur bei Bedarf

- [Einzelne Belegwerte lesen](EVIDENCE.md) statt gesamten Bericht laden.
- [Status und unterstützte Profile](PROFILES.md).
- [Policy und Quellen ändern/klären](POLICY.md).
- [Runtime einrichten oder reparieren](RUNTIME.md).
- [Regressionen](REGRESSIONS.md), [reale Webprüfung](../web/README.md).

Nur Fähigkeiten prüfen, ohne Policywahl: `tools/validation/.venv/bin/python tools/ux/check.py --library ID --output .runtime/NEUER_LAUF/capabilities.json`.
