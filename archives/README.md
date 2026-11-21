# Quellen und historische Nachweise

Die Shadcn-Originalquellen und historischen Prüfläufe bleiben vollständig erhalten. Git speichert diese vielen kleinen Dateien gemeinsam in `shadcn/evidence.zip`, mit SHA-256-Inventar je Datei. Aktive Contracts, Tokens, Schriftdateien und aktuelle Nachweise bleiben einzeln lesbar in der Bibliothek. Das Archiv enthält auch die Lizenzdateien der Quellen.

Nach einem frischen Checkout:

```sh
python3 tools/libraries/evidence.py restore --library shadcn
```

Die Bibliothekswerkzeuge mit `library_root` stellen fehlende Dateien ebenfalls automatisch wieder her. Direkte Skripte und manuelle Quellenarbeit benötigen zuerst den obigen Aufruf. Wiederherstellung prüft das Archiv und jeden Dateihash, überschreibt niemals abweichende lokale Dateien und benötigt keinen Download. Die bisherigen relativen Pfade bleiben gültig.

Neue Quellenstände und historische Nachweise unter neuen Pfaden ergänzen, dann ausdrücklich bündeln:

```sh
python3 tools/libraries/evidence.py pack --library shadcn
```

Bereits archivierte Dateien müssen unverändert bleiben. Fehlende alte Dateien werden vor dem Bündeln wiederhergestellt; abweichende Dateien führen zum Abbruch. Das Archiv wird deterministisch am gleichen Pfad aktualisiert und gemeinsam mit `evidence.json` eingecheckt. Git erhält frühere Archivstände. Das ist keine Datenbereinigung und keine Garantie für dauerhaft kleine Git-Historien: neue Originalquellen nur bei tatsächlichem Bedarf aufnehmen. Portable Exporte enthalten weiterhin die ausgepackten Daten und sind deshalb größer als die komprimierte Git-Ablage.
