# Struktur- und Ordnungsreview · 2. Dezember 2026

**Die Grundstruktur ist brauchbar; zuerst sollten Einstiegsprüfer, Archivkopplung und aktuelle Übersichten bereinigt werden.** Pauschales Verschieben oder Löschen historischer Dateien wäre riskanter als die derzeitige Unordnung. Dieser Review führt keine solchen Migrationen aus.

## Wichtigste Befunde

| Priorität | Befund | Empfohlener nächster Schritt |
| --- | --- | --- |
| P1 · ORG-01 | Schon `show shadcn` verlangt das ausgelagerte ZIP | Lesende Bibliotheksentdeckung von optionaler Archivwiederherstellung trennen |
| P1 · ORG-02 | Kontextguard meldet FAIL: 2.361 Zeichen bei 1.800 Budget und falsch behandelter Anker | Linkprüfung reparieren und Einstieg bedeutungstreu fokussieren; Budget nicht bloß hochsetzen |
| P2 · ORG-03 | Status, Aufgaben und Chronik erschließen die jüngeren Funktionen nicht gemeinsam | Kleine heutige Übersicht; Konzept, laufende Arbeit, aktive Funktionen und Nachweise unterscheiden |
| P2 · ORG-04/05 | Historische Belege liegen verteilt und teils neben aktiven Quellen | Einen Archivkatalog schaffen; erst danach einzelne Bestände hashgeprüft migrieren |
| P2 · ORG-07 | Aktive Prüfer, Autorenhelfer und Migrationsskripte sind schwer unterscheidbar | Werkzeugkatalog mit Zweck, Einstieg und Lebenszyklus |

Alle neun Befunde mit Dateibelegen, Auswirkungen und Abnahmekriterien: [findings.json](findings.json). Der priorisierte Plan folgt unten. Die Befunde sind noch nicht repariert.

## Was untersucht wurde

Metadateninventar über **4.908 versionierte Dateien** plus **30 nicht ignorierte ungetrackte Dateien** im vorgefundenen Arbeitsbaum. Lesende Stichproben der Einstiege, Archiv-/Bibliotheks-/Prüfwege und ihrer Aufrufer. Es wurde nicht der gesamte Inhalt aller Dateien semantisch gelesen.

Die versionierten Pfade umfassen im aktuellen Arbeitsbaum rund **155,35 MB unkomprimierte Dateiinhalte**. Das ist weder die Größe des Git-Packs noch der lokale Gesamtordner: ignorierte Abhängigkeiten, wiederhergestellte Archive und Exportpakete sind darin nicht enthalten. Aktuell geänderte Dateien werden mit ihrem Arbeitsstand gemessen; die Zahlen sind kein reiner HEAD-Checkout-Benchmark.

| Bereich | Dateien inkl. nicht ignorierter neuer Dateien | Unkomprimierte Inhalte |
| --- | ---: | ---: |
| libraries | 1.342 | 71,76 MB |
| docs | 2.643 | 54,56 MB |
| tools | 473 | 14,10 MB |
| examples | 190 | 10,07 MB |
| apps | 253 | 4,86 MB |

[Messwerte und ausgewählte Beispiele](metrics.json). Die Zählung wurde vor dem Schreiben dieses Reviews durchgeführt; dieser Bericht gehört nicht zu seinem eigenen Ausgangsinventar.

## Menschliche und maschinelle Zugänglichkeit

Der Aufbau `libraries`, `skills`, `tools`, `apps`, `examples` und `docs` trennt die grundlegenden Zuständigkeiten sinnvoll. `workshop.md` ist über die README erreichbar und kein nachgewiesenes loses Dokument. Apps haben eigene Arbeitsanweisungen. Der kurze Skillkern bleibt mit 3.174 Zeichen im lokalen Budget, hat aber nur 26 Zeichen Reserve.

Die breite Dateizielprüfung fand **184 nicht auflösbare Ziele unter 5.062 lokalen Markdown-/HTML-Linkvorkommen**. Alle Treffer liegen in Forschungs-/Frozen-Kontexten; außerhalb dieser Verzeichnisse fand der Scan keine fehlenden Dateiziele. Das ist keine vollständige externe Link- oder Ankerprüfung. Viele Treffer sind unveränderte Kopien früherer READMEs, andere alte Quellenlocators. Der Verzeichnisort allein beweist nicht, dass jeder Link absichtlich historisch ist. Statt die eingefrorenen Bytes zu ändern, sollte ein äußerer Katalog erklären, welcher ursprüngliche Checkout oder Archivpfad benötigt wird.

Der vorhandene aktive Navigationstest meldet `PASS_LIMITED`. Er prüft jedoch nur seine ausgewählten Einstiege. Der Kontextguard meldet dagegen `FAIL`: Der echte Budgetüberlauf und ein **falscher Fehlbefund** werden derzeit vermischt. `libraries/README.md#komponentenordner` existiert; der Guard behandelt den Fragmentteil als Dateinamen. [Gemessener Kontextstand](context-summary.json).

## Archivierung und Speicher

Historische Bestände liegen derzeit unter `docs/research/{analyses,experiments,studies,runs}`, `docs/libraries/frozen`, `examples/autocomplete/reproducibility` sowie `tools/validation/evidence`. Diese Herkunft ist verständlich, aber die operative Navigation braucht einen gemeinsamen Katalog. Nicht alle älteren Experimente sind Agentenruns; sie pauschal unter `runs` zu verschieben wäre ebenfalls falsch.

