# Neuer Hinweg-Test nach vier gezielten Verbesserungen

## Fragestellung und veränderte Bedingungen

Lassen sich die vier beobachteten Abweichungen bei einer neuen Erzeugung aus Contracts vermeiden: Buttonzentrierung, Select-Icon/-Geometrie, Disabled-Komposition und explizite Fokusdarstellung?

Neuer frischer Agent ohne Elternhistorie; eigenes Projekt ausserhalb des Produktrepos. Geerbte D2-Contracts, CSS, Fonts und begrenzter technischer SCXML-Adapter bleiben Originaleingaben. Keine alten Designs, Screenshots, Reports, Fachnarrative oder Angular-Templates werden bereitgestellt. Neue Inputs sind die aktualisierte Hinweg-Anleitung, der SVG-Quellteil des gewählten NativeSelect und explizite Stilproben/Abnahmewerte.

Das ist ein gezielter Reparatur- und Regressionstest mit mehreren geänderten Bedingungen. Aus dem Ergebnis kann weder eine isolierte Wirkung des Skills noch eine Modellrangfolge abgeleitet werden. Modell-, Reasoning- und Budgetmetadaten bleiben unbekannt. Die Kontextgrenze ist auftragsbezogen, keine technische Sandbox.

## Vorab festgelegte Kriterien

- Vier ursprüngliche D2-Zustände bleiben quellengebunden: Editing, Invalid, Confirming und Accepted. CHF bleibt bis zur Bestätigung verbindlich, Accepted ergibt 1250.50 EUR.
- Alle Baseline-Buttons erhalten messbar zentrierte Label-Lineboxen und passende Textausrichtung.
- Das Select verwendet die tatsächliche SVG-Geometrie als native Vektoren: 16px Iconrahmen, 10px Endabstand, vertikale Mitte, 33px reservierter Textendbereich. Default-Controlhöhe 36px und Kompositionsradius 10px kommen aus den Quellen.
- Disabled wird mit Opazität am richtigen Element/Wrapper abgebildet. Der Input behält seine eigenständige Füllung mit Alpha 0.5 und erhält zusätzlich Gruppen-Opazität 0.5; Kinder werden nicht versehentlich nochmals abgedunkelt.
- Separate Input-, Select- und Cancelbutton-Focus-visible-Proben zeigen Ring-/Border-/Outlinewerte. Native Effekte oder geometrisch äquivalente editierbare Ebenen sind zulässig; ein unbestimmter Glow nicht. Native Stilproben sind keine neuen SCXML-Geschäftszustände.
- Echte MCP-Aufrufe, neues eigenes Dokument, FIG-Speicherung und Rücklesung, sichtbare Exporte, Duplikatänderung und unveränderte Inputhashes bleiben erforderlich.

Die numerischen Werte/Toleranzen stehen in `expected-controls.json`; Auftrag, Kriterien und diese Datei wurden vor der Ausgabe eingefroren. Bei einem Quellenwiderspruch gilt die Originalregel; eine Abnahmeänderung müsste separat protokolliert werden. Für die damaligen Run-Dateien wurde vorab eine vollständige Hashliste gespeichert.

## Ablauf und Ergebnisse

**Ergebnis: Die vier gezielt geprüften visuellen Abweichungen sind in der reparierten Baseline behoben.** Die vorab festgelegten Kriterien und 29 Eingaben wurden nicht geändert. V1, V2 und das spätere Klonexperiment sind getrennte Dateien.

