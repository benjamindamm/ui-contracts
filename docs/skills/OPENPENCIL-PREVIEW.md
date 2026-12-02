# Einheitliches Layout für preview.png

Stand: 2. Dezember 2026. Ein gemeinsames Layout-Werkzeug setzt bereits erzeugte Komponenten in ein einheitliches natives OpenPencil-Dokument. **Zentrale Vorlage:** [presentation.json](../../tools/openpencil/templates/presentation.json) enthält Raster, Abstände, Kartenfarben und Typografie. Das ist eine interne, versionierte Konfiguration unseres Renderers und kein neuer Komponentenstandard. OpenPencil liest das JSON nicht selbst; das Werkzeug erzeugt daraus native `.fig`-Elemente. Die Komponenten-Contracts bleiben davon getrennt.

## Darstellung

- Standardvorlage: zweispaltiges Raster, Reihenfolge aus der `stories`-Datei der ausgewählten Komponente.
- Gleiche Kopfzeile, nummerierte Zustandsbeschriftungen und neutraler Hintergrund. Karten ohne Theme-Zuordnung bleiben hell; explizit zugeordnete Karten verwenden ihren Bibliotheks-Hintergrundtoken und passende helle/dunkle Beschriftungen.
- Komponentengruppen bleiben in Originalgrösse. Die Spaltenbreite wächst für breite Komponenten; Karten einer Reihe erhalten dieselbe ausreichende Höhe.
- Sichtbare Überstände und Schatten werden über die vorhandene native Geometrie berücksichtigt. Das Werkzeug setzt kein zusätzliches Clipping. Bereits im Original definierte Viewport-Clips und unsichtbare Ebenen bleiben erhalten.
- Alte Seitentitel und freie Beschriftungen ausserhalb der ausgewählten Gruppen werden nur in der **neuen Ausgabe** durch die gemeinsame Präsentation ersetzt.

## Aufruf

Vom Repository-Stamm mit installierter gepinnter OpenPencil-Toolchain:

```sh
node tools/openpencil/preview.mjs \
  --library example \
  --component Autocomplete \
  --input examples/autocomplete/reproducibility/run-04/builder-a/autocomplete.fig \
  --output /tmp/autocomplete-output-new
```

`--component` ist der Schlüssel im Index der ausdrücklich ausgewählten Bibliothek. Das Werkzeug liest deren `component.json` und den vorhandenen `stories`-Verweis; es kennt keine fest eingebauten Autocomplete-Zustände. Die Fallgruppen müssen eindeutig benannt und auf der einen Eingabeseite direkt enthalten sein: entweder exakt nach Fall-ID oder als `Name / Fall-ID`.

Optional übergibt `--definition-revision LABEL` eine bekannte Quellrevision für Kopfzeile/Receipt. Der Wert wird vom Aufrufer angegeben und nicht aus der FIG-Datei bewiesen. Ohne Angabe zeigt die Ausgabe ausdrücklich „nicht mitgeliefert“; keine aktuelle Libraryrevision still auf ein älteres FIG übertragen.

Die Bibliothek benötigt für diesen initialen PNG-Adapter ein prüfbares lokales `fonts.json`, einschliesslich normaler 400-/700-Schnitte der Präsentationsschrift. Auch alle tatsächlich genutzten Komponentenschriften müssen exakt lokal vorliegen und den Text abdecken. Keine stillen Fontfallbacks oder Netzwerkauflösung. Eine separate Lizenzdatei ist entsprechend der [Fontpolicy](../fonts/README.md) keine technische Voraussetzung.

## Themeabhängige Karten

Für Light-/Darkmode-Darstellungen beim Aufruf zusätzlich `--case-themes /pfad/case-themes.json` übergeben. Die Datei ist eine interne Zuordnung für den Präsentationsrenderer, kein neuer Komponentenstandard und keine Datei, die OpenPencil selbst liest. Ihre Schlüssel sind exakt die IDs aus der ausgewählten stories-Datei:

```json
{
  "light": {"mode": "light", "backgroundToken": "theme.light.canvas"},
  "dark": {"mode": "dark", "backgroundToken": "theme.dark.canvas"}
}
```

