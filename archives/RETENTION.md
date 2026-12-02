# Alte Quellen nach Nutzen auswählen

**Wir bewahren genügend Wissen für heutige Arbeit und belastbare Aussagen – nicht automatisch jeden Schritt seit Projektbeginn.** Ein alter Dateipfad ist kein Grund für ewige Aufbewahrung. Zugleich sind eine Erstausgabe, ein Fehlerbeleg und ein späterer Erfolg unterschiedliche Informationen.

| Entscheidung | Wann? | Behandlung |
| --- | --- | --- |
| Behalten | Aktuelle führende Regel, benötigte Lizenz/Quelle, wesentliche Entscheidung, aussagekräftiger Erstfehler, maßgebliches Review oder finaler Nachweis | Gut erschliessen; benötigte Primärbelege verfügbar halten |
| Eine Kopie genügt | Bytegleiche Abhängigkeit, Schriftdatei oder sonstiger identischer Beleg | Eine passende Kopie behalten; ehemalige Pfade mit Hash auf diese abbilden |
| Zusammenfassung genügt | Erfolgreicher Zwischenlauf ist später durch einen strengeren/abschliessenden Lauf ersetzt und enthält keinen einzigartigen Befund | Ergebnis/Grund festhalten, überflüssige Detailausgaben entfernen |
| Entfernen | Überholte Ausgabe ohne heutigen Erkenntnis-/Betriebs-/Rechtsnutzen und ohne benötigten aktuellen Aufrufer | Entscheidung knapp dokumentieren; kein automatisches Vollarchiv als neue Pflicht |
| Noch prüfen | Herkunft, Nutzung oder Einzigartigkeit unklar | Gezielt prüfen; Dateiname und fehlender statischer Treffer allein reichen nicht |

Die Einstufung gilt pro Bestand. Aus einer ähnlichen Dateigröße oder einem ähnlichen Namen folgt keine Inhaltsgleichheit. Aktuelle Bibliotheks- und Appdaten werden nicht als vermeintliche Forschungsreste behandelt.

## Erste Bereinigung · 2. Dezember 2026

Die erste Runde dokumentiert **36 entfernte Dateien, 9.203.506 Bytes** im [Register](retention.json):

- **22 bytegleiche Vendor-/Fontkopien** aus zwei überholten Web-Vorstufen. Die vollständige finale Kopie einschließlich Lizenzen bleibt in `WEB-RUNTIME-2026-10-31/evidence/browser/` erhalten.
- **14 Detaildateien** eines erfolgreichen Zwischenlaufs vor der letzten Source-Layout-Härtung. Seine unveränderte `results.json` bleibt; finale Regressionen, Erstfehler und Browserbelege bleiben maßgeblich. Ein identischer Ersatz für diese 14 Detailausgaben wird nicht behauptet.

Diese Auswahl ändert keine fachlichen Kriterien oder damaligen Urteile. Die alten Inventare beschreiben ihren ursprünglichen Stand, nicht die heutige Materialisierung. Ein vollständiger Replay jedes Zwischenstands ist kein Aufbewahrungsziel mehr. Die vor der Bereinigung bereits vorhandene lokale Git-Sicherung kann bei Sonderbedarf helfen; der normale Arbeitsweg ist nicht darauf angewiesen.

Der Katalogprüfer kontrolliert die verbliebenen Ersatzkopien und Zusammenfassungen gegen die festgehaltenen Hashes. Der Resolver bietet nur bytegleiche Inhalte als Ersatz an; eine gelöschte Detailausgabe wird nicht als durch eine Zusammenfassung gleichwertig ersetzt ausgegeben.

## Zweite Runde: überholte Werkzeuge

Ein frischer unabhängiger Agent prüfte die aktuellen Verbraucher. Danach bestanden die aktuelle Referenzregression und der Quellen-/Semantik-Abschlussaudit in einer isolierten Kopie ohne die Kandidaten.

Entfernt wurden 13 für heutige semantische Komponenten gesperrte Alt-Autoren, ihr Helper `specific.py`, die abgeschlossenen Einmalmigrationen `migrate-semantic-tokens.py` und `relocate-semantic-provenance.py` sowie der nachweislich rückschrittliche `shadcn-progress.py`-README-Generator. Das sind **17 weitere Dateien**. `coverage.py`, die aktuelle semantische Autorengeneration und die tatsächlich benötigten Figma-Beobachtungen bleiben erhalten.

[Unabhängiger Befund](../docs/research/analyses/REPO-ORDER-SECOND-PASS-2026-12-02/INDEPENDENT-SHADCN-TOOLS-REVIEW.md) · [Prüfung aller 69 Contracts](../docs/research/analyses/SHADCN-COMPLETE-2026-12-02/README.md). Die frühere Importempfehlung wurde korrigiert; bereits vorhandene Complete-Contracts werden nicht erneut durch Alt-Importer bearbeitet.

## Grenzen

Die Entfernung reduziert Dateien und unkomprimierten Checkoutumfang. Gleichartige Git-Blobs waren bereits dedupliziert; alte Commits bleiben in der Historie. Es gibt deshalb keine gleich große zugesagte Einsparung im Git-Pack und keine weitere pauschale History-Umschreibung.

[Bestandskatalog](CATALOG.md) · [Lokale ZIP-Policy](README.md). Keine neuen ZIP-Archive in Git erzeugen, um die bereinigten Rohdaten an anderer Stelle wieder anzuhäufen.