134 identische Inhaltsgruppen ab 1 KiB ergeben etwa **20,68 MB zusätzliche Dateikopien im Arbeitsbaum**. Große Beispiele sind SCXML-Vendorcode und eingefrorene Fontdateien. Diese Zahl ist **keine zugesagte Git-Speicherersparnis**: identische Inhalte werden bereits als dieselben Git-Blobs gespeichert. Historische Hashbindungen und selbstständig auslieferbare Assets können Kopien rechtfertigen.

Shadcn enthält rund 70,58 MB in 1.281 Dateien. Etwa 10,70 MB entfallen auf den zentralen Figma-Bereich und 14,76 MB auf Figma-Belege in Komponentenordnern. Das sind Kandidaten für nachladbare Herkunftsbelege, keine automatisch entbehrlichen Dateien. Ihre Referenzen, Exporter und Audits müssen vor einer Auslagerung geprüft werden. Führende semantische Regeln und aktuelle, bewusst ausgelieferte Vorschauen bleiben Teil der Bibliothek.

Die neue ZIP-Policy besteht im Indexcheck; es sind keine Evidence-ZIPs getrackt. ZIP-Daten liegen entsprechend der Nutzerentscheidung vorerst nur lokal. Archivabhängige Cloudtests sind dadurch bewusst nicht ausführbar. **Davon zu trennen ist der neue ORG-01-Befund:** Selbst die rein lesende Indexentdeckung wird unnötig blockiert. Die [isolierte Gegenprobe](cold-discovery.json) braucht nur Index und Archivdeskriptor, keine laufende Bibliotheksmigration.

Lokaler Platzbedarf ist ein eigenes Thema: `dist` etwa 651 MiB; mehrere `node_modules` mit jeweils 231–436 MiB; `.runtime` etwa 134 MiB. Diese Pfade sind ignoriert. Ein lokales Cleanup darf weder laufende Server noch alleinige Lieferkopien oder aktuell bearbeitete Apps beeinträchtigen.

## Aufräumplan in vier Paketen

1. **Einstieg und Grundfunktion reparieren.** ORG-01/02 beheben. Indexentdeckung ohne ZIP gegenprüfen; archivabhängige Nachweise weiterhin ehrlich blockieren. Anker- und Budgetprüfungen getrennt testen. Verbindliche AGENTS-Regeln erhalten.
2. **Aktuelle Navigation ordnen.** STATUS, TASKS und Dokumentenindex auf einen heutigen Überblick bringen; Werkzeugkatalog ergänzen. Pro Werkzeug `aktiv`, `historischer Runner`, `Migration` oder `Fixture` angeben. Fehlende statische Aufrufer sind allein kein Löschbeweis. Laufende Workbench-Arbeit erst nach ihrem eigenen Abschluss einordnen.
3. **Archivkatalog und selektive Migration.** Für jeden historischen Bestand Typ, Zeitraum, Kurzfassung, Quellenrevision, Hashmanifest, Nutzdatenort, Wiederherstellung und betroffene Prüfer erfassen. Erst einen Bestand vollständig lokal sichern, Restore an einem isolierten Checkout nachweisen und alle Locator-/Hashbindungen prüfen. Dann gezielt aus der aktiven Ablage nehmen. Keine neuen ZIPs in Git; keine neue pauschale Historienumschreibung wegen identischer Textkopien.
4. **Lokale Hygiene separat.** Reproduzierbare Caches und alte Exporte mit Blick auf laufende Arbeit und benötigte Lieferungen bereinigen. Aktuelle App-Dateien, Bibliotheksquellen und eingefrorene Nachweise ausnehmen. Lokal freier Speicher und Git-Speicher separat messen.

Ziel ist kein neuer großer Umbau. Die bestehenden Wurzeln bleiben; klare Zuständigkeit, kleine Einstiege und nachladbare Belege reichen zunächst. Vorhandene historische Pfade bleiben bis zur getesteten Migration gültig.

## Prüfungen und Grenzen

Ausgeführt: Dateiinventar/Größen, inhaltsbasierte Dublettenanalyse ab 1 KiB, lokale Dateizielprüfung, aktive Navigation, statischer Kontextguard, ZIP-Indexpolicy und isolierte Indexentdeckung ohne Archiv. Ausgaben und gezielte Quellhashes: [verification.json](verification.json).

Die kompakte Inventarmethode ist als [scan.py](scan.py) abgelegt. Vom Repository-Stamm mit `python3 docs/research/analyses/REPO-ORDER-2026-12-02/scan.py --out .runtime/order-review-neu` erneut ausführbar; nur einen noch nicht vorhandenen Ausgabeordner verwenden. Eine Wiederholung misst dann den jeweiligen aktuellen Arbeitsbaum, einschließlich inzwischen hinzugekommener Dateien.

Nicht ausgeführt: komplette Contract-/App-/Browser-/Native-Suite, Live-CI-Abfrage, vollständige Prüfung externer Links/Anker, semantische Bewertung aller Inhalte, dynamischer Aufrufergraph und Migration/Restore aller Bestände. Es wurde kein unbestätigtes „ungenutztes“ Artefakt gelöscht.

Die laufenden Änderungen an README, Workshop-App und Fehlerregister wurden nicht verändert. Dieser Auftrag ergänzt nur den Review und seinen Indexeintrag. Kein Commit oder Push. Vollinventar und ausführliche Rohlisten bleiben lokal unter `.runtime/repo-order-review-2026-12-02/`, statt erneut umfangreiche Belege im Repo zu duplizieren.