| Schritt | Tatsächlicher Befund | Archivbeleg |
| --- | --- | --- |
| Eigenständiger Start | Eigene Paket-/Lockdatei und lokale OpenPencil-0.16-Abhängigkeiten; echter stdio-MCP-Client, neues eigenes Dokument | `workspace/package-lock.json`, `workspace/out/own-document.json`, `workspace/out/mcp-transcript.jsonl` |
| Erstlieferung V1 | Vier D2-Ansichten plus Stilproben nativ gespeichert und dekodiert. Reale Bilder zeigen abweichende Transparenz und abgeschnittene mehrzeilige Hilfe. | `workspace/out/D2-fresh-forward-regression-v1.fig`, `workspace/out/*-v1.png` |
| Reparatur V2 | Agent korrigiert selbstständig wirksames Paint-Alpha und Textumbruch gegen unveränderte Kriterien. V1 bleibt erhalten. | `workspace/out/v1-to-v2-repairs.json`, `workspace/out/D2-fresh-forward-regression-v2.fig` |
| Eigene Abnahme | 106 gezielte Prüfungen des Builders bestehen; echte Exporte und native Knoten nachgewiesen | `workspace/out/native-checks-v2.json`, `workspace/out/render-pixel-evidence.json`, `workspace/out/REPORT.md` |
| Unabhängige native Prüfung | Koordinator dekodiert die tatsächliche FIG erneut; 236 endliche Quellen-/Geometrie-/Inputprüfungen bestehen | `control/check-native.mjs`, `control/native-check-v2.json` |
| Unabhängige Bildprüfung | Vier quellenabgeleitete Pixelproben bestehen in V2. Derselbe Prüfer verwirft V1 bei Fokus-Alpha und Disabled-Füllung. | `control/check-pixels.py`, `control/pixel-check-v2.json`, `control/pixel-countercase-v1.json` |
| Editierbarkeit | Editing-Rahmen nur als Kopie auf Betrag 49.90 geändert; neue FIG gespeichert und dekodiert. Original1250.50 und Baseline-Dateihash erhalten. | `workspace/out/D2-fresh-forward-regression-clone-experiment.fig`, `control/clone-check.json` |
| Erhalt | 29 eingefrorene Eingaben und 17 Dateien der bisherigen Runordner unverändert; 57 Builder-Artefakthashes stimmen | `control/history-before.json`, `control/preservation-check.json` |

Die Prüfzähler sind getrennte, teilweise überlappende Detailbeobachtungen. Sie werden nicht zu einer Erfolgsquote oder zu 342 unabhängigen Versuchen addiert.

### Die vier Regressionen

**Button-Zentrierung:** Zehn Buttonlabels sind horizontal und vertikal mit zentrierter Textzeile an der gespeicherten Controlgeometrie geprüft. Kein pauschaler linker Texteinsatz mehr.

**Select:** Sieben Selects verwenden native Vektoren aus dem gelieferten SVG-Pfad. Prüfer bestätigt 16×16px Iconrahmen, Endinset 10px, vertikale Mitte, reservierten Textbereich, 36px Controlhöhe und 10px Kompositionsradius. Die Pfadpunkte nach ViewBox-Skalierung sind (4,6), (8,10), (12,6); Strichbreite 2/3px und Quellenfarbe bleiben erhalten. Kein Unicode- oder Screenshotersatz.

**Disabled:** Vier bezeichnete Fälle prüfen Opazität am korrekten Control-/Wrapperknoten. Der Input verwendet RGB 229 mit Paint-Alpha 0.5 und zusätzlich Gruppenopazität 0.5; Text-/Iconkinder werden nicht nochmals halbiert. Im echten Export liefert eine unbelegte Füllstelle249 statt der fehlerhaften241 der Erstversion. Die Probe auf weissem Grund toleriert höchstens einen Farbkanalwert gegenüber der CSS-Kompositionsrechnung248.5.

**Focus-visible:** Vier ausdrücklich angenommene Tastatur-Fokusansichten: Input, Select, Button und Dialog-Cancelbutton. Editierbare Ringebenen bilden 3px Spread ohne Blur mit Quellenfarbe 161 und Alpha 128/255 ab. Input-/Select-Border hat Quellenwert 115; Buttons erhalten zusätzlich 1px Outline mit 1px Offset. Im Export ist der Schattenkanal 208 statt 161 der Erstversion. Die geprüften Ringe sind nicht abgeschnitten. Das zeigt statische Fokusgestaltung, keine tatsächlich ausgeführte Tastaturbedienung.

### Warum V1 trotz gespeicherter Alpha-Werte fehlschlug

Der verwendete SOLID-Pfad speicherte `color.a`, der Live-Renderer ignorierte es jedoch. Eine alleinige Prüfung der nativen Zahlen hätte die falschen Bilder nicht erkannt. Der Agent änderte V2 auf `Paint.opacity` bei Color-alpha 1, getrennt von `node.opacity` des Disabled-Wrappers. Er führte diese Reparatur ohne zusätzliche Koordinatoranweisung gegen die ursprünglichen Kriterien aus.

