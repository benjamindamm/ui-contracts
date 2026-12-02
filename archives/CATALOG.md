# Archivkatalog: was liegt wo?

**Zuerst den Bestand wählen, dann nur seinen Einstieg laden.** Dieser Katalog ordnet vorhandene Quellen ein. Er verschiebt keine eingefrorenen Dateien und macht historische Regeln nicht zu aktuellen Vorgaben.

| Bestand | Einstieg | Ablage und Verwendung |
| --- | --- | --- |
| Standardsuche und Experimente | [Experimentindex](../docs/research/experiments/INDEX.md) | Historische Herleitungen unter research; nur zum konkreten Nachweis |
| Datierte Analysen und Reviews | [Dokumentenindex](../docs/research/DOCUMENT-INDEX.md) | Kurzfassung zuerst, Rohbelege und Vorstufen gezielt |
| Kontrollierte Studien | [Studienübersicht](../docs/research/STUDIES.md) | Kriterien, Inputs und Erstlieferungen unverändert |
| Eingefrorene Bibliotheken | [Migration/Herkunft](../docs/libraries/MIGRATION.md) | Keine zweite bearbeitbare Bibliothek |
| Autocomplete-Reproduktionen | [Studien](../docs/research/STUDIES.md) | Ursprüngliche Runpfade bleiben für gepinnte Prüfer gültig |
| Web-Runtime-Zwischenstände | [Aufbewahrungshinweis](../docs/research/analyses/WEB-RUNTIME-2026-10-31/RETENTION-2026-12-02.md) | Primärbelege erhalten, ersetzte Zwischenkopien reduziert |
| Frühere IP01-Webbelege | [Prüfprofil](../tools/validation/README.md) | Datierte Nachweise unter tools/validation/evidence; kein frischer Webpass |
| Jüngere Agentenruns | [Runs](../docs/research/runs/README.md) | Kleine Protokolle in Git; ZIP-Nutzdaten lokal außerhalb |
| Shadcn-Quellen und Prüfhistorie | [Lokale Archive](README.md) | Nur bei tatsächlich benötigten Originalquellen wiederherstellen |
| Aktuelle Figma-Herkunftsbelege | [Shadcn-Referenz](../libraries/shadcn/README.md) | Ausgewählte Komponente/Traceability laden; kein gesamtes Figma-Inventar als Startkontext |
| Frühere Planungen | [Planungsarchiv](../docs/research/archive/README.md) | Aktive Arbeit steht in TASKS.md |

## Für Agenten und Werkzeuge

[catalog.json](catalog.json) führt Typ, Aufbewahrung, Einstieg und Migrationsgrenze maschinenlesbar. `python3 tools/research/catalog.py list` liest nur diesen kleinen Katalog. `show ID` zeigt den gewählten Arbeitsweg. `verify` prüft Dateiziele und die verbleibenden Ersatz-/Zusammenfassungshashes, ohne ZIP-Archive zu entpacken.

Alte relative Links können den damaligen Checkoutkontext benötigen:

```sh
python3 tools/research/catalog.py resolve \
  --source docs/research/analyses/AC-R02/README.md \
  --link ../../../../components/autocomplete/layout.css
```

Der Resolver kann bekannte Quellverschiebungen und eingefrorene Snapshotkontexte auffinden. Alte Komponentenpfade werden nur in ausdrücklich benannten historischen Dokumentbereichen aufgelöst; aktuelle Aufträge erhalten dadurch keine implizite example-Bibliothek. Er behauptet keine Versionsgleichheit: Vor Verwendung einer Regel die gepinnte Revision und den Quellhash prüfen. Ein aufgelöster Link kann auf eine aktuelle Erläuterung zeigen, obwohl der Bericht eine frühere Fassung zitiert. Unbekannte Locators bleiben ausdrücklich blockiert. Die alten Bytes werden nicht umgeschrieben.

## Archivgrenze und Dubletten

Aktive Contracts, benötigte Assets und bewusst veröffentlichte Vorschauen bleiben an ihren vorgesehenen Bibliothekspfaden. Rohdaten, Vendor-Snapshots und alte Captures sind Belege und gehören nicht in den normalen Agenteneinstieg. Die lokale `.ignore` blendet ausgewählte Rohbestände bei breiten rg-Suchen aus; bekannte Pfade bleiben direkt lesbar, `rg --no-ignore` ist für gezielte Forschungsfragen verfügbar.

Alte Quellen werden [nach Nutzen ausgewählt](RETENTION.md): führende Regeln, wichtige Entscheidungen, rechtliche Quellen und aussagekräftige Primärbelege bleiben; identische Kopien und ersetzte Zwischenstände dürfen entfernt werden. [retention.json](retention.json) unterscheidet bytegleichen Ersatz von bewusst nur zusammengefassten Ausgaben. Git dedupliziert gleiche Blobs bereits, deshalb sind Checkout- und Git-Speicher getrennt zu messen. Es besteht kein Anspruch, jeden Zwischenstand von null wiederherzustellen.

ZIP-Archive bleiben entsprechend [Archivpolicy](README.md) lokal. Wo vollständige Reproduktion weiterhin nötig ist, vor einer Auslagerung den Restore prüfen. Wo der Detailbestand bewusst entbehrlich ist, reichen Auswahlgrund und die benötigte Zusammenfassung; daraus entsteht keine neue Vollarchivpflicht. Die bestehende lokale Sicherung wird nicht gelöscht.
