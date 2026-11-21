# Portable Bibliothek mit Leseskill

```sh
python3 tools/libraries/export.py --library shadcn --out dist/exports/shadcn-2026-11-19
python3 tools/libraries/export.py --verify dist/exports/shadcn-2026-11-19
python3 -m unittest discover -s tools/libraries -p 'test_export.py'
```

Das Ziel muss neu sein. Bestehende Exporte werden nicht überschrieben. Symlinks in Quellen, Paketen oder Zielpfaden werden abgelehnt; auf macOS deshalb bei temporären Zielen `/private/tmp` statt des Symlinks `/tmp` verwenden.

Den **ganzen Ausgabeordner** kopieren. Er enthält `library/` mit allen Bibliotheksdateien und binären Assets, `skills/ui-contracts/` mit eigenständigen lesenden Contract-/UX-Anweisungen, `README.md`, `dependencies.json`, `provenance.json` und `manifest.json`. Der Skill liest die Bibliothek relativ zum Paket, ohne das Ursprungsrepository. Autoren-, Prüf- und Renderingwerkzeuge sind ausdrücklich nicht Bestandteil des Pakets.

Die Exportkopie ersetzt erkennbare historische lokale Herkunftsverweise durch nicht auflösbare `provenance://source/`-Identifikatoren; Ursprungsdateien werden nicht geändert. Das Herkunftsregister enthält ursprüngliche Dateihashes und nennt transformierte Dateien. Historische Receipts bleiben Belege ihres damaligen Quellenstandes und sind nach der Textumschreibung keine aktuellen Exportprüfungen. Externe Quellen werden nicht automatisch mitkopiert. Das Paket übernimmt weder zusätzliche Nutzungsrechte noch eine allgemeine UI-Freigabe.

Für versetzte unveränderliche Markdown-Snapshots kann `validation/archive-contexts.json` mit Format `ui-contracts-archive-contexts/1` ausdrücklich `files[archivpfad] = {origin, sha256}` angeben. Beide Pfade liegen innerhalb der Bibliothek; der Hash bindet die unveränderten Archivbytes. Nur die Exportkopie bindet deren Links gegen den angegebenen ursprünglichen Dateikontext um. Fehlende Ziele, unsichere Pfade und driftende Archivbytes bleiben Fehler; dies ist keine pauschale Ausnahme von der Linkprüfung.

Formatvertrag: `format: ui-contracts-export/v1`, explizite `library`, `files` als Map aus paketrelativem POSIX-Pfad auf SHA-256. `manifest.json` selbst ist nicht in dieser Map. `revision` ist SHA-256 der kompakten UTF-8-JSON-Liste nach Pfad sortierter `[path, sha256]`-Paare. Keine Zeitstempel oder Maschinenpfade werden für die Revision benötigt. Integritätsprüfung prüft Hashes, Dateimenge, Symlinks und begrenzte lokale Link-/Pfadregeln; sie ersetzt keine semantischen Contract- oder Browserprüfungen. Textuelle Referenzen in unbekannten Dateiformaten oder opaken Binärdateien werden nicht interpretiert.

`dist/` enthält lokal erzeugte Übergabepakete und wird nicht eingecheckt. In Git gehören Exportwerkzeug, Tests und Originalbibliothek. Umfangreiche unveränderte Shadcn-Quellen und historische Nachweise werden verlustfrei über das [Quellenarchiv](../../archives/README.md) gespeichert; vor dem Export werden sie an den ursprünglichen Pfaden wiederhergestellt. Der lokale `.figma-pool/` bleibt ebenfalls ausgeschlossen; bereits freigegebene komponentenbezogene Designartefakte in der Bibliothek bleiben Bestandteil des Exports.