Die Tokenpfade im Beispiel sind Platzhalter für die tatsächlichen Tokens in `libraries/<id>/tokens.json`. Keine Farben erfinden und keine Token ergänzen, nur damit eine Vorschau funktioniert. Der Hintergrund kommt aus der führenden Definition; er ist nicht die Oberfläche des Controls. Die Zuordnung anhand der Definition erstellen, nicht aus Gruppennamen oder aktuellen Füllfarben erraten. Falls die Definition Darkmode verlangt und der Hintergrund fehlt, diese offene Angabe melden, bevor eine finale Themevorschau erzeugt wird.

Unterstützt: sechsstellige HEX-Farben, deckende DTCG-sRGB-Farbwerte und Token-Aliase. Nicht unterstützt: transparente Hintergründe, andere Farbräume, automatische Modus-/Resolverauswahl und pauschales Durchsuchen von CSS nach möglichen Farben. Für solche Fälle einen passenden Adapter ergänzen; keine stille Näherung. Unbekannte Fall-IDs, fehlende Tokens, zyklische Aliase oder ein Themeeintrag ohne `mode` und `backgroundToken` blockieren den Aufruf.

Die zentrale `presentation.json` legt für dunkle Karten nur Rahmen- und Beschriftungsfarben fest (`darkCard`). Sie enthält absichtlich keinen universellen dunklen Hintergrund. Die äussere Übersichtsfläche bleibt neutral. Komponentengruppen und ihre eigenen Flächen werden unverändert übernommen. Der Renderer schaltet Komponenten nicht selbst in Darkmode; die Eingabe-FIG muss bereits die angeforderten Varianten enthalten.

Ohne Zuordnung bleibt die bisherige neutrale helle Karte erhalten und im Receipt steht `mode: unspecified`; das gilt nicht als Darkmode-Nachweis. Bei zugeordneten Fällen hält `preview-check.json` Mode, aufgelösten Hintergrundtoken und Farbwerte sowie Hashes der Zuordnungs- und Token-Datei fest. Kartengrund, Rahmen und Beschriftung werden nach FIG-Readback und Rendering zusätzlich geprüft. Ein korrekter Hintergrund ist kein Kontrast- oder Accessibility-Zertifikat.

[Theme-Regressionsnachweis](openpencil-theme-verification.json). Der synthetische Test nutzt eigene temporäre Quellen; die example-Definition und historische Vorschauen bleiben unverändert.

## Quellschutz und Nachweis

Das Layout gehört zur normalen OpenPencil-Ausgabe: `<komponente>.fig` und `preview.png` liegen im selben Ergebnisordner, ohne zusätzlichen presentation-Unterordner. Der Ausgabeordner darf bereits andere Arbeitsdateien enthalten; die drei Zieldateien müssen neu sein. Bestehende Zielartefakte, Libraries, historische Reproduktions-/Reviewordner und Forschungsordner werden nicht überschrieben. Auch über Symlinks aufgelöste Ausgabepfade unterliegen dieser Prüfung. Es entstehen:

- `<komponente>.fig`: native Komponente mit gemeinsamem Übersichtslayout (z. B. `autocomplete.fig`);
- `preview.png`: Rendering dieser erneut eingelesenen FIG;
- `preview-check.json`: Eingabe-/Ausgabehashes, Vorlagenhash, Quellverweise, Layout und Invarianten pro Fall.

Vor der Layoutänderung wird jeder Komponentenbaum rekursiv erfasst; nach Zusammensetzung, FIG-Readback und PNG-Rendering wird verglichen. Verglichen werden die eigenen nativen Eigenschaften einschliesslich Texte, Styles, Masse, Farben, Effekte, Clips, Variablenbindungen, Layerreihenfolge und aller relativen Kindpositionen. Nur die äussere x/y-Position der Fallgruppe darf wechseln. Eltern-/Kind-IDs werden durch die rekursive Baumstruktur ersetzt; IDs, rohe Importmetadaten sowie die im Receipt explizit genannten Renderer-Caches werden nicht als unveränderte Wire-/Metadatenserialisierung ausgegeben.

Die tatsächliche Gruppenposition und Kartengeometrie werden zusätzlich gegen den Layoutplan geprüft. Der Eingabehash muss nach dem Vorgang identisch sein. Eine Abweichung blockiert den erfolgreichen Abschluss. Bereits erzeugte Teil-Ausgaben eines fehlgeschlagenen Aufrufs sind kein bestandener Nachweis und werden nicht über eine Wiederholung überschrieben.

