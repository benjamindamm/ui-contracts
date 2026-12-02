# Forschungsruns

Hier liegen abgeschlossene, datierte Läufe. **Kein Standardkontext für Autorenarbeit, Contractänderungen oder Appentwicklung.** Zuerst den konkreten Auftrag und die aktuelle Anleitung lesen.

| Lauf | Gegenstand | Ergebnis |
| --- | --- | --- |
| [Hinweg-Regressionslauf · 30. November 2026](2026-11-30-contract-to-design-02/README.md) | Neuer frischer Agent; Button, Select, Disabled und Focus-visible | Vier gezielte Regressionen nach erhaltener Erstlieferung in V2 bestanden; alte Runs unverändert |
| [Contract → OpenPencil · 30. November 2026](2026-11-30-contract-to-design-01/README.md) | Frischer Agent, nur Contractquellen im eigenständigen Projekt; native Zustände und Editierbarkeit | Technischer Hinweg und Editierbarkeit bestätigt; Darstellungstreue teilweise erfüllt |
| [Workshop-Pilot · 30. November 2026](2026-11-30-workshop-pilot-01/README.md) | Fach-, UX- und Entwickler-Agenten; Angular/Spartan und echtes OpenPencil-MCP | Begrenzter Ablauf und isolierte Wiederaufnahme geprüft; Tastaturfall teilweise offen |

## Gezielt nachladen

1. Nur den passenden Eintrag und dessen Kurzfassung öffnen.
2. Bei einer konkreten Frage das Protokoll lesen.
3. Rohbelege nur als ausdrücklich ausgewählte Archivdatei oder Teilmenge entpacken. Keine Archive vorsorglich vollständig laden.

`rg` überspringt die Laufunterordner durch die lokale `.ignore`. Git speichert Kurzfassungen und Metadaten weiterhin; Evidence-ZIPs bleiben lokal oder werden separat bereitgestellt. Für ausdrückliche Forschung ist `rg --no-ignore` oder das direkte Öffnen eines bekannten Pfads möglich. Das ist Kontextsteuerung, keine Zugriffssperre.

## Neue Läufe

Eigener Ordner `<datum>-<thema>-<laufnummer>/`: kurze `README.md`, Ablauf und Bewertung in `PROTOCOL.md`, Metadaten in `run.json`, Rohbelege als lokales oder separat bereitgestelltes `evidence.zip` mit Dateihashes in `evidence-manifest.json`. ZIPs nicht einchecken; die Bereitstellung im Laufprotokoll benennen. Historische Dateien nicht nachträglich korrigieren; Nachträge separat datieren. Wiederverwendbare Erkenntnisse erst bewusst in aktuelle Anleitungen übernehmen.

Archivprüfung: `python3 tools/research/run_archive.py docs/research/runs/<lauf>` aus dem Repository-Stamm. Einzeldateien mit `--member`, Teilmengen mit `--prefix` und einem neuen `--out`-Ordner entpacken. Ohne ausdrückliche Auswahl wird nichts extrahiert.

Die vier bereits früher eingecheckten Archive werden aus dem aktuellen Git-Bestand und der main-Historie entfernt; ihre Nutzdaten und die alte Historie bleiben ausschließlich in einer separaten lokalen Sicherung erhalten. [Archivpolicy und gezielte lokale Wiederherstellung](../../../archives/README.md). Historische Laufberichte bleiben als damalige Aussagen unverändert.
