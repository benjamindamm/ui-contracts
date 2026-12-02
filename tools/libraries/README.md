# Bibliothekswerkzeuge

**Eine Bibliothek ausdrücklich auswählen.** Indexentdeckung, Autorenarbeit, Prüfungen und Archivwiederherstellung sind getrennte Aufgaben.

| Vorhaben | Werkzeug | Wirkung |
| --- | --- | --- |
| Verfügbare Bibliotheken und Namen | `manage.py list`, `manage.py show ID` | Liest Indizes; kein ZIP nötig, keine automatische Wiederherstellung |
| Neue Bibliothek | `manage.py init ID` | Neue leere Bibliothek; überschreibt nichts |
| Quellenstand binden | `manage.py manifest ID --output NEUE_DATEI` | Hashes des lokal vorhandenen ausgewählten Bibliotheksbestands |
| Bindungen/Originalschemas | `check.py --library ID` | Begrenzter Quellen-, Alias- und Schemacontrol |
| Verbindliche Ordner und Complete-Deklaration | `check_layout.py --library ID` | Teil-Drafts bleiben sichtbar; Complete verlangt das Preview-/FIG-/Hash-Belegpaket und den nativen Light-/Dark-Gegencheck und ist keine Produktionsfreigabe |
| Portables Lesepaket | [export.py](EXPORT.md) | Neuer Ausgabeordner, kein Autoren-/Prüfruntimepaket |
| Originalquellen/Historie bereitstellen | `evidence.py restore --library ID` | Explizit lokal; kontrolliert Archiv und alle Dateihashes |
| Archiv aktualisieren | `evidence.py pack --library ID` | Schreibt lokales ZIP und Deskriptor; Archivbytes nie in Git |

Befehle im Repository-Stamm, Prüfer mit `tools/validation/.venv/bin/python`. Einrichtung: `python3 tools/setup.py`.

Die bloße Existenz einer Bibliothek und das Lesen von `library.json` hängen nicht vom Archiv ab. Eine Prüfung, die tatsächlich Originalquellen braucht, muss bei fehlenden Belegen blockieren. Es gibt kein stilles Entpacken in `library_root` und keinen Ersatz durch alte Passwerte.

Das Manifest beschreibt den vorhandenen lokalen Bestand. Für reproduzierbare Übergaben Umfang und erforderliche Originalquellen vorher ausdrücklich bestimmen; ein Manifest mit oder ohne optionale wiederhergestellte Historie kann eine andere Revision haben.

[Bibliotheks-/Komponentenstruktur](../../libraries/README.md) · [Archivbereitstellung](../../archives/README.md) · [Werkzeugkatalog](../README.md).