Beim neuen Build kann `tools/openpencil/layout.mjs` bereits vor dem Endexport auf den Graphen angewendet werden. Für vorhandene Dateien dient der CLI-Aufruf als Adapter: Ein eigener unfertiger `raw.fig` darf auch im selben Arbeitsordner liegen; sein Name darf nicht mit der finalen Zieldatei kollidieren. Eine vorhandene finale Komponente oder Vorschau wird nicht still ersetzt.

## Erprobter Umfang und Grenzen

[Beide run-04-Ergebnisse im selben Layout](../../examples/autocomplete/output/openpencil/run-04/README.md) · [Verifikation](openpencil-preview-verification.json).

Beide Original-FIGs und sämtliche historischen run-04-Dateien sind unverändert. Die neue Darstellung enthält weiterhin 142 Komponenten-Nodes für A bzw. 162 für B; nur die alte externe Präsentation wurde ersetzt. Beide Layoutpläne stimmen exakt überein. Eine zusätzliche begrenzte Autocomplete-Gegenprüfung besteht für beide, weiterhin 572/572 gleiche gemessene Paarwerte.

Das Werkzeug korrigiert keine Komponentenfehler und erzwingt keine Pixelgleichheit. Bereits vorhandene Unterschiede, etwa in nicht normierten Clip-/Eckenentscheidungen, bleiben erhalten. Neue Bibliotheks-Fontassets können anders rendern als frühere nicht gebundene Fonts; das ist kein nachträglicher Pixelnachweis für alte Studien.

Initial blockiert: mehrseitige Eingaben, gedrehte/gespiegelte Nodes, formatierte Text-Runs und Komponentenreferenzen ausserhalb der ausgewählten Fallgruppen. Komplexere Kompositionen/Masken und beliebige Figma-Funktionen sind nicht allgemein qualifiziert. Runtime, Accessibility und Metadatenverlustfreiheit werden nicht aus der Präsentation abgeleitet. `PASS_LIMITED`, `release:false` bleibt sichtbar.

## Regressionen

```sh
node --test tools/openpencil/test_layout.mjs tools/openpencil/test_themes.mjs
```

Die Tests prüfen zusätzlich eine synthetische Disclosure-Komponente mit anderen Zustandsnamen. Sie decken Definitionreihenfolge, fehlende/doppelte Fälle, breite/überstehende/hohe Komponenten, Farb-/Clip-/Stroke-/Positions-/Reihenfolgemutationen, nativen Roundtrip und Eingabe-/Ausgabeschutz ab. Frisch erzeugte Graphen werden für den Roundtriptest erst als FIG serialisiert und eingelesen: Der echte Werkzeugeingang ist eine Datei, kein noch unnormalisierter In-Memory-Buildergraph. Die Invarianten selbst wurden dafür nicht abgeschwächt.

## Zentrale Vorlage, gewöhnliche Ergebnisdateien

Die Vorlage liegt beim Werkzeug, nicht in jedem Ergebnisordner. Bestehende Ausgangsdateien werden nicht neu als presentation.fig dupliziert. Neue Endausgaben heissen beispielsweise `autocomplete.fig` und `preview.png`. Die beiden nachträglichen run-04-Proben liegen nun innerhalb des vorhandenen Autocomplete-Ausgabebereichs; ihre FIG-/PNG-Bytes und die Forschungsoriginale wurden bei der Umordnung nicht verändert.

Qualifiziert ist die mitgelieferte Standardvorlage. Änderungen an Raster oder Typografie benötigen neue passende Vorschaunachweise; eine gültige JSON-Datei allein belegt keine überlappungsfreie Darstellung beliebiger Einstellungen.

## Sichtbares Beispiel

[Autocomplete der example-Bibliothek in Light und Dark](../../examples/autocomplete/output/openpencil/theme-preview/README.md): ready und disabled nebeneinander. Da example bisher keinen Darkmode definiert, bleiben die vorgeschlagenen Dark-Farben separat; die Bibliothek und historischen Artefakte sind unverändert.

## Verbindliche Light-/Dark-Paare für Complete

Jeder dargestellte Zustand und jede dargestellte Variante muss in beiden Modi vorkommen: gleiche Identität, Beschriftung, Reihenfolge und Anordnung; links Light, rechts Dark. Der Kartengrund kommt aus dem ausdrücklich gewählten Hintergrundtoken. Ein lediglich gleicher Gesamtzähler reicht nicht.

