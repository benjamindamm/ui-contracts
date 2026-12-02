# Navigation und Archive gezielt prüfen

Diese Werkzeuge lesen Metadaten oder führen ausdrücklich gewählte Archivoperationen aus. Keine automatische Aufnahme aller Forschungsdateien in den Agentenkontext.

| Aufgabe | Aufruf vom Repository-Stamm | Umfang |
| --- | --- | --- |
| Aktive Einstiegslinks | `python3 tools/research/navigation.py --output .runtime/NEU.json` | Inventar und ausgewählte aktive Routen; nicht alle historischen Links |
| Archivbestand finden | `python3 tools/research/catalog.py list` | Kleiner Metadatenkatalog |
| Gewählten Bestand verstehen | `python3 tools/research/catalog.py show ID` | Einstieg, Aufbewahrung und Migrationsgrenze |
| Katalog prüfen | `python3 tools/research/catalog.py verify` | Ziele/Metadaten; keine Archive entpacken |
| Alten Link auffinden | `python3 tools/research/catalog.py resolve --source DATEI --link RELATIVER_LINK` | Bekannter Kontext; Quellhash/Revision weiterhin prüfen |
| ZIPs im Git-Index verhindern | `python3 tools/research/evidence_policy.py check` | Erkennt auch force-add |
| Ein lokales ZIP bereitstellen | `python3 tools/research/evidence_policy.py restore PFAD --from-dir EXTERNER_ORDNER` | Hashprüfung; überschreibt keine abweichenden Dateien |
| Forschungsarchiv prüfen/selektiv entpacken | `python3 tools/research/run_archive.py docs/research/runs/LAUF` | Nur gewählten Lauf; Extraktion braucht explizites `--member`/`--prefix` und neues `--out` |

[Archivkatalog](../../archives/CATALOG.md) · [Forschungseinstieg](../../docs/research/README.md).

Historische Analyse-/Experimentskripte in `docs/research/` sind datierte Reproduktionsartefakte. Vor einer Wiederholung ihre Werkzeugrevision, Eingabepfade und Schreibwirkung prüfen. `build_indexes.py` ist absichtlich stillgelegt; aktuelle Indizes werden nicht mit alten festen Zählerständen überschrieben.

Die breite lokale Dateisuche lässt ausgewählte Rohbelege über `.ignore` aus. Bekannte Dateipfade bleiben zugänglich; für gezielte historische Recherche `rg --no-ignore` verwenden. Der Katalog stellt Navigationsbezüge her und garantiert weder semantische Gleichheit noch die Authentizität eines alten Nachweises.
