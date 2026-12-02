# Contract-Autorenarbeit

Bibliotheks-ID aus dem Auftrag wählen. Zuerst nur `libraries/<id>/library.json` und betroffene `components/<name>/component.json` lesen. `tools/libraries/manage.py list` entdeckt Bibliotheken, `init ID` legt eine leere an. Keine Tokens, Semantik oder Prüffreigaben aus `example` automatisch erben.

Neue/migrierte Komponenten folgen der Komponentenordner-Konvention in `libraries/README.md` des gewählten Repositorys; `tools/libraries/check_layout.py --library ID` prüft die Ablage. Bibliotheksweite Tokens liegen am Root, Assets unter `assets/`, Komponenten unter `components/`. Verweise vom bindenden Dokument auflösen.

Nur die bearbeitete Domäne laden:

| Aufgabe | Arbeitskarte |
| --- | --- |
| Öffentliche API, Events, Teile | [Interface / CEM](domains/interface.md) |
| Tokens, Layout, Fonts, Zustandsoptik | [Visual / DTCG–CSS](domains/visual.md) |
| Zustände, Guards, Lifecycle | [Behavior / SCXML](domains/behavior.md) |
| Semantik, Fokus, Bedienmuster | [Accessibility / HTML–ARIA](domains/accessibility.md) |

Bei gemeinsamen Identitäten/Komposition die [Bindungsregeln](authoring/bindings.md) nachladen. Wiederverwendbare Layouts mit gemeinsamen UX-Regeln gehören in `patterns/<name>/` der gewählten Bibliothek; Pattern-Konvention und verwendete Komponentenquellen dort verlinken.

`component.json`, `accessibility.rules.json` und Bindungssyntax sind eigene Entwürfe. Unvollständige Importe über [Rückweg](reverse.md) und [Draftcheck](completeness.md) führen; fehlende Domänen bleiben `draft`. Für neue Ziele prüfen, ob ausführbarer Adapter und Abnahme existieren. [Prüfauswahl](validation.md) und beim Abschluss [Gesamtabgleich](integration-review.md) nutzen.

Repository bei unklarem Arbeitsverzeichnis anhand `tools/validation/check.py`, `tools/validation/profile.json` und `libraries/` finden; alte Checkouts können `components/library.json` führen. Fehlende Voraussetzungen konkret melden, keinen zweiten Quelldatenbestand erfinden.
