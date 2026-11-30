# Vorwärtstest: Contract zu nativem Design

## Fragestellung und Aufbau

Kann ein frischer Agent aus einer vorhandenen lokalen Komponentenzusammensetzung ein editierbares OpenPencil-Dokument erzeugen, ohne das bisherige Design oder die Angular-Ansicht zu sehen?

Separater Lauf am 30. November 2026. Ein neues Projektverzeichnis ausserhalb des Produktrepos erhält eigene Paketdateien, eingefrorene Eingaben und einen frischen Agenten ohne Elternhistorie. Die Rolle darf nur dieses Projekt und seine installierten technischen APIs lesen. Dies ist eine Auftragsgrenze, keine Betriebssystem-Zugriffssandbox. Modellrevision, Reasoning und Budget bleiben unbekannt.

## Vorab festgelegte Eingaben und Kriterien

Die lokale D2-Komposition umfasst CEM, SCXML, HTML/ARIA, Regeln und visuelle Verweise. Zur Auflösung werden die referenzierten CSS-/Token-/Fontdateien mitgeliefert. Ein separat gekennzeichneter kopierter Interpreter darf begrenzte Fixturetraces aus dem SCXML ausführen. Die Angular-UI, alte FIG-/PNG-Dateien, Fachberichte und frühere Runs sind ausgeschlossen. Historische Provenienzpfade dürfen nicht als zusätzliche Quellen verfolgt werden.

Prüfkriterien, Auftrag und Eingabemanifest wurden vor der Ausgabe gespeichert und gehasht. Die exakten Dateien sind unter `control/` im Roharchiv erhalten. Kriterien werden nicht nachträglich dem Ergebnis angepasst; notwendige Hilfen oder Änderungen sind gesondert zu protokollieren.

1. Projektlokale Installation und tatsächliches OpenPencil-MCP; keine Produktrepo-Imports.
2. Nachvollziehbare Zuordnung von Texten, Werten, Zuständen und visuellen Vorgaben zu konkreten Quellen. Freie Layoutentscheidungen und Lücken explizit benennen.
3. Vier native Zustandsansichten: initiales Editing, Invalid nach `INPUT abc`/`SUBMIT`, Confirming nach `CURRENCY EUR`, Accepted nach `CURRENCY EUR`/`CONFIRM`/`SUBMIT`.
4. Confirming erhält CHF als verbindliche Währung, EUR bleibt vorgeschlagen; nach Bestätigung und Übernahme lautet das Ergebnis 1250.50 EUR.
5. Native Frame-/Text-Ebenen statt eines flachen Screenshotbilds; FIG speichern und zurücklesen.
6. Nach der Baseline nur eine duplizierte Variante nativ ändern, getrennt speichern und die Änderung sowie den Basiserhalt an der gespeicherten Datei prüfen.
7. Tatsächliche Bilder exportieren und auf verdeckte Kerninhalte prüfen; Inputhashes bleiben unverändert.

## Aussagegrenzen

Die visuellen Eingaben enthalten bereits festgelegte Gestaltung aus der vorherigen Designarbeit. Der Test untersucht deren Rekonstruktion aus Contracts und erlaubt ausdrücklich dokumentierte Kompositionsentscheidungen. Er ist kein Beweis eines generischen deterministischen Generators.

Die native Darstellung von Zuständen beweist weder funktionierende Webinteraktionen noch programmatische Accessibility. Geerbte Draftlücken oder Widersprüche werden dokumentiert, nicht durch heimliche Quellenreparatur beseitigt. Die genaue Herkunft technischer Hilfen bleibt von Originalregeln getrennt.

## Ablauf und Ergebnisse

**Ergebnis: technischer Hinweg bestanden, Darstellungstreue teilweise erfüllt.** Sieben der acht Builderkriterien sind erfüllt; Quellen-/Darstellungstreue bleibt teilweise offen. Die ursprünglichen Kriterien wurden nicht verändert und es gab nach diesem Befund keine Reparaturrunde.

