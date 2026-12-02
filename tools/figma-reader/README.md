# Lokaler Reader für Figma-Exporte

Der optionale [figma-reader v0.4.2](https://github.com/LeoGCode/figma-reader/tree/v0.4.2) liest vorhandene `.fig`-Dateien. Die Installation braucht Node.js ab 22 und npm. Version und Abhängigkeiten sind hier separat gepinnt.

## Benutzung

Vom Repository-Stamm aus ausführen. Die Beispieldatei liegt bereits im Repository.

```sh
npm --prefix tools/figma-reader ci --ignore-scripts --no-audit --no-fund

reader="$PWD/tools/figma-reader/node_modules/.bin/figma-reader"
fig="$PWD/examples/fonts/example/fonts.fig"
"$reader" load-file "$fig"
"$reader" get-tree "$fig" --depth 1 --max-nodes 100
"$reader" search "$fig" "Font specimen" --types FRAME --limit 20

node_id="1127126567:3"  # Font specimen, aus get-tree oder search
"$reader" get-tree "$fig" --node-id "$node_id" --depth 2 --max-nodes 100
"$reader" get-node "$fig" --node-id "$node_id" --depth 1
"$reader" get-text "$fig" --node-id "$node_id"
"$reader" get-components "$fig"
"$reader" get-variables "$fig" --format json
```

Für einen anderen Export `fig` auf den expliziten absoluten Pfad der vorhandenen `.fig`-Datei setzen und die ID aus diesem Export übernehmen. `load-file` meldet für diesen Weg `source: "local"`. Figma-URLs und Dateischlüssel können in der Upstream-CLI den Webmodus auslösen. Die gezeigten Aufrufe lesen nach der Installation lokal, ohne Login, Token, Upload, MCP oder OpenPencil. `get-tree` gibt eine Textübersicht aus. Die übrigen gezeigten Leseaufrufe liefern JSON auf stdout. `get-components` und `get-variables` erfassen die Datei als Ganzes.

## Befunde und Grenzen

- Die CLI dekodiert den Export je Aufruf. Die Node-ID grenzt die Ausgabe ein. Tiefe, Ergebnislimits und ausgeblendete Ebenen können den sichtbaren Ausschnitt weiter begrenzen. Bei Texten `truncated` und `unresolvedInstances` prüfen. Verborgene Texte lassen sich mit `--include-hidden` einbeziehen.
- `get-node` zeigt Instanzreferenzen und erkannte Variablenbindungen. `get-text` kann Text aus Instanzen und Overrides auflösen, soweit die nötigen Daten im Export vorliegen. Bei Variablen sind die enthaltenen Sammlungen, Modi und Werte sichtbar. Fehlende Referenzen auf Bibliotheken oder fehlende Exportdaten als Lücken festhalten.
- Dateirevision mit Pfad und SHA-256 sowie Befunde mit Node-ID und Abfrageumfang dokumentieren. Sensible JSON-Ausgaben lokal halten. Die Ausgaben sind Designbeobachtungen. Regeln für CEM, DTCG/CSS, SCXML und HTML/ARIA werden in den jeweiligen Originalquellen festgelegt.

Beim Einrichten wurden die Beispielbefehle mit dem Schriftmuster geprüft. Der öffentliche [Figma-Testexport des Readers](https://github.com/LeoGCode/figma-reader/blob/v0.4.2/test/files/real-export.fig) deckte zusätzlich Komponenten, verschachtelten Instanztext und eine Opazitätsbindung ab. Der beim Einfügen in OpenPencil gemeldete `truthy`-Variablenausdruck war in diesen Testdateien nicht reproduzierbar.

## Historischer Erstimport von shadcn

Die bestehende Bibliothek ist inzwischen vollständig auf semantische Contracts migriert. Die folgende frühere Erstimportfolge ist **kein Aktualisierungsweg für die heutigen 69 Complete-Komponenten**. Für aktuelle Änderungen die gewählte Komponente ausdrücklich revidieren und die [semantischen Autoren-/Prüfwege](../shadcn/README.md) verwenden.

Explizite Bibliothek `shadcn`, Quelle `.figma-pool/shadcn.fig` mit SHA-256 `ccbe95f20f501389a322d0f6de2c90ca79126a33355f1b31e2b1dcc7c8e2b3d5`:

```sh
node tools/figma-reader/inventory-shadcn.mjs
python3 tools/figma-reader/import-shadcn-contracts.py
python3 tools/figma-reader/map-shadcn-supporting.py
node --max-old-space-size=12288 tools/openpencil/export-shadcn-families.mjs
node --max-old-space-size=8192 tools/openpencil/refresh-shadcn-previews.mjs
python3 tools/figma-reader/check-shadcn-coverage.py
```

Das Inventar erfasst alle sichtbaren Seiten und alle vom Reader gemeldeten Master/Varianten; temporäre Normalisierungen liegen unter `.runtime/shadcn-inventory/`. Der Importer überschreibt keine bestehenden Komponenten. Blocks bleiben Patterns, Iconmaster Assets. Die vier ursprünglichen Familien erhalten nur ergänzende native Quellenkarten am Bibliotheksroot. Neue CEM-Dateien enthalten ausdrücklich nur Design-Anatomiekandidaten, keine aus Bildern erfundene Runtime-API. Fehlendes Verhalten und HTML/ARIA bleiben offene Draftkriterien.

Der gemeinsame OpenPencil-Exporter erhält editierbare native Teilbäume samt auflösbaren Abhängigkeiten. Fontinitialisierung und Previewrefresh verwenden lokale Schriftbytes und einen arabischen Fallback. Der Readbackvergleich belegt die Abmessungen der Dokumentationsrahmen; er ist kein Vergleich aller Nachfahren oder Figma-Pixel. Sichtbare Vektor-/Instanzartefakte sind im [Review der Bibliothek](../../libraries/shadcn/validation/visual-review.json) offen dokumentiert. Kein Tool ändert Draft automatisch in Complete.

Der frühere README-Fortschrittsgenerator wurde am 2. Dezember 2026 entfernt: Er schrieb überholte Migrationsaussagen in den aktuellen Abschluss zurück. Führend bleiben die fachlich gepflegte Bibliotheksübersicht und der aktuelle Komponenten-/Coveragecheck, nicht ein erneut erzeugtes historisches Fortschrittsnarrativ.
