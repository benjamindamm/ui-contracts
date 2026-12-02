# Shadcn · vollständiger Bestandsabgleich

**2. Dezember 2026 · PASS_LIMITED.** Alle **69 registrierten und physisch vorhandenen Contractfamilien** sind im Profil `semantic-component/1` vollständig: **69 complete, 0 draft, 0 offene Abnahmekriterien**. Keine nicht registrierte Komponentendefinition gefunden.

## Ausgeführte Prüfungen

| Prüfung | Ergebnis |
| --- | --- |
| Bibliotheksstruktur und Kriterienzuordnung | 69/69 vollständig |
| Quellen- und Abschlussaudit | 4.472 Quelldateien, 4.248 installierte Laufzeitdateien verglichen; 62 kompilierte Eingaben/Ausgaben; 432 Exportklassifikationen; keine Fehler |
| Semantischer Abschluss | 580 Teile, 540 kanonische Fixtures, 893 aktuelle Runtime-Eingabehashes; keine Kopplungsbefunde |
| Referenzsuite ohne alte Autoren/Migrationen | Erfolgreich, einschließlich 51 Semantic-Gate- und 41 Vollständigkeitstests, Familienprüfungen und tatsächlichem React-SSR |
| Abschlussaudit nach Referenzsuite | Erfolgreich, weiterhin 69 complete |
| Schutz des Originals | 9.319 Bibliotheksdateien bytegleich; keine originalen Prüfbelege überschrieben |

Die ausführbaren Abschluss- und Referenzprüfungen liefen in einer isolierten Kopie mit den vorhandenen festgelegten Abhängigkeiten. Die Strukturprüfung lief zusätzlich am Original. [Familien und Definitionhashes](components.json) · [Maschinenlesbare Zusammenfassung](verification.json).

## Repariert und bereinigt

Ein sauberer SSR-Start scheiterte, wenn `.runtime/shadcn-inventory/` noch nicht existierte. `render-final-source.mjs` legt das Verzeichnis nun selbst an. Der neue Regressionstest `test-render-bootstrap.mjs` startet ohne diesen Ordner und prüft drei echte SSR-Ausgaben; er ist in die Referenzsuite eingebunden.

Nach dem [unabhängigen Review](../REPO-ORDER-SECOND-PASS-2026-12-02/INDEPENDENT-SHADCN-TOOLS-REVIEW.md) wurden 17 überholte Werkzeuge entfernt: 13 frühere Autoren, `specific.py`, zwei abgeschlossene Migrationen und der alte Fortschrittsgenerator. Letzterer konnte die heutige README wieder mit dem veralteten Fünf-Komponenten-Stand überschreiben. Die Referenzsuite und das Abschlussaudit bestehen auch ohne diese Werkzeuge. `coverage.py` sowie aktiv gebundene Figma-Quellen und Belege bleiben erhalten. [Aufbewahrungsentscheidungen](../../../../archives/RETENTION.md).

## Prüfgrenzen und Verlauf

Bestehende Browserbelege wurden samt Bindung an aktuelle Eingaben geprüft; **heute wurde kein neuer Live-Browserlauf ausgeführt**. Das historische Receipt-Feld `freshRuntimeFamilies: 69` bedeutet hier diese geprüfte Quellenbindung. Complete gilt für die deklarierten Profile und Fälle, nicht für jede Parameterkombination, Plattform oder Assistenztechnik.

Der erste isolierte Versuch scheiterte an einer unvollständigen Prüfkopie: Ein pauschaler `dist`-Ausschluss hatte benötigte Upstream-Quelldateien ausgelassen. Nach vollständigem Kopieren war dieser Aufbaufehler behoben; er ist kein Contractfehler. Der anschließend gefundene SSR-Startfehler wurde dagegen im Werkzeug repariert und mit einem Gegenfall abgesichert. Vollständige lokale Ablaufprotokolle liegen unter `.runtime/shadcn-complete-2026-12-02/`; im Repository bleiben kompakte Ergebnisse und Definitionhashes.