| Schritt | Beobachtung | Archivbeleg |
| --- | --- | --- |
| Projektstart | 145 Pakete projektlokal installiert; eigene Paket-/Lockdatei, keine Produktrepo-Werkzeuge oder früheren Designs bereitgestellt | `workspace/package-lock.json`, `workspace/out/npm-install.log`, `workspace/out/commands.md` |
| MCP | Reale Initialisierung und Werkzeugentdeckung; neues eigenes Dokument in der laufenden App, fremde Dokumente nur zur Auswahl gelistet | `workspace/out/protocol.jsonl`, `workspace/out/new-document.json` |
| Quellenabbildung | Kopien, Modellwerte und Stilvorgaben aus den erlaubten Quellen zugeordnet; fehlende Seitenüberschriften nicht erfunden | `workspace/out/source-map.md` |
| Fixturetraces | Editing, Invalid, Confirming und Accepted aus dem gelieferten SCXML und dem ausdrücklich begrenzten technischen Adapter berechnet | `workspace/out/fixtures.json` |
| Native Baseline | Vier 720×600-Ansichten, 74 native Knoten; tatsächliche FIG gespeichert und dekodiert; vier echte PNGs betrachtet | `workspace/out/D2-contract-forward-v1.fig`, `workspace/out/readback-v1.json`, `workspace/out/*.png` |
| Editierbarkeit | Eigene Editing-Ansicht über MCP dupliziert; nur in der Kopie Submit-y von 180 auf 192 geändert, neue FIG gespeichert und dekodiert | `workspace/out/edit-receipt.json`, `workspace/out/D2-contract-forward-v2.fig` |
| Koordinatorprüfung | Gespeicherte FIGs erneut selbst dekodiert; Quellwerte, 72 ursprüngliche Inhaltsknoten und die gespeicherte Änderung bestätigt; 24 Eingabehashes unverändert | `control/check-native.mjs`, `control/native-check.json` |
| Gegenprobe | In einer separaten Belegkopie falschen Vorherwert 179 eingetragen; Prüfer verwirft diese widersprüchliche Änderungsangabe | `control/countercase-check.json` |

Der Koordinator hat Confirming- und Invalid-PNG visuell betrachtet. Felder, Fehlermeldung und Dialogaktionen sind lesbar; der Dialog verdeckt den Hintergrund absichtlich. Dies ist keine Pixelvergleichsstudie und keine mobile Prüfung.

### Bestätigte Eigenschaften

- Der Confirming-Snapshot enthält verbindlich CHF und vorgeschlagen EUR. Der Accepted-Snapshot nach den vereinbarten Ereignissen enthält 1250.50 EUR.
- Der gespeicherte Entwurf enthält echte Frame-/Text-Ebenen, keine als Design ausgegebene Screenshotfläche. Die zweite Datei hat 89 Knoten und enthält zusätzlich die editierte Kopie.
- Die 72 ursprünglichen Inhaltsknoten blieben in den geprüften Eigenschaften unverändert. Die Seiten-Kindliste erweitert sich erwartungsgemäss um die Kopie. Die Baseline-Datei behielt ihren Hash.
- Alle 24 eingefrorenen Eingaben und alle 55 vom Builder gehashten Artefakte stimmen. Native Rücklesung wurde am tatsächlichen FIG ausgeführt, nicht nur am Generator oder dessen JSON-Bericht.
- OpenPencil meldet Inter Regular/Medium/SemiBold verfügbar, faithful=true und keine Substitution. Eine Bytegleichheit der verwendeten gebündelten Fonts mit den mitgelieferten TTF-Dateien ist damit nicht bewiesen.

### Offene Darstellungstreue

**Umsetzungsfehler trotz vorhandener Vorgabe:** Die Buttontexte sind linksbündig. Die gelieferte `.cn-button`-Regel verlangt zentrierte Inhalte. Das ist kein fehlender Contract, sondern ein Defizit der nativen Abbildung.

