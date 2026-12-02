# Historisches IP01-Webprofil

Nur bei einem ausdrücklichen Auftrag zu diesem gebundenen Referenzpaket laden. Für aktuelle Bibliotheken [Webprüfung](web.md) verwenden.

Der installierte BrowserOS-neo-Workflow ist hierfür der tatsächlich unterstützte Browserweg. Ist BrowserOS neo nicht verfügbar, bleibt die Webprüfung blockiert. Kein erfundener/headless Ersatzlauf.

Mit der Projektlaufzeit `tools/validation/.venv/bin/python`:

- `tools/validation/browser_gate.py prepare --run-dir NEUER_ORDNER` bindet exakte Paket-/Hostrevision und aktuelle Prüfer. Für eine andere Kandidatenkopie deren `--package` explizit übergeben; die feste Hostzuordnung ist dadurch nicht erweitert.
- `serve --run-dir NEUER_ORDNER` startet den eigenen lokalen Collector und erzeugt vier Browser-SDK-Skripte.
- Eigene Seite an der ausgegebenen URL öffnen, auf `body[data-ready="true"]` warten und die vier `browser-01.js` bis `browser-04.js` nacheinander als BrowserOS-`run` ausführen. Nicht mit Node starten und keine erforderlichen Assertions auslassen.
- Nach erfolgreichen Operationsreceipts `finalize --run-dir NEUER_ORDNER`; anschliessend Helper `validate --browser-run NEUER_ORDNER`. Den eigenen Server danach beenden.

Die Prüfkette akzeptiert nur den explizit übergebenen, frischen, vollständigen und quellen-/prüfergleichen Lauf. Die aktuelle maximale Gültigkeit steht im Browserprofil (derzeit zwei Stunden ab Vorbereitung). Keine alten Captures umbenennen, keinen Zeitstempel zurücksetzen und keinen fehlgeschlagenen Lauf teilweise weiterführen. Nach relevanter Reparatur einen neuen Lauf beginnen.

Der zusätzliche Browserhost ist keine allgemeine Generierung aus jeder Definition. Eine statisch gültige Änderung braucht eine eigene begründete Host-/Profilabbildung und aktuelle Abnahme; der bestehende Skill stellt diese noch nicht bereit. Das ist ein blockierender Umfangsbefund, keine Aufforderung, die feste Profilbindung für die Reparatur zu lockern.

Für Originalartefakte einer ausdrücklich ausgewählten Bibliothek: `inspect --library ID` ohne `--candidate`. Kein Default auf example. `validate --library` ist absichtlich nicht unterstützt; die Referenzpaketprüfung ist keine allgemeine Bibliotheksabnahme.

Für UX-Eignung bzw. Auswahl: [UX-Referenz](../ux.md) gezielt laden. Die neuen Tools unter tools/libraries/check.py und tools/ux/ arbeiten mit der ausdrücklich gewählten Bibliothek; sie ersetzen weder das historische Referenzprofil noch die Zielabnahme. Fehler bleiben FAIL, auch wenn eine spätere Zusatzprüfung nicht unterstützt ist.


Syntax-/Schema-/Bindungsfehler bleiben Fehler. Kandidatendaten dürfen repariert werden; danach betroffene Prüfungen erneut ausführen. Originalschemas, Assertions, Kriterien sowie Quell-/Zeitbindungen nicht passend lockern. Ein tatsächlich fehlerhafter Prüfer braucht einen eigenen belegten Gegenfall und eine nachvollziehbare neue Prüferrevision.

Ergebnis mit Artefaktpfaden/Revision, tatsächlich ausgeführten Prüfungen und Belegdateien, bestandenem Umfang, Fehlern/Blockern, Warnungen und ungeprüften Teilen liefern. Helperberichte inhaltlich prüfen, nicht nur den Exitcode. Bei contracts.py: 0 für den ausdrücklich begrenzt bestandenen Umfang, 1 für Fehler, 2 für Blockierung. Ein blockierter Entwurf darf als Entwurf übergeben werden, nicht als freigegebene Komponente. Im historischen IP01-Webprofil bleibt `releaseScope:exact-pinned-bounded-web-reference-only` und `productionRelease:false`; diese Bindung nicht auf beliebige neue Ziele übertragen.