Für neue Präsentationen die Zustände einmal in `stories.json` führen. Die Eingabe-FIG enthält für jeden davon zwei eigenständig korrekt gestaltete Gruppen. Die explizite `--case-themes`-Datei verknüpft Gruppennamen, fachliche Zustands-ID und die tatsächlich vorhandenen Tokens der gewählten Bibliothek, beispielsweise:

```json
{
  "closed/light": {"caseId": "closed", "mode": "light", "backgroundToken": "theme.light.background"},
  "closed/dark": {"caseId": "closed", "mode": "dark", "backgroundToken": "theme.dark.background"}
}
```

Für alle weiteren Stories dieselben Gegenstücke ergänzen. Tokenpfade sind bibliotheksspezifisch. `preview.mjs` ordnet die Gruppen in Definitionsreihenfolge an und erzeugt native Karten mit gemeinsamen Zustandsnamen und Mode-Zusatz. Es erzeugt keine fehlende Dark-Gestaltung aus einer Beschriftung.

`preview-check.json.themePairing` bindet die Gruppen. Der Complete-Check startet `verify-theme-pairs.mjs`: Die tatsächliche FIG muss je Fall genau zwei sichtbare Gegenstücke, passende Kartengründe, gleiche innere Inhalte/Geometrie und passende native Beschriftungen besitzen. Zusätzliche, fehlende, vertauschte oder falsch benannte Fälle scheitern. Ausgewählte Geometriewerte erlauben maximal 0,005 Szeneneinheiten Codec-Rundung; Texte, Identitäten und Reihenfolge bleiben exakt. Eine Behauptung `PASS` im Builderbericht wird nicht übernommen. Ungeprüfte neutrale/draft Präsentationen bleiben weiterhin möglich, berechtigen aber nicht zu `complete`.

Für die 69 bestehenden Shadcn-Ausgaben gibt es einen eigenen, quellgebundenen Migrationsweg: `rebuild-theme-pairs.mjs` erzeugt neue Kandidaten unter `.runtime/` aus dem unveränderten Tag `v0.1.0`. Er verwendet die dort tatsächlich dargestellte Matrix; große Quellübersichten erscheinen vollständig auf beiden Seiten. Der Prüfer leitet die erwarteten Inhalte erneut aus der gebundenen Ausgangsdatei und den originalen Quellenrahmen ab. Das behauptet keine zusätzliche Vorschau jeder semantischen Story. Ein normaler vollständiger Clone enthält den benötigten Tag; fehlt seine Historie, blockiert der Nachweis.

[Durchgeführte Migration, Einzelzahlen und Grenzen](../research/analyses/LIGHT-DARK-PARITY-2026-12-02/README.md). Forschungsdateien und veröffentlichte Release-Tags werden nicht nachträglich verändert.

## Einheitliche Richtung in Vorschauen

Die zentrale Vorlage verwendet `directionPresentation: ltr-only/1`. Aktuelle Vorschauen führen keine separaten LTR-/RTL-Spalten, Richtungsbeschriftungen oder zusätzlichen RTL-Beispiele mehr. Es bleibt eine Darstellung pro fachlichem Fall und Farbmodus. Funktionale RTL-Regeln und Originalbeobachtungen werden dadurch nicht aus den Contractquellen gelöscht.

Der native Bestandsrenderer wählt diese Ansicht deterministisch aus dem gebundenen Original: ausdrücklich als RTL markierte Varianten/Instanzen und RTL-Beispielabschnitte entfallen; Richtungslabel und zugehörige Trenner verschwinden. Dabei werden nachfolgende separate Beispielrahmen berücksichtigt, nicht nur deren Überschrift. Verbleibende Anordnung wird anhand der gespeicherten Layoutinformationen verdichtet. Normale fremdsprachige Nutzdaten sind kein Löschkriterium.

Neue Eingaben für `preview.mjs` müssen diese einheitliche Ansicht bereits bereitstellen. Ausdrücklich als RTL deklarierte Zusatz-Stories werden nicht als weitere Vorschaukarten verlangt. Der unabhängige FIG-Check verlangt die Richtlinienbindung und lehnt verbliebene separate Richtungsausprägungen ab. Der Quellenvergleich erfolgt gegen die ausdrücklich ausgewählte LTR-Projektion, nicht gegen eine behauptete unveränderte Gesamtansicht des Originals.