V1 bleibt ein echter Gegenfall: Der unabhängige PNG-Prüfer findet Schatten 161 statt etwa 208 und Disabled 241 statt etwa 249. Die reparierten V2-Pixel bestätigen den visuellen Effekt. Vier gezielte Pixelproben sind keine vollständige Pixelgleichheits- oder Farbmanagementstudie.

### Editierbarkeit und Grenzen der Abnahme

Die Baseline enthält 137 native Knoten, das separate Klonexperiment 155. Der Koordinator dekodierte beide Dateien und verglich 136 ursprüngliche Knoten in den bezeichneten Eigenschaften; keine Abweichung. Die Seiten-Kindliste erweitert sich erwartungsgemäss um die Kopie. Originalbetrag 1250.50 und experimenteller Kopiebetrag 49.90 sind in den gespeicherten Dateien nachgewiesen.

Die vier D2-Modellzustände bleiben quellengebunden. Die Übersichtskomposition ist frei: Der Confirming-Dialog wird als separates statisches Panel gezeigt, damit das deaktivierte Betragsfeld inspizierbar bleibt. Das ist kein Nachweis identischer modaler Überlagerung zur Angular-Seite. Fehlende Seiten-/Bereichstexte wurden nicht erfunden. Es gab keinen mobilen, DOM-, Tastatur- oder Accessibilitylauf.

OpenPencil meldet gebündelte Inter-Fonts verfügbar; Byteidentität zu den gelieferten TTF-Dateien bleibt unbewiesen. Die lokale Paketinstallation meldet fünf Audit-Funde; sie wurden hier nicht behoben.

## Wiederverwendbare Änderung

Der Skill routet nur für den tatsächlichen Hinweg zur neuen Referenz `references/forward-design.md`. Die Builderkarte lädt diese Anleitung bedingt. Sie bindet CSS-Ausrichtung, echte Iconteile, Paint-/Gruppenopazität und explizite Fokuszustände an native Rücklesung und tatsächliche Exporte.

Die zusätzliche Erklärung zu OpenPencil-SOLID-Alpha wurde **nach** dem selbstständig reparierten Lauf in die aktuelle Referenz aufgenommen. Sie war kein während des Versuchs geänderter Builderinput. Der vorab gelieferte Text und die nachträgliche Präzisierung liegen getrennt im Archiv. Alte Runergebnisse und deren Artefakte wurden nicht verändert.

## Archiv, Reproduktion und Provenienz

`evidence.zip` hält `workspace/` mit Inputs, Paket-/Lockdateien, Skripten und Ausgaben sowie `control/` mit exaktem Erstauftrag, Kriterien, Sollwerten, alter Hashliste und unabhängigen Prüfungen. Installierte `node_modules` sind ausgeschlossen. `evidence-manifest.json`, `run.json` und `SHA256SUMS` binden die Archivbytes. `preview.png` und `design.fig` sind identische Komfortkopien der tatsächlichen V2-Dateien.

```sh
python3 tools/research/run_archive.py docs/research/runs/2026-11-30-contract-to-design-02
python3 tools/research/run_archive.py docs/research/runs/2026-11-30-contract-to-design-02 --member workspace/out/REPORT.md --out /tmp/ui-contracts-forward-02-bericht
```

Für ausdrückliche Replays nur eine neue Workspace-Kopie nutzen, projektlokale Lockdatei installieren und neue Ausgabeversionen führen. Die ausgeführten Befehle stehen in `workspace/out/command-journal.json`; die erzeugenden Skripte mutieren das eigene Design-Dokument und sind keine rein lesenden Prüfer. Eine laufende OpenPencil-App mit Bridge ist Voraussetzung.

MCP-Anfragen/-Antworten sind als Rohtranskript erhalten. Das Befehlsjournal ist rückblickend; Koordinatormeldungen sind mit Empfangszeit protokolliert, kein vollständiger Host-Tooltrace. Modell-/Reasoning-/Budgetwerte bleiben unbekannt. Die Untersuchung zeigt erfolgreiche gezielte Regressionen nach einer nachvollziehbaren Reparatur, keine Garantie fehlerfreier Erstausgaben oder allgemeiner Generatorfähigkeit.