**Vereinfachungen und nicht geprüfte Varianten:** Das Select-Symbol ist ein editierbares Unicode-Zeichen statt einer vollständigen Iconabbildung. Der deaktivierte Betrag ist mit einer vereinfachten Füllung dargestellt, nicht mit der gesamten CSS-Opacity-Komposition. Eine Fokusdarstellung wurde nicht gezeichnet oder als eigener Zustand geprüft. Daraus folgt kein behaupteter Fehler einer laufenden Anwendung.

**Tatsächlich fehlende Kompositionsbindungen:** Die CSS-Datei enthält Klassen für Seiten-/Bereichsüberschriften und Erklärungen, aber der erlaubte Contract liefert nicht alle Texte und deren Anatomie-/Reihenfolgebindung. Der Agent liess diese Inhalte weg und verwendete ausserhalb der UI neutrale Zustandsannotationen. Kartenpositionen, teilweise Höhen und Textboxen sind dokumentierte Layoutentscheidungen. Das verlinkte ursprüngliche DTCG-Dokument war nicht Teil des Inputs; die ausdrücklich erlaubte CSS-Kopie lieferte die auflösbaren visuellen Werte.

### Folgerung

Ein Agent kann den Hinweg mit den vorhandenen Quellen technisch ausführen und ein tatsächlich editierbares Dokument erzeugen. **Eine vollständig verlässliche visuelle Übersetzung ist damit nicht belegt.** Der Lauf zeigt, wo ein gezielter Autorenablauf oder Adapter genauer werden muss: explizite CSS-Ausrichtungen und Zustandsstile zuverlässig abbilden sowie fehlende Kompositionsentscheidungen benennen, ohne Inhalte zu erfinden.

Eine nächste Reparaturrunde sollte diese Abweichungen an neuen Ausgaberevisionen prüfen. Die Baseline dieses Runs bleibt als Gegenbeleg erhalten. Keine Änderung an der Quellbibliothek, der bestehenden Angular-App oder den geerbten Contracts wurde vorgenommen.

## Archiv und Reproduktion

Die Rohbelege liegen getrennt in `evidence.zip`, mit `evidence-manifest.json` und `SHA256SUMS`. `workspace/` enthält eingefrorene Inputs, Paket-/Lockdateien, Skripte und Ausgaben; installierte `node_modules` sind ausgeschlossen. `control/` enthält den exakten Erstauftrag, vorab eingefrorene Kriterien, Eingabemanifest, protokollierte Meldungen und Koordinatorprüfungen. `preview.png` und `design.fig` sind hashgebundene Komfortkopien der tatsächlich erzeugten Dateien.

```sh
python3 tools/research/run_archive.py docs/research/runs/2026-11-30-contract-to-design-01
python3 tools/research/run_archive.py docs/research/runs/2026-11-30-contract-to-design-01 --member workspace/out/source-map.md --out /tmp/ui-contracts-forward-quellen
```

Für ein ausdrückliches Replay nur in eine neue Kopie des `workspace/`-Präfixes extrahieren, Abhängigkeiten aus der Lockdatei installieren und neue Ausgaben führen. Die ausgeführten Befehle stehen in `workspace/out/commands.md`. Voraussetzung ist eine erreichbare OpenPencil-App mit Bridge. Die Skripte verändern das neue Design-Dokument; sie sind keine rein lesenden Prüfer.

## Provenienz und Grenzen

Der exakte Erstauftrag, die Taskdatei und die Kriterien sind erhalten. MCP-Anfragen/-Antworten wurden während der Ausführung aufgezeichnet; das Shell-Befehlsjournal ist rückblickend formuliert. Koordinatormeldungen sind mit Empfangszeit als Zusammenfassungen gespeichert, kein vollständiger Host-Tooltrace. Modell-/Reasoning-/Budgetangaben bleiben null. Der Quellenausschluss ist auftragsbezogen, keine technische Sandbox.

Dieser Run belegt statische Zustandsdarstellung und native Editierbarkeit im geprüften Umfang. Kein Nachweis für allgemeine Generatorfähigkeit, vollautomatische Contractkompilation, mobile Darstellung, Web-/Tastaturverhalten, programmatische ARIA-Konformität oder Gestaltung ohne geerbte visuelle Vorgaben.
