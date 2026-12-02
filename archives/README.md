# Lokale Quellen- und Evidence-Archive

Für alle historischen Bestände zuerst den [Archivkatalog](CATALOG.md) nutzen. Die [Aufbewahrungsregeln](RETENTION.md) unterscheiden nötige Quellen von entbehrlichen Zwischenständen. Diese Seite beschreibt die separate lokale ZIP-Bereitstellung.

**Evidence-ZIPs gehören weder in den aktuellen main-Bestand noch in seine bereinigte Git-Historie.** Git enthält lesbare Kurzfassungen, Protokolle, Metadaten und Hashmanifeste. ZIP-Nutzdaten liegen vorerst ausschließlich lokal außerhalb des Repos. Eine CI-Prüfung erkennt auch mit `git add -f` aufgenommene Evidence-ZIPs.

## Gezielt lokal bereitstellen

[local-evidence.json](local-evidence.json) bindet die vier bisherigen Archive mit Größe, SHA-256 und ihrer ursprünglichen Commit-ID als Provenienz. Die alte Commit-ID ist nach der Bereinigung **kein Download- oder Wiederherstellungspfad**. Eine separate vollständige Sicherung der alten Historie liegt beim Betreiber außerhalb dieses Repos.

Ein externer Archivordner enthält die ursprünglichen relativen Pfade, beispielsweise `archives/shadcn/evidence.zip`. Bei Bedarf:

```sh
python3 tools/research/evidence_policy.py restore archives/shadcn/evidence.zip \
  --from-dir /pfad/zur/lokalen-archivsicherung
python3 tools/libraries/evidence.py restore --library shadcn
```

Der erste Aufruf kopiert ausschließlich das ausgewählte ZIP nach Hashprüfung an seinen ignorierten lokalen Pfad. Er lädt nichts herunter und überschreibt keine abweichende lokale Datei. Ohne `--from-dir` prüft er nur ein bereits vorhandenes lokales Archiv. Der zweite Aufruf stellt daraus die Originalquellen und historischen Prüfläufe an ihren bisherigen Pfaden wieder her; Inventar und Dateihashes werden geprüft. Das Shadcn-Archiv enthält auch die Lizenzdateien seiner Quellen.

Für einen früheren Forschungsrun dessen konkreten ZIP-Pfad aus dem Manifest verwenden. Nicht vorsorglich alle Runs bereitstellen oder entpacken. Aktive Contracts, Tokens und aktuelle Nachweise bleiben einzeln in der Bibliothek lesbar.

## Neue Archive und Tests

`python3 tools/libraries/evidence.py pack --library shadcn` erzeugt weiterhin ein deterministisches **lokales** Archiv mit Deskriptor. Neue ZIP-Stände vor einem passenden Metadatencommit separat sichern; ein Manifest allein bewahrt keine Nutzdaten. Es gibt derzeit keinen automatischen Upload, öffentlichen Archivspeicher oder Download aus alter Git-Historie.

Die bestehenden Quellen-/Exportregressionen benötigen das ursprüngliche Shadcn-Archiv. Fehlt es im frischen Checkout, bleibt der entsprechende Testauftrag ausdrücklich blockiert. Das gilt vorerst auch für die Cloud-CI; ihre Archivvoraussetzung wird vor dem teuren Setup geprüft. Die eigenständige Evidence-Policy-CI benötigt keine Archivnutzdaten. Eine spätere externe Bereitstellung muss separat vereinbart werden; Prüfungen werden dafür nicht still übersprungen oder als bestanden ausgegeben.

Prüfen: `python3 tools/research/evidence_policy.py check`. Dieser Check kontrolliert den Git-Index, nicht nur Ignore-Regeln.
