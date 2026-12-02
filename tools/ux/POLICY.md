# Policy, Eingabefakten und Originalquellen

Nur bei Policyänderung, fehlenden Fakten oder Konflikt lesen. Operativer Start: [README](README.md).

Die Bedingungen stehen weiterhin in der führenden `selection-policy.dmn`. Python prüft Fakten, Quellen und Nachweisstatus und übergibt sie an die Originalengine; es führt keine zweite eigene Rankinglogik.

```sh
tools/validation/.venv/bin/python tools/ux/choose.py \
  --library example --context tools/ux/contexts/fixed-three.json
```

Die Kontextdatei benennt die Bibliothek, tatsächliche Optionen und vier explizite Fakten: feste Werte gefordert, temporäre Suche erlaubt, direkte Bearbeitung des gewählten Labels erlaubt sowie Filterprovider vorhanden. Fehlende Fakten sind unbekannt und führen zu `needs-clarification`; Freitext-Schreibhilfe fällt ausserhalb der festen Auswahlpolicy. Ein Provider-Fakt ist eine deklarierte Kontextvoraussetzung, kein Nachweis einer erzeugten Implementierung.

Im example-Profil ist >15 eine ausdrückliche Produkt-/Studienregel. Der Runner berechnet die Optionsanzahl aus der tatsächlichen Liste. Er erfindet keine allgemeine UX-Grenze und keine geografische Priorität. Gleichlautende Vorwahlen dürfen verschiedene Länderschlüssel behalten.


`library.json` bindet die Policy und das Fähigkeitsschema; jede `component.json` ihr `ux.json` mit Fähigkeiten, Quellhashes und Prüfprofil. JSON-/Prüfprofile sind Projektkonventionen, kein universeller UX-Standard. Originalquellen führen. Ein bestehender Report kann Originalstellen erschliessen, ersetzt aber keinen frischen Prüflauf.

Bibliotheksstruktur prüfen: `tools/validation/.venv/bin/python tools/libraries/check.py --library ID`. Nur vorbereiten, nicht entscheiden: `tools/validation/.venv/bin/python tools/ux/choose.py --library ID --context DATEI --prepare-only`.
